# Trip Planner · 旅行规划

**一款用于自驾游和自由行的 Codex Skill，把景点、车程和住宿排进一张按天查看的地图。**

[快速开始](#快速开始) · [地图预览](#地图预览) · [示例 KML](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/berlin.kml) · [手机指南](references/map-marker.md)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-24292f)](SKILL.md) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab)](references/export.md) [![Map Marker KML](https://img.shields.io/badge/Map%20Marker-KML-16856b)](references/map-marker.md)

---

## 它能帮你做什么

> 周日 16:00 的高铁，想吃完午饭，13:00 再出发。古镇的民宿便宜 120 元，值得住吗？

假设要提前 45 分钟到站，Trip Planner 会从 **15:15** 往前算，比较两种住法。

| 住宿方案 | 住古镇 | 住市区 |
| --- | --- | --- |
| 每晚房费 | 360 元 | 480 元 |
| 去车站 | 150 分钟 | 60 分钟 |
| 最晚出发 | 12:45 | 14:15 |
| 13:00 出发 | 15:30 到 | 14:00 到 |

**想按原计划出发，选市区。** 多花 120 元，省下一个半小时车程。如果想省下这笔钱，住古镇，把午饭提前半小时，12:30 出发，预计 15:00 到站。

如果换了酒店，它还会重算前一天去酒店、第二天去车站的路程，并更新地图。

## 快速开始

### 1. 安装 Skill

把下面的内容发给 Codex。

```text
请从 GitHub 仓库 ZhuyuanQin/trip-planner
安装根目录的 Skill，供我在 Codex 中使用。
```

<details>
<summary>手动安装到 Codex</summary>

在 macOS 或 Linux 终端运行以下命令。如果已经装过，更新原目录即可。

```bash
git clone https://github.com/ZhuyuanQin/trip-planner.git "$HOME/.agents/skills/trip-planner"
```

若找不到 `$trip-planner`，重启 Codex 再试。详见 [Codex 技能安装说明](https://learn.chatgpt.com/docs/build-skills)。

</details>

### 2. 规划行程

新开一个对话，告诉它你的目的地和时间安排。

```text
$trip-planner
5 月 1 日从成都自驾去乐山、峨眉山。
5 日下午 5 点前回来，最后一天最多开两小时。
帮我排好每天去哪、住哪，列出里程和车程，
再做一张能导入 Map Marker 的地图。
```

## 更多用法

- **城市自由行**　“住在杭州东站附近，只坐地铁和公交。想逛菜市场、看日落，每天步行别超过 8 公里。”
- **调整行程**　“周六改住截图里的酒店。周日早上 9 点的预约还赶得上吗？”
- **分享路线**　“按我们实际走的路线更新地图。再给我一份可以分享的版本，去掉住处和私人备注。”

## 地图预览

| 按天看全程 | 放大看每一站 |
| :---: | :---: |
| [![按日期分色的自驾路线](docs/map-marker-overview.png)](docs/map-marker-overview.png) | [![沿途景点和停靠顺序](docs/map-marker-baihaba-sanwan.png)](docs/map-marker-baihaba-sanwan.png) |

把 KML 保存到手机，打开 [Map Marker](https://www.mapmarker.app/)，依次点 **左上角菜单 → 当前地图名 → 导入标记**。选中日期，点 **00 出发** 看各段用时，再点下一站打开导航。

[下载两日示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/berlin.kml) · [查看完整技能说明](SKILL.md)

<sub>截图来自 Map Marker 网页版，底图 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)</sub>
