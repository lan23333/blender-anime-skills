---
name: shading
description: "在 Blender 的 EEVEE 或 Cycles 中搭建、修复 NPR 卡通材质并出图。处理光向、三档明暗、ILM 读取、脸部阈值、头发高光、描边与相机输出。"
---

# 用同一相机定位需要改的着色分支

先记录引擎、镜头、视图变换、曝光、光向来源和输出规格。保留基准图，在目标材质副本上修改。共享节点组要局部修改时先独立化。已有可用材质只改相关分支。

## 按画面选操作

| 现象或目标 | 操作 | 验证 |
| --- | --- | --- |
| 底色与源图不符 | 暂时用自发光查看底色，核对采样 UV、颜色编码和曝光 | 关闭所有着色效果后仍有色缝就回[贴图](../paint/SKILL.md) |
| 做三档明暗 | 将同空间的单位法线和指向光源的单位向量点乘，控制两个分界和过渡宽度，再混合三档色 | 保持相机不动，反转实际使用的光向，亮面应换侧 |
| 金属、亮带或眼周黑线异常 | 单看遮罩通道及极性，逐个开关固定阴影、镜面、边缘光和描边。按相机像素宽度局部减线 | 单独转动相机，检查高光方向和重复轮廓 |
| 头转动时脸影反了 | 看头部局部坐标、左右采样、U 对称中心和阈值。蒙皮角色跟踪实际头骨姿态 | 先只转光，再只转头，对照鼻影与眼白 |

## 需要起始材质时

从[节点库](assets/anime-toon.blend)追加 `Material/AN_Study_Toon`，在测试槽先接入项目底图。`AN_Bands` 默认使用显式光向，单独移动场景灯不会改变这个输入。库的通道和脸影接线见[节点说明](references/node-library.md)。[阈值工具](scripts/face_field.py)需要按白区递增排列的遮罩。

用目标引擎渲染并打开保存图，验证视图变换、分辨率、透明背景和依赖。交付新版工程、所需贴图和用户要求的成片，说明光向由谁驱动。更多排查见[分支诊断](references/shading.md)。[课程参考](../guide/references/lookup.md)按需查看。

核对成片与定稿时，按[交付验收](../review/SKILL.md)区分几何、材质与镜头偏差。


## 专项工具

先保留脸部阈值、ILM、发束高光与原材质输出。仅对副本试用 toon_setup，固定机位和灯光比较。引擎端问题交给 [UE5](../ue5/SKILL.md)。

按任务选择 [blender-stylized-npr](../../library/skills/blender-stylized-npr/GUIDE.md)、[lookdev](../../library/skills/lookdev/GUIDE.md)、[anime-style](../../library/skills/anime-style/GUIDE.md)。以 Blender Anime 的角色规范和用户要求为准。外部文档中的 skills/ 路径相对于插件的 library/，SKILL.md 已改为 GUIDE.md。独立脚本路径相对于各自指南。用 python -B skills/blender-core/scripts/run_in_blender.py --list 查可用工具。
