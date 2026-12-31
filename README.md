# Trip Planner · 旅行地图

**把旅行计划变成手机地图，特别适合自己规划多日自驾大环线。**

Trip Planner 是一个 Codex Skill，能把你的行程做成 KML 地图。导入手机上的 [Map Marker](https://www.mapmarker.app/) 就能查看。

- **出发前看整圈**　每天的路线用不同颜色标出，哪里走了回头路一眼就能看出来。
- **上路后看今天**　选中日期，按顺序看景点和住处，查每段车程，点下一站打开导航。

[下载环线示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/loop.kml) · [安装 Skill](#生成自己的地图) · [导入指南](references/map-marker.md)

[![在 Map Marker 中查看六日自驾环线，每天的路线用一种颜色标出](docs/loop-overview.png)](docs/loop-overview.png)

## 只看今天怎么走

1. 把[六日环线示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/loop.kml)保存到手机，在 Map Marker 点 **左上角菜单 → 当前地图名 → 导入标记**，选中刚才的文件。
2. 双击 **7月2日** 文件夹，地图上就只剩当天的绿色路线。
3. 点 **00 出发 精河** 就能看到三段车程。当天共 **320.2 公里**，预计开 **4 小时**。

[![7 月 2 日从精河出发，经赛里木湖、果子沟到伊宁，底部列出三段里程和车程](docs/loop-day.png)](docs/loop-day.png)

<sub>截图来自 Map Marker 网页版，底图 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)</sub>

## 生成自己的地图

先把这句话发给 Codex 安装 Skill。

```text
请从 GitHub 仓库 ZhuyuanQin/trip-planner
安装根目录的 Skill。
```

<details>
<summary>手动安装到 Codex</summary>

在 macOS 或 Linux 终端运行以下命令。如果已经装过，更新原目录即可。

```bash
repo=ZhuyuanQin/trip-planner
git clone "https://github.com/$repo" \
  "$HOME/.agents/skills/trip-planner"
```

若找不到 `$trip-planner`，重启 Codex 再试。详见 [Codex 技能安装说明](https://learn.chatgpt.com/docs/build-skills)。

</details>

新开一个对话，贴上你的攻略，再发一句话。

```text
$trip-planner
把这份十天的自驾攻略做成 KML 地图。
按日期分色，依次标出景点和住宿，
写上每段的公里数和预计车程。
```

[Skill 说明](SKILL.md) · [更新地图](references/map-marker.md) · [城市两日游示例](https://raw.githubusercontent.com/ZhuyuanQin/trip-planner/main/examples/berlin.kml)
