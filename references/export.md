# 生成与更新 KML

在技能目录运行脚本。需要 Python 3.9 或更高版本，只用标准库。输入文件由 Codex 根据行程整理，默认离线，输出路径须为新文件。

```bash
python3 scripts/export_kml.py plan.json itinerary.kml
```

## 组织行程

下面的示例展示跨日住宿与分段时间。实际使用时将文件放在用户的行程目录或临时目录，避免把订单资料放进技能仓库。

```json
{
  "title": "周末两日游",
  "crs": "WGS84",
  "days": [
    {
      "date": "2027-05-01",
      "note": "09:30 集合，下午入住。",
      "stops": [
        {"name": "集合点", "xy": [13.38886, 52.517037]},
        {"name": "住宿片区", "xy": [13.397634, 52.529407], "stay": "待订",
         "via": {"mode": "drive", "km": 1.9, "min": 5}}
      ]
    },
    {
      "date": "2027-05-02",
      "stops": [
        {"name": "公园", "xy": [13.398, 52.53], "via": {"mode": "walk", "min": 3}}
      ]
    }
  ]
}
```

| 字段 | 填写规则 |
| --- | --- |
| `days` | 按连续的当地日期排列。首日第一站为出发点，省略 `via`。后续日期自动继承前一晚的终点，直接写下一站。原地休息用空的 `stops` |
| `name`、`xy` | 每个点必填。用短名称和 WGS84 的 `[经度, 纬度]`。先查原始坐标系，再决定是否转换。用入口或停车场复核位置 |
| `note` | 行程、日期和地点都可写。按需记录时间、预约、分店、换乘或定位误差，省略证件、电话和订单号 |
| `stay` | 当晚住宿放在最后一站。状态为已订、已住、待订、需改期或待核。寄存行李后还要外出时，先列普通点，晚上回店再标住宿 |
| `alternatives` | 当天的备选点数组。与主线地点字段相同，省略 `via`，不计入合计 |
| `via` | 从上一站到该站的路段。`mode` 默认为 `drive`，也可用 `walk`、`transit`、`train`、`shuttle`、`bike`、`taxi`、`ferry` 或 `flight` |
| `via.km`、`via.min`、`via.path` | 分别为公里、分钟、按行进顺序排列的坐标数组。可以独立提供。未知字段省略，避免用零代替。可用 `via.source` 标明估算依据 |

## 取得路线

优先使用已有轨迹或当地可靠的交通数据。没有轨迹时保留点和已知里程，不用直线代替道路。自驾可指定有权使用的 [OSRM 服务](https://project-osrm.org/docs/v5.24.0/api/#route-service)。

```bash
python3 scripts/export_kml.py plan.json routed.kml --osrm http://localhost:5000
```

仅当自驾段的 `km`、`min` 和 `path` 全都未填写时，脚本才向指定服务发送两端坐标。只对可以外发的坐标使用远程服务。私人地址优先用本地服务。路由结果不反映实时路况或临时管制。

## 修改和核对

- 有原始数据时，替换地点后清掉相邻路段的旧数据。改过夜点时也要更新次日第一段。只有 KML 时，先用 XML 解析日期、标记、备注、样式和轨迹，按日期及行程顺序匹配。保留手工图层和无关内容。同一地点可多次出现。
- 检查日期与过夜衔接、交通方式、逐段及每日合计。复核脚本提示的偏差，超过 100 米检查入口，超过 500 米须修正坐标或路线后再生成。检查途经点是否引入绕行，行车路线是否经过用户排除的路段。
- 分享版单独生成。检查日期、住宿名称、备注、隐藏图层、次日起点和路线端点，确认没有暴露私人位置。需要截图时再核对画面和元数据。

## 在仓库里试跑

克隆完整仓库后，用随附的[两日示例](https://github.com/ZhuyuanQin/trip-planner/tree/main/examples)离线生成地图并运行测试。

```bash
python3 scripts/export_kml.py examples/berlin.json preview.kml
python3 -m unittest discover -s tests -v
```

示例使用 [OSRM](https://project-osrm.org/) 路网估算和 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright) 的数据（ODbL）。
