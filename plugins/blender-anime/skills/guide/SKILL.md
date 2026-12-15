---
name: guide
description: "检索哔哩哔哩 blender_- 的教程，查分 P 和画面操作时间点，规划或执行需要多个阶段的 Blender 二次元角色、Q 版模型或 NPR 项目。用于找课、安排学习路线、完整角色从设定到出图的跨阶段任务。单项制作直接用对应专项技能。"
---

# Blender 二次元实操目录

本插件含一个目录和八个专项。初次打开或询问入门方式时，先给出一个贴合目标的专项入口和调用示例。需要离线检索和查看模型时，可用浏览器打开[交互目录](../../catalog.html)。用户已经给出明确任务时直接执行。

先确定用户要找哪一课、学哪一个动作，或要交付什么文件。单项任务直接读对应专项的 `SKILL.md`。跨阶段时按现有成果开始，每次只加载当前专项及其需要的小节。目录不要求从第一课开始。

## 选一个入口

| 眼前的问题 | 独立技能 | 进入下一步前看什么 |
| --- | --- | --- |
| 视图、吸附、倒角、阵列、小道具 | [$blender-anime:basics](../basics/SKILL.md) | 剪影、厚度、重复节奏 |
| 头身、脸、眼窝、眉睫、表情片 | [$blender-anime:character](../character/SKILL.md) | 正侧和四分之三脸、眼神 |
| 刘海、发辫、路径截面、一体化 | [$blender-anime:hair](../hair/SKILL.md) | 额头和眼眉遮挡、发尖和接缝 |
| 肩袖、裙褶、腰结、鞋靴、贴花 | [$blender-anime:wardrobe](../wardrobe/SKILL.md) | 侧面松量、下摆底面、活动范围 |
| 切缝、棋盘格、独占和复用、OBJ | [$blender-anime:uv](../uv/SKILL.md) | 临时标记能否只改目标区 |
| 画眼睛、发丝、衣纹、BP、ID 与 ILM | [$blender-anime:paint](../paint/SKILL.md) | 原尺寸与缩略图、跨缝与回读 |
| 三档光、脸影、金属、描边、成片 | [$blender-anime:shading](../shading/SKILL.md) | 基准图、转光、最终相机 |
| 骨架、权重、回弹、循环、剪辑 | [$blender-anime:motion](../motion/SKILL.md) | 极限姿势、两轮播放和首尾 |

## 按交付目标安排顺序

- **完整角色**。锁定原画、用途和主镜头。粗身体 → 主发束与衣壳 → 合看剪影 → 局部精修 → UV → 绘制 → 材质与出图。要做动作时，灰模阶段先试关节和穿插，网格稳定后再细修权重。
- **已有文件**。先读版本、对象、图层和已有成果，保存基准视图。眼睛凸出先看几何，贴图跨到另一边先看 UV，转头才出错先看坐标和着色。一次只改一个变量。
- **动手做**。使用可用的 Blender 工具检查与实际操作，保留源文件，交付新版本和验证结果。在已有工程中先定位受影响的对象和选区。缺少必要文件时说明缺什么，独立步骤照常完成。只给出实际执行过的验证结论。
- **带着学**。每次给一小段可复现动作，包含当前模式、选什么、怎么改、应看到什么、错了先查哪里。以用户进度为准。用自己的话说明可迁移的判断，分清课中操作、补充方法和本次参数。

## 找原视频

在[课程总表](references/course-map.md)里可按眼前的问题直达原片，或查 30 条投稿的收录关系。每个专项的 `references/methods.md` 按顺序拆解课中操作，合计 206 组。先查原片做法，再读同一行的应用建议。要核对同题版本或精确位置，查各自的 `references/lessons.md`。搜索同时查 1,877 个回看点与各专项的 1,387 个操作点，去重后共 3,177 个原片位置。

从本技能文件夹运行下面的查询，使用 Python 3.10+ 即可。用户需要练习时再加 `--practice`，或查对应专项的 `references/practice.md`。

```sh
python scripts/find_lesson.py 火花 裙褶
python scripts/find_lesson.py 06 1:17:28
python scripts/find_lesson.py 火花裙褶上色
python scripts/find_lesson.py 01 P52
python scripts/find_lesson.py 袖口蝴蝶结 --group
python scripts/find_lesson.py 头发像面条 --group
python scripts/find_lesson.py 眼周线太重 --limit 2
python scripts/find_lesson.py --course 6 --page 1
python scripts/find_lesson.py --topic hair 一体化 --limit 4
python scripts/find_lesson.py --course BV1vxaV6yEQj SDF
```

返回最贴近问题的 1–3 个操作点，写清课名、P、看哪处变化。时间点是观察窗口或动作附近的入口。可输入课号和时间（分:秒或时:分:秒），也可粘贴带 t 参数的原片长链接。区分输入位置与最近标注，两者距离较远时先回看再判断具体动作。展示练习时指出哪些是迁移应用的做法。用户要找具体版本时保留原 BV 号，同题重收录可能有剪辑差异。用户要看新片段时打开对应视频画面重新核对。
