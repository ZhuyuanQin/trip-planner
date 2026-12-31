#!/usr/bin/env python3
"""从 JSON 行程生成按日期分组的 KML 地图。默认离线运行，并保留已有文件。"""

import argparse
import colorsys
import datetime as dt
import json
import math
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "http://www.opengis.net/kml/2.2"
ET.register_namespace("", NS)
MODES = {
    "drive": "自驾",
    "shuttle": "区间车",
    "walk": "步行",
    "train": "火车",
    "ferry": "轮渡",
    "flight": "航班",
    "transit": "公共交通",
    "bike": "骑行",
    "taxi": "乘车",
}
COLORS = [
    "1565C0",
    "2E7D32",
    "EF6C00",
    "7B1FA2",
    "00838F",
    "C2185B",
    "AD7700",
    "6D4C41",
    "3949AB",
    "00695C",
    "455A64",
    "512DA8",
]
OSM = (
    "OSRM · © OpenStreetMap contributors (ODbL) · https://www.openstreetmap.org/copyright"
    "\n地图纠错 https://www.openstreetmap.org/fixthemap"
)


def tag(name):
    return f"{{{NS}}}{name}"


def put(parent, element, value=None, **attrs):
    node = ET.SubElement(parent, tag(element), attrs)
    if value is not None:
        node.text = str(value)
    return node


def check(ok, message):
    if not ok:
        raise ValueError(message)


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def coords(xy):
    check(
        isinstance(xy, (list, tuple))
        and len(xy) == 2
        and all(map(number, xy))
        and abs(xy[0]) <= 180
        and abs(xy[1]) <= 90,
        f"无效的 [经度, 纬度] {xy}",
    )
    return f"{xy[0]:.7f},{xy[1]:.7f}"


def gap(a, b):
    x, y, u, v = map(math.radians, (*a, *b))
    h = (
        math.sin((y - v) / 2) ** 2
        + math.cos(y) * math.cos(v) * math.sin((x - u) / 2) ** 2
    )
    return 12742 * math.asin(min(1, math.sqrt(h)))


def duration(minutes):
    if minutes is None:
        return "时间待核"
    if 0 < minutes < 1:
        return "不足1分钟"
    h, m = divmod(int(minutes + 0.5), 60)
    return (f"{h}小时" if h else "") + (f"{m}分钟" if m or not h else "")


def distance(km):
    if km is None:
        return "里程待核"
    if 0 < km < 0.1:
        return "不足0.1公里"
    return f"{km:.1f}".removesuffix(".0") + "公里"


def summary(legs):
    parts = []
    for mode, label in MODES.items():
        group = [s for s in legs if s["mode"] == mode]
        if not group:
            continue
        values = []
        for key, show in [("km", distance), ("min", duration)]:
            known = [s[key] for s in group if s.get(key) is not None]
            val = show(sum(known)) if known else show(None)
            if 0 < len(known) < len(group):
                val = "已知" + val + "（部分待核）"
            values.append(val)
        parts.append(
            ("纯驾驶" if mode == "drive" else label) + " " + " / ".join(values)
        )
    return "｜".join(parts) or "无转场"


def color(i):
    if i < len(COLORS):
        rgb = COLORS[i]
    else:
        rgb = "".join(
            f"{round(c * 255):02x}"
            for c in colorsys.hsv_to_rgb((0.13 + i * 0.618034) % 1, 0.77, 0.70)
        )
    return "ff" + rgb[4:6] + rgb[2:4] + rgb[:2]


def styles(doc, ident, tint, kind):
    style = put(doc, "Style", id=ident)
    if kind == "line":
        line = put(style, "LineStyle")
        put(line, "color", tint)
        put(line, "width", 5)
        return
    icon = put(style, "IconStyle")
    put(icon, "color", tint)
    put(icon, "scale", 1.15 if kind == "stay" else 1)
    shape = "shapes/lodging" if kind == "stay" else "paddle/wht-circle"
    put(put(icon, "Icon"), "href", f"https://maps.google.com/mapfiles/kml/{shape}.png")
    label = put(style, "LabelStyle")
    put(label, "color", tint)
    put(label, "scale", 0.95)


class Router:
    def __init__(self, base):
        self.base = base.rstrip("/") if base else None
        self.next_request = 0

    def road(self, a, b):
        url = f"{self.base}/route/v1/driving/{coords(a)};{coords(b)}?overview=full&geometries=geojson&steps=false"
        req = urllib.request.Request(
            url, headers={"User-Agent": "trip-planner/1.0 (itinerary export)"}
        )
        time.sleep(max(0, self.next_request - time.monotonic()))
        self.next_request = time.monotonic() + 1.1
        with urllib.request.urlopen(req, timeout=25) as response:
            result = json.load(response)
        check(result.get("code") == "Ok" and result.get("routes"), "路由服务未给出路线")
        route = result["routes"][0]
        return {
            "km": route["distance"] / 1000,
            "min": route["duration"] / 60,
            "path": route["geometry"]["coordinates"],
            "source": "OSRM",
        }


def leg_between(a, b, router, warnings):
    leg = dict(b.get("via", {}))
    mode = leg.setdefault("mode", "drive")
    check(mode in MODES, f"未知交通方式 {mode}")
    pair = a["name"] + " → " + b["name"]
    start, end = a["xy"], b["xy"]
    if router.base and mode == "drive" and not {"km", "min", "path"}.intersection(leg):
        try:
            leg.update(router.road(start, end))
        except (OSError, ValueError, IndexError, KeyError, TypeError) as exc:
            raise ValueError(
                f"{pair} 路由失败 ({type(exc).__name__})。请核实后重试或离线导出待核点"
            ) from None
    for key in ("km", "min"):
        if key in leg:
            check(number(leg[key]) and leg[key] >= 0, f"{pair} 的 {key} 无效")
    if "path" in leg:
        path = leg["path"]
        check(isinstance(path, list) and len(path) >= 2, f"{pair} 缺少有效轨迹")
        for xy in path:
            coords(xy)
        check(len({tuple(xy) for xy in path}) > 1, f"{pair} 轨迹点重合")
        snap = max(gap(start, path[0]), gap(end, path[-1]))
        check(
            snap <= 0.5,
            f"{pair} 轨迹与端点相差 {snap:.2f} 公里，请检查定位、方向或旧路线",
        )
        if snap > 0.1:
            warnings.append(f"{pair} 道路端点偏差约 {snap * 1000:.0f} 米，请复核入口")
    if "km" in leg and leg["km"] + 1 < 0.95 * gap(start, end):
        warnings.append(f"{pair} 里程异常偏短，复核单位及坐标")
    if "path" not in leg or "min" not in leg or "km" not in leg:
        warnings.append(
            f"{pair} 缺少 "
            + "、".join(
                label
                for k, label in (("path", "路线"), ("km", "里程"), ("min", "用时"))
                if k not in leg
            )
        )
    detail = [MODES[mode], pair, distance(leg.get("km")), duration(leg.get("min"))]
    if "path" not in leg:
        detail.append("仅标地点")
    if leg.get("source") and leg["source"] != "OSRM":
        detail.append(str(leg["source"]))
    leg["text"] = " · ".join(detail)
    return leg


def marker(folder, title, desc, style, fields):
    pm = put(folder, "Placemark")
    put(pm, "name", title)
    put(pm, "description", desc)
    put(pm, "styleUrl", "#" + style)
    data = put(pm, "ExtendedData")
    for key, value in fields.items():
        put(put(data, "Data", name=key), "value", value)
    return pm


def render_day(doc, day, idx, carry, router, warnings, cross_year):
    date = day["date"]
    d = dt.date.fromisoformat(date)
    name = (f"{d.year}年" if cross_year else "") + f"{d.month}月{d.day}日"
    prefix = f"d{idx + 1}_"
    folder = put(doc, "Folder")
    put(folder, "name", name)
    put(folder, "open", 1)
    points = list(day["stops"])
    if carry:
        start = {"name": carry["name"], "xy": carry["xy"]}
        points.insert(0, start)
    check(points and "via" not in points[0], f"{date} 需要一个没有 via 的首日出发点")
    alts = day.get("alternatives", [])
    for n, p in enumerate(points + alts):
        check(p["name"].strip(), f"{date} 地点缺名")
        coords(p["xy"])
        if "stay" in p:
            check(
                p["stay"] in ("已订", "已住", "待核", "待订", "需改期"), "住宿状态错误"
            )
            check(n >= len(points) - 1, "主住宿必须是当天终点，其他订单放 alternatives")
        if n >= len(points):
            check("via" not in p, "备选点不能参与行车")
    legs = [leg_between(a, b, router, warnings) for a, b in zip(points, points[1:])]
    totals = summary(legs)
    details = [f"{date}  {totals}", day.get("note", "")]
    details += [f"{i:02d} {leg['text']}" for i, leg in enumerate(legs, 1)]
    daily = "\n".join(s for s in details if s)
    put(folder, "description", daily)
    for n, p in enumerate(points + alts):
        alt = n >= len(points)
        status = p.get("stay")
        kind = "住宿" if status else p.get("kind", "行程点")
        label = "备选" if alt else ("00 出发" if not n else f"{n:02d}")
        if status:
            label += " [已入住]" if status == "已住" else f" [{status}住宿]"
        if status and status not in ("已订", "已住"):
            style = "pending"
        elif alt:
            style = "alt"
        else:
            style = prefix + ("stay" if status else "poi")
        info = [date, ("备选，不计入主线" if alt else ""), p.get("note", "")]
        if n == 0:
            info = [daily, p.get("note", "")]
        elif not alt:
            info.append(legs[n - 1]["text"])
        fields = {
            "日期": date,
            "类型": ("备选" if alt else "") + kind,
            "住宿状态": status or "不适用",
        }
        pm = marker(
            folder,
            label + " " + p["name"],
            "\n".join(filter(None, info)),
            style,
            fields,
        )
        put(put(pm, "Point"), "coordinates", coords(p["xy"]) + ",0")
    for i, s in enumerate(legs, 1):
        if "path" not in s:
            continue
        title = f"{name} 路线 {i:02d}｜{MODES[s['mode']]} {distance(s.get('km'))} / {duration(s.get('min'))}"
        fields = {
            "日期": date,
            "交通方式": MODES[s["mode"]],
            "公里": s.get("km", "待核"),
            "分钟": s.get("min", "待核"),
        }
        pm = marker(
            folder, title, s["text"] + "\n当日合计 " + totals, prefix + "route", fields
        )
        line = put(pm, "LineString")
        put(line, "tessellate", 1)
        put(line, "altitudeMode", "clampToGround")
        put(line, "coordinates", "\n".join(coords(v) + ",0" for v in s["path"]))
    return points[-1], legs, f"{name}  {totals}"


def build(plan, osrm=None):
    check(plan["title"].strip() and plan["days"], "缺少行程名称或日期")
    check(plan.get("crs") == "WGS84", "请先核对坐标系并使用 WGS84")
    dates = [dt.date.fromisoformat(day["date"]) for day in plan["days"]]
    for a, b in zip(dates, dates[1:]):
        check(
            b - a == dt.timedelta(days=1),
            f"{a} 与 {b} 日期须连续。原地休整日可用空 stops",
        )
    root = ET.Element(tag("kml"))
    doc = put(root, "Document")
    put(doc, "name", plan["title"])
    description = put(doc, "description")
    styles(doc, "pending", "ff0000ff", "stay")
    styles(doc, "alt", "ff808080", "poi")
    for i in range(len(dates)):
        for suffix, kind in (("poi", "poi"), ("stay", "stay"), ("route", "line")):
            styles(doc, f"d{i + 1}_{suffix}", color(i), kind)
    router = Router(osrm)
    carry = None
    warnings, reports, legs = [], [], []
    for i, day in enumerate(plan["days"]):
        carry, segments, report = render_day(
            doc, day, i, carry, router, warnings, dates[0].year != dates[-1].year
        )
        reports.append(report)
        legs.extend(segments)
    notes = [
        plan.get("note", ""),
        "全程估算 " + summary(legs),
        "点开每天的「00 出发」查看分段里程和用时。交通时间不含排队、休息和游览。",
    ]
    if any(leg.get("source") == "OSRM" for leg in legs):
        notes.append(OSM)
    description.text = "\n".join(filter(None, notes + reports))
    ET.indent(root, space="  ")
    raw = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    parsed = ET.fromstring(raw)
    check(len(parsed.findall(".//" + tag("Folder"))) == len(dates), "日期数量错误")
    ids = {s.attrib["id"] for s in parsed.iter(tag("Style"))}
    check(all(e.text[1:] in ids for e in parsed.iter(tag("styleUrl"))), "样式引用错误")
    return raw, reports, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "input", type=Path, metavar="plan.json", help="按日期整理的行程文件"
    )
    parser.add_argument(
        "output", type=Path, metavar="trip.kml", help="新地图的保存路径"
    )
    parser.add_argument(
        "--osrm", metavar="BASE_URL", help="向指定 OSRM 服务发送自驾段的端点坐标"
    )
    args = parser.parse_args()
    try:
        check(args.output.suffix.lower() == ".kml", "输出需要 .kml 扩展名")
        check(not args.output.exists(), "目标已存在，请另存新版本")
        plan = json.loads(args.input.read_text(encoding="utf-8-sig"))
        raw, reports, warnings = build(plan, args.osrm)
        with args.output.open("xb") as fp:
            fp.write(raw)
        print(*reports, sep="\n")
        for msg in warnings:
            print("请复核", msg, file=sys.stderr)
        print("地图已保存到", args.output)
    except (
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        OSError,
        ET.ParseError,
    ) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
