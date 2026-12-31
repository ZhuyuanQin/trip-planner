# 在 Map Marker 里看行程

## 第一次导入

1. 把收到的 `.kml` 保存到手机。iPhone 选“存储到文件”，安卓可放在“下载”。想先试用，可以[下载六日环线示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/loop.kml)。
2. 打开 Map Marker，点左上角菜单，再点侧栏顶部的**当前地图名**。建议用 **创建地图文件** 给这趟旅行建一张空地图。
3. 点新地图的名称，选 **导入标记 / Import markers**，选择刚才的文件。若需要指定格式，选 **KML**。
4. 回到侧栏，查看按日期命名的文件夹。导入示例后，应能看到 **7月1日** 至 **7月6日** 六个文件夹。

## 出门时怎么用

| 想做什么 | 在哪里看 |
| --- | --- |
| 只看今天 | 双击当天的日期文件夹，或手动只勾选它 |
| 看全天要走多远 | 在浏览列表中打开 **00 出发**，查看各段用时和当天合计 |
| 看下一站 | 按 **01、02…** 找到地点，点开看建议到达时间和备注 |
| 开始导航 | 点下一站详情中的导航按钮，在导航应用确认入口和实时路线 |

地图上的**备选**不计入当天行程。看到**待核**时，先确认对应信息再出发。地图文件不含离线底图。

[另一条长途环线全景](https://github.com/ZhuyuanQin/trip-planner/blob/main/docs/map-marker-overview.png) · [放大看沿途站点](https://github.com/ZhuyuanQin/trip-planner/blob/main/docs/map-marker-baihaba-sanwan.png)

## 常见问题

**导入后地图上什么也没有？** 先确认选中了正确的地图和日期。在浏览列表点第一站，再缩小地图看全程。如果没有日期文件夹，检查保存的是 `.kml` 文件还是网页。GitHub 文件页可用 **Download raw file** 下载。

**只有点，没有连线？** 打开 **00 出发** 看分段说明。缺少路线数据时，仍可按编号查看地点，逐站交给导航。

**收到新版后怎么保留笔记？** 先导出旧地图及全部文件夹备份，再把新版导入另一张空地图。核对变动和笔记后再切换，避免在同一地图里重复导入。

不同版本的菜单名称可能略有差异，详见 Map Marker 的 [Android 帮助](https://www.mapmarker.app/help/index.html?device=android) 和 [iOS 帮助](https://www.mapmarker.app/help/index.html?device=ios)。
