import json
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from scripts.export_kml import build, tag, gap

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples" / "berlin.json"


class ItineraryTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(SAMPLE.read_text(encoding="utf-8"))
        self.first, self.second = self.plan["days"]
        for day in self.plan["days"]:
            for stop in day["stops"]:
                stop.pop("via", None)

    def test_daily_map_and_lodging(self):
        raw, reports, _ = build(self.plan)
        root = ET.fromstring(raw)
        a, b = root.findall(".//{*}Folder")
        self.assertEqual(len(reports), 2)
        self.assertEqual(a.findtext(tag("name")), "5月1日")
        end = a.findall(tag("Placemark"))[-1]
        self.assertEqual(end.findtext(tag("styleUrl")), "#pending")
        self.assertEqual(end.findtext(".//{*}Data[@name='住宿状态']/{*}value"), "待订")
        self.assertEqual(
            end.findtext(".//{*}coordinates"), b.findtext(".//{*}coordinates")
        )
        self.assertNotEqual(a.findtext(".//{*}styleUrl"), b.findtext(".//{*}styleUrl"))

    def test_confirmed_stay_is_distinct_from_booking(self):
        self.first["stops"][-1]["stay"] = "已住"
        raw, _, _ = build(self.plan)
        day, following = ET.fromstring(raw).findall(".//{*}Folder")
        stay = day.findall(tag("Placemark"))[-1]
        self.assertIn("[已入住]", stay.findtext(tag("name")))
        self.assertEqual(stay.findtext(tag("styleUrl")), "#d1_stay")
        self.assertEqual(stay.findtext(".//{*}Data[@name='住宿状态']/{*}value"), "已住")
        self.assertIn("00 出发 住宿片区", following.findtext(".//{*}Placemark/{*}name"))

    def test_changed_hotel_routes_both_days_without_alternative(self):
        hotel = {"name": "新店 & <北区>", "xy": [13.43, 52.51], "stay": "已订"}
        previous = self.first["stops"][-1]
        previous["name"] = "旧店南门"
        self.first["alternatives"] = [previous]
        self.first["stops"][-1] = hotel

        def route(a, b):
            return {"km": 6, "min": 15, "path": [a, b], "source": "测试"}

        with patch("scripts.export_kml.Router.road", side_effect=route) as road:
            raw, reports, _ = build(self.plan, "https://example.org")
        self.assertEqual(road.call_count, 3)
        self.assertEqual(road.call_args_list[1].args[1], hotel["xy"])
        self.assertEqual(road.call_args_list[2].args[0], hotel["xy"])
        a, b = ET.fromstring(raw).findall(".//{*}Folder")
        self.assertEqual(len(a.findall(".//{*}LineString")), 2)
        self.assertEqual(len(b.findall(".//{*}LineString")), 1)
        self.assertIn("12公里 / 30分钟", reports[0])
        self.assertIn(hotel["name"], b.findtext(tag("description")))
        for day in (a, b):
            self.assertNotIn(previous["name"], day.findtext(tag("description")))
        self.assertTrue(
            any(
                previous["name"] in p.findtext(tag("name"))
                for p in a.findall(tag("Placemark"))
            )
        )

    def test_mixed_transport_and_missing_geometry(self):
        self.first["stops"][1]["via"] = {"mode": "shuttle", "km": 3, "min": 20}
        self.first["stops"][2]["via"] = {"km": 5, "min": 12}
        with patch("urllib.request.urlopen") as fetch:
            raw, reports, warnings = build(self.plan)
        fetch.assert_not_called()
        self.assertIn("纯驾驶 5公里 / 12分钟", reports[0])
        self.assertIn("区间车 3公里 / 20分钟", reports[0])
        self.assertIn("里程待核", reports[1])
        self.assertEqual(len(warnings), 3)
        self.assertIsNone(ET.fromstring(raw).find(".//{*}LineString"))

    def test_invalid_data(self):
        for field, value in [
            ("xy", [13, 95]),
            ("via", {"min": -2}),
            ("via", {"mode": "unknown"}),
            ("via", {"path": [[13, 52], [13.001, 52]]}),
            ("stay", "已订"),
        ]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                plan = json.loads(SAMPLE.read_text(encoding="utf-8"))
                plan["days"][0]["stops"][1][field] = value
                build(plan)
        self.second["date"] = self.first["date"]
        with self.assertRaises(ValueError):
            build(self.plan)

    def test_rest_day_new_year(self):
        self.first["date"] = "2027-12-31"
        self.second.update(date="2028-01-01", stops=[])
        raw, reports, _ = build(self.plan)
        self.assertIn("2028年1月1日  无转场", reports[1])
        self.assertEqual(len(ET.fromstring(raw).findall(".//{*}Point")), 4)

    def test_preserve_previous_file(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "旅行.kml"
            command = [
                sys.executable,
                str(ROOT / "scripts/export_kml.py"),
                str(SAMPLE),
                str(target),
            ]
            subprocess.run(command, capture_output=True, check=True)
            before = target.stat().st_mtime_ns
            self.assertNotEqual(
                subprocess.run(command, capture_output=True).returncode, 0
            )
            self.assertEqual(target.stat().st_mtime_ns, before)

    def test_example_works_offline_and_reproduces_download(self):
        example = json.loads(SAMPLE.read_text(encoding="utf-8"))
        with patch("urllib.request.urlopen") as fetch:
            raw, _, warnings = build(example)
        fetch.assert_not_called()
        self.assertFalse(warnings)
        saved = SAMPLE.with_suffix(".kml").read_text(encoding="utf-8")
        self.assertEqual(ET.canonicalize(raw.decode()), ET.canonicalize(saved.strip()))

    def check_roads(self, folders):
        def position(value):
            return list(map(float, value.split(",")[:2]))

        for folder in folders:
            points = [
                position(p.text) for p in folder.findall(".//{*}Point/{*}coordinates")
            ]
            roads = folder.findall(".//{*}LineString/{*}coordinates")
            self.assertEqual(len(roads), len(points) - 1)
            for a, b, road in zip(points, points[1:], roads):
                line = road.text.split()
                self.assertGreater(len(line), 2)
                self.assertLess(gap(a, position(line[0])), 0.1)
                self.assertLess(gap(b, position(line[-1])), 0.1)

    def test_downloadable_example(self):
        folders = ET.parse(SAMPLE.with_suffix(".kml")).findall(".//{*}Folder")
        self.assertEqual(len(folders), 2)
        self.check_roads(folders)

    def test_loop_map_matches_readme_and_returns_to_start(self):
        folders = ET.parse(SAMPLE.with_name("loop.kml")).findall(".//{*}Folder")
        self.assertEqual(
            [f.findtext(tag("name")) for f in folders],
            [f"7月{day}日" for day in range(1, 7)],
        )
        self.check_roads(folders)
        for today, tomorrow in zip(folders, folders[1:] + folders[:1]):
            end = today.findall(".//{*}Point/{*}coordinates")[-1].text
            self.assertEqual(end, tomorrow.findtext(".//{*}Point/{*}coordinates"))
        start = folders[1].find(tag("Placemark"))
        self.assertEqual(start.findtext(tag("name")), "00 出发 精河")
        self.assertIn("320.2公里 / 4小时", start.findtext(tag("description")))
        self.assertEqual(len(folders[1].findall(".//{*}LineString")), 3)


if __name__ == "__main__":
    unittest.main()
