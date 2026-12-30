---
name: character
description: "在 Blender 中按设定图制作或调整动漫角色灰模、Q 版素体、脸型、眼眶、眉睫和表情几何。检查手臂像面条、肘部收窄、手腕反折和前臂扭转。处理侧脸扁塌、嘴角变形与眼片穿插。"
---

# 校准体积，修到目标镜头成立

已有角色需要排查全身比例、肌肉轮廓、绑骨权重、持物和走跑接触时，用[人体与动作修正](../corrections/SKILL.md)定位并复测。

保留原头接新身体、脖子显长或颈围突然收窄时，按[头身接合与颈部验收](../neck/SKILL.md)区分比例、断口和领边问题。

脸太尖、下巴偏长、嘴唇显厚或嘴角夹住时，按[下巴与嘴唇三视角对照](../turnaround/references/jaw-lips.md)分别检查形体、表情和着色。

上肢像软管或握持不自然时，先看[肩到腕的造型与变形](references/arm-anatomy.md)，区分基础体积、蒙皮和衣甲遮挡。

按三视图起形、局部截图回配或转头走样时，先用[三视图建模与校脸](../turnaround/SKILL.md)确定各视图的取舍。

把正侧参考按足底、胯、肩、下巴和眼线对齐。先用相同投影看现有模型，区分镜头畸变与形体问题。保留原工程、镜像中心和绑定关系。

## 根据目标动手

- **从零做灰模**。用半边低段网格建立颅腔与下颌，补后脑、颈肩、胸廓和骨盆，再用关节位置定四肢长度。先看头身和负空间，再加眼口环线。Q 版重点核对头重心和四肢辨识度。
- **正面像，侧面塌**。锁定正面宽度，侧视分层调整额头、鼻唇、下巴和颌底的前后位置。大范围衰减先校体积，再从斜视收眼角和面颊。轮流显示和隐藏发型占位检查眉骨与耳根。
- **侧看眼面歪斜、眼片浮起或眼球穿出**。直接按[眉眼与视线](../turnaround/references/eyes.md)区分板眼、球眼和眨眼轨迹。仅虹膜纹理偏移时查[贴图](../paint/SKILL.md)。
- **表情切换**。离散表情逐套检查旧片是否隐藏。连续变形沿用原点序，先查 Basis 与各形态键的影响，避免在有键网格上直接增删点。试闭眼、张口和叠加表情。

保存新版本，用[同一组机位](../guide/references/workflow.md)对照正、侧、四分之三脸和目标表情。说明只有单张参考时推断的深度。需要更细的眼部拓扑时查[三种眼睛结构](references/shape.md)。[课程参考](../guide/references/lookup.md)按需查看。

需要按定稿验收时，用[叠图检查](../review/SKILL.md)核对五官、耳根和颈肩，单列多视图矛盾。


## 专项工具

先按设定确认面部体积。雕刻、拓扑变化要在形态键之前完成。已有表情时保持顶点顺序。

按任务选择 [character-artist](../../library/skills/character-artist/GUIDE.md)、[blender-sculpting](../../library/skills/blender-sculpting/GUIDE.md)、[blender-facial-shapekeys](../../library/skills/blender-facial-shapekeys/GUIDE.md)。以 Blender Anime 的角色规范和用户要求为准。外部文档中的 skills/ 路径相对于插件的 library/，SKILL.md 已改为 GUIDE.md。独立脚本路径相对于各自指南。用 python -B skills/blender-core/scripts/run_in_blender.py --list 查可用工具。
