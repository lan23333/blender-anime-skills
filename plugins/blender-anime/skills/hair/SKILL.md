---
name: hair
description: "在 Blender 中按参考制作或改造二次元刘海、马尾、发辫与发片。修正管状发束、截面扭转、发根接缝和穿插。几何正常的挑染或高光交给贴图或材质。"
---

# 从头部和主镜头确定发束

先看头皮、发旋、分缝、扎点和眉眼。已有发型先查路径方向、共享截面、修改器和绑定。[检查工具](../guide/references/workflow.md)的 `profile_users` 可列出会一起变化的其他路径。保留原发型，在副本上制作，单独改一束时先解除它与其他束不必要的数据共享。

## 按要改变的部分选做法

- **建主束**。宽刘海可从少量面片拉出外缘与纵脊。长发用路径配闭合的扁截面，先定根、中、尖和离头皮的距离。主束遮挡成立后再加分叉，错开尖端长度与拐点。
- **圆管或翻面**。整束太圆就压扁倒角截面。局部胖瘦改控制点半径，宽面朝错方向改倾斜。用 `spline.points` 或 `bezier_points` 上的 `radius`、`tilt` 分别控制，倾斜按弧度连续变化。检查路径方向和截面原点后再加采样。
- **发辫**。先确认已有编织几何的局部长轴、起点和长度，用曲线修改器贴路径。没有编织源时先做交替跨越的重复单元，检查接缝再沿路径弯曲。
- **发根黑线**。关闭描边并换纯色判断。真实裂缝才在独立网格副本上清内面、对点和桥接。可动的分层发片保留独立。只有底色脏时去[贴图](../paint/SKILL.md)，随视角跳动的亮带去[材质](../shading/SKILL.md)。

## 交付前

与头部同框看正面眼眉遮挡、侧面弧度、头顶交叉和仰视眼尾。保留可调路径、截面和用户要求的网格版本，确认不会同时渲染两份。[同机位预览](../guide/references/workflow.md)可比较修改前后。

按需看[截面和接缝详解](references/hair.md)。[发束工程](assets/strands.blend)和[生成脚本](scripts/build_strands.py)可查实现，生成脚本仅用于独立场景。[课程参考](../guide/references/lookup.md)另列。

按设定验收时用[交付验收](../review/SKILL.md)核对主发束与脸部遮挡，回读导出确认截面。


## 专项工具

二次元刘海和马尾用本专项控制发片轮廓。仅在需要毛发曲线、绒毛或游戏发卡时使用 groom，保留原发束。

按任务选择 [blender-hair-grooming](../../library/skills/blender-hair-grooming/GUIDE.md)。以 Blender Anime 的角色规范和用户要求为准。外部文档中的 skills/ 路径相对于插件的 library/，SKILL.md 已改为 GUIDE.md。独立脚本路径相对于各自指南。用 python -B skills/blender-core/scripts/run_in_blender.py --list 查可用工具。
