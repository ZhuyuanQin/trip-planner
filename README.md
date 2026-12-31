# Trip Planner · 旅行规划师

Trip Planner 是一个中文 Codex 旅行规划技能。告诉它你想去哪、哪天出发、最晚几点回来，它会给出每天的游览顺序、路上用时和住宿建议。你还可以把行程导出为 KML 地图，在手机上按天查看。

[下载两日行程示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/berlin.kml) · [用 Map Marker 打开](references/map-marker.md)

## 安装

把下面这句话发给 Codex。

```text
请从 https://github.com/ZhuyuanQin/trip-planner 安装仓库根目录的 trip-planner 技能，供我在所有项目中使用。
```

<details>
<summary>手动安装</summary>

在 macOS 或 Linux 终端运行以下命令。如果已经装过，沿用原目录，避免重复安装。

```bash
git clone https://github.com/ZhuyuanQin/trip-planner.git "$HOME/.agents/skills/trip-planner"
```

安装后若找不到 `$trip-planner`，重启 Codex 再试。详见 [Codex 技能安装说明](https://learn.chatgpt.com/docs/build-skills)。

</details>

## 规划一次旅行

在 Codex 里输入 `$trip-planner`，接着说出你的想法。目的地、日期和不能错过的安排最有用。酒店还没订也可以开始。

**自驾游**

```text
$trip-planner 5 月 1 日早上从成都出发，5 日下午 5 点前回来。
想去乐山和峨眉山，最后一天最多开两小时。帮我安排每天去哪、住哪，
列出每段的公里数和车程，做一张手机上能看的地图。
```

**周末自由行**

```text
$trip-planner 周五晚上到杭州东站，周日 16 点坐高铁回去。
想逛菜市场、沿湖散步，只坐地铁和公交，每天步行不超过 8 公里。
先比较两个住宿片区，暂时不用出图。
```

## 计划变了，接着说

| 想改什么 | 可以直接这样说 |
| --- | --- |
| 返程太赶 | 最后一天少开两小时，要提前住到哪里？哪些订单得改？ |
| 酒店订好了 | 按截图里的分店更新地图，重算当晚到店和第二天出发的路程。 |
| 遇到下雨 | 把下午的徒步换成室内活动，保留晚上订好的演出。 |
| 想分享路线 | 另存一份分享版，去掉住处、私人备注和住处附近的路线。 |

已有攻略或 KML 也可以直接发给 Codex。发订单截图前，遮住姓名、电话和订单号。

## 在手机上看行程

将 `.kml` 保存到手机，打开 [Map Marker](https://www.mapmarker.app/)，在左上角菜单点当前地图名，选择 **导入标记**。打开当天的文件夹，点 **00 出发** 看全天安排，再点下一站开始导航。

| 按颜色看每天的路线 | 放大看沿途停靠点 |
| :---: | :---: |
| [![Map Marker 多日行程全景](docs/map-marker-overview.png)](docs/map-marker-overview.png) | [![Map Marker 局部路线与景点标记](docs/map-marker-baihaba-sanwan.png)](docs/map-marker-baihaba-sanwan.png) |

[手机导入与更新指南](references/map-marker.md) · 截图来自 Map Marker 网页版，底图 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)
