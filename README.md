# Trip Planner · 旅行规划师

一个用于设计和调整旅行行程的中文 Codex Skill。给出出发时间、目的地和你想做的事，它会把每天的游玩、交通和住宿排在一起，帮你判断哪天太赶，改住哪里能少走回头路，天气变化时可以怎么调整。

**[安装](#安装) · [使用示例](#怎么用) · [手机查看](#先在手机里试试) · [实战案例](#实战案例)**

## 安装

把下面这句话发给 Codex 即可。

> 请把 https://github.com/ZhuyuanQin/trip-planner 仓库根目录的 trip-planner 技能安装到我的个人技能目录。

也可以手动安装。如已有同名目录，先检查本地改动。

```bash
git clone https://github.com/ZhuyuanQin/trip-planner.git "${CODEX_HOME:-$HOME/.codex}/skills/trip-planner"
```

## 怎么用

在新会话里输入 `$trip-planner` 加上出行想法。日期、出发地、想去的地方和必须赶回来的时间，能提供多少就说多少。也可以贴已有的攻略、地图或脱敏后的酒店截图。

**自驾前先比较路线**

> $trip-planner 2027 年 5 月 1 日早上从成都出发，5 日 17 点前回来。想去乐山和峨眉山，两个人轮流开车，最后一天尽量短。先比较两种住法，暂不出图。

**做一次周末自由行**

> $trip-planner 周五晚上到杭州东站，周日 16 点离开。全程坐地铁和公交，想走湖边、逛菜市场，每天最多步行 8 公里。酒店还没订，帮我选片区，出一份手机上能看的行程地图。

**有了订单再调整**

> 第二晚换成了截图里的酒店。把同一晚的另一家当备选，重算当天和次日路程，告诉我哪些预约会受影响。保留原图，另存新版。

## 会得到什么

| 你关心的问题 | 行程里怎么看 |
| --- | --- |
| 哪天太累 | 逐日列出出发、游览、到店和最晚返程，纯驾驶与换乘、步行分开算 |
| 哪家酒店更合适 | 对比房费、绕行时间和退改成本，保留主动选择的折返 |
| 临时下雪或封路 | 标出要复查的路段、最晚决策时间、备选走法和可舍弃的站点 |
| 旅行中如何查看 | 完整方案附按日期分色的 KML，点当天起点查所有路段与车程 |

只想看方案时可以先讨论。确认路线后，直接说“按这一版出行程地图”。如果你已经确定行程，也可以一次完成。

## 先在手机里试试

可以先用一份虚构的两日行程练习，完整步骤见 [Map Marker 手机指南](references/map-marker.md)。

1. 下载[柏林两日练习地图](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/berlin.kml)，保存为 `.kml`。打开 **Map Marker**，从左上角菜单点顶部的地图名，建议先新建一张空地图。
2. 再点地图名 → **导入标记 / Import markers** → 选择 KML。未自动识别时手动选 KML。
3. 在侧栏双击 **5月1日** 文件夹单独显示当天，或手动只勾选它。在浏览列表里找到 **00 出发**，打开详情看当日合计和每段里程、时间。点下一站可以交给手机导航。
4. 切到 **5月2日**。起点接着前一天的住宿片区。以后收到新版时，先备份有笔记的旧地图，再把新版导入另一张空地图，避免重复标记。

## 实战案例

在旅途中改了计划，可以直接用一句话更新。

> 峡谷逛完比预计早，加去了木特塔尔沙漠，晚上改住精河。独库公路最后也走通了，帮我按实际走法更新地图。

| 行程变化 | 技能会一并检查 |
| --- | --- |
| 加游沙漠，换了过夜城市 | 当天的新增路程、原住宿、次日出发点和第一段车程 |
| 确认走了独库公路北段 | 恢复那拉提经乔尔玛、独山子到奎屯的路线，移除原先的绕行线 |

### 在 Map Marker 里看路线

下面两张图截自 Map Marker 网页版。左图按天分色，右图放大了白哈巴和喀纳斯三湾。点击图片可查看原图。

| 新疆环线全程 | 白哈巴与喀纳斯三湾 |
| :---: | :---: |
| [![新疆环线分日路线，途经赛里木湖、独库公路、乌尔禾和禾木](docs/map-marker-overview.png)](docs/map-marker-overview.png) | [![白哈巴和喀纳斯三湾，沿出景区方向依次为神仙湾、月亮湾、卧龙湾](docs/map-marker-baihaba-sanwan.png)](docs/map-marker-baihaba-sanwan.png) |

截图前已移除住宿标记、名称和附近的路线，部分路段因此留空。路线按路网估算。底图 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。

[下载新疆自驾示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/xinjiang.kml)。公开 KML 仅保留独山子大峡谷经木特塔尔沙漠到精河、那拉提经独库公路北段到奎屯这两段路线，已移除实际日期和住宿点。沙漠支线按[精河县政府的介绍](https://www.xjjh.gov.cn/xjjh/c127293/202304/4a01a93383774577a95c5c6725f8e5f9.shtml)单程约 21 公里，缺少可靠轨迹的路段只标点。

<details>
<summary>进阶用法 · 在本地生成和测试地图</summary>

正常使用由 Codex 整理数据和调用脚本。手动运行需要 Python 3.9+，只用标准库。可以复制 [JSON 示例](examples/berlin.json)，按[字段说明](references/export.md)修改。在仓库根目录执行以下命令。

```bash
python3 scripts/export_kml.py examples/berlin.json preview.kml
python3 -m unittest discover -s tests -v
```

默认离线。上面的 JSON 只含点位，离线预览会显示待核路段。下载的柏林 KML 已包含路网轨迹。若要重算这组公开坐标，可使用自己的 OSRM 服务，或遵守[演示服务访问要求](https://routing.openstreetmap.de/about.html)发起少量查询。

```bash
python3 scripts/export_kml.py examples/berlin.json routed.kml --osrm https://router.project-osrm.org
```

启用路由会将自驾段的起终点坐标发送给指定服务。私人行程优先用本地路由或已取得的轨迹。分享前检查住宿名称、精确坐标、备注和路线端点。隐藏图层仍会保留原始数据。

示例轨迹由 [OSRM](https://project-osrm.org/) 估算，底层路网 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，采用 ODbL。柏林点位来自 [OSRM 示例](https://project-osrm.org/docs/v5.24.0/api/#route-service)，日期和住宿片区是演示用的设定。

</details>
