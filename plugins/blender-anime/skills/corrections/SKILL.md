---
name: corrections
description: "在 Blender 用 GNM Body 做四肢对照，复查和修正已有动漫角色的人体比例、肌肉走向与动态体积，检查骨架层级、绑骨与蒙皮权重，排查穿甲后手腕折弯、双持握枪、跑姿、收枪滑步和跳跃落地问题。适合按反馈逐项返修或专项检查。"
---

# 把反馈还原到具体部位和出错时刻

先确定定稿、左右侧（角色自身）、问题姿势或触发瞬间。把“太壮”“像面条”“脚折返”改写为能对照的现象，保留一项已认可的特征作回归检查。只要求检查时输出诊断和证据。要求返修时在可回退版本里针对原因改动，按原条件重放。

## 选择检查路径

整套检查、跨阶段返修或沉淀下一轮复测用例时，先用[流程覆盖表与复测记录](references/pipeline.md)确定范围，再进入相关专项。

- **人体不自然、肌肉或关节有问题**。按[全身骨点、肌肉与动态体积](references/anatomy.md)从骨架、素体到明暗逐层排查。需要量化局部粗细时用[截面测量](references/section-profile.md)。
- **绑骨检查、关节翻转或蒙皮异常**。按[骨架、约束与权重](references/rigging.md)从控制器追到实际变形骨和交付网格。
- **穿上就变形、双持别扭、衣服贴图走样**。按[贴合、持握与表面](references/equipment.md)分开验手、甲、道具和材质。
- **脸尖、下唇突**。固定头部俯仰和焦距，比较中性与张口、灰模与色块。用[下巴与嘴唇三视角对照](../turnaround/references/jaw-lips.md)决定改下颌、表情还是唇线。
- **站姿、走跑、跳跃或转接异常**。按[重心、摆臂和接触时序](references/locomotion.md)区分循环本身、过渡叠加和运行时修正。只做 Blender 任务时在场景里复现。

## 复用检查工具

有 Google GNM Body 时按[四肢对照](references/gnm-body.md)检查左右差、关节段长比和姿势压缩，单列缺测截面。

保存版本可用 [rig_audit.py](scripts/rig_audit.py) 查绑定和权重、[section_profile.py](scripts/section_profile.py) 测肢体截面、[contact_trace.py](scripts/contact_trace.py) 追踪鞋底标记。用法与证据边界分别见绑骨、截面和动作专项。需要快速检查已有角色时按问题只运行相关工具。复测前核对文件、动作来源、左右侧屈伸角与步相，报告里标出相同姿态的重复采样。

按问题记录「基准 → 最明显的帧和视角 → 证据支持的原因 → 改动 → 同条件复测和剩余疑点」。区分已观察与推测，标明测试覆盖到工程、回读还是实机。需要整体验收时再用[交付验收](../review/SKILL.md)。


## 专项工具

先核对当前工程和用户指定的交付目标。

按任务选择 [blender-character-rigging](../../library/skills/blender-character-rigging/GUIDE.md)、[blender-asset-qa](../../library/skills/blender-asset-qa/GUIDE.md)。以 Blender Anime 的角色规范和用户要求为准。外部文档中的 skills/ 路径相对于插件的 library/，SKILL.md 已改为 GUIDE.md。独立脚本路径相对于各自指南。用 python -B skills/blender-core/scripts/run_in_blender.py --list 查可用工具。
