# GNM Body 四肢对照

用 Google GNM Body v4 中性模板对比上臂、前臂、大腿、小腿的长度比和粗细分布，同时比较角色本身变形前后与左右差异。保留风格化比例。模板只是单个参照，不能代表人群范围或动态肌肉模拟。

## 准备

从 [Google 官方仓库](https://huggingface.co/google/gnm-v4/tree/8d61589a34a9d2edbaf29a36bf280421f3aab632/v4_0) 取固定版本，模型单独保存。首次下载可用 PowerShell，之后[脚本](../scripts/gnm_body.py)离线运行，每次读取前校验 SHA-256，仅加载数值及字符串数组。

```powershell
if (!(Test-Path "$HOME/gnm_body_v4.npz")) {
  curl.exe -fL https://huggingface.co/google/gnm-v4/resolve/8d61589a34a9d2edbaf29a36bf280421f3aab632/v4_0/gnm_body.npz -o "$HOME/gnm_body_v4.npz"
}
blender -b --factory-startup --disable-autoexec character.blend --python-exit-code 1 --python scripts/gnm_body.py -- --mesh Tide --rig Armature --material "Tide | Stretch knit" --material "Tide | Hosiery" --out check.json
```

在 corrections 目录运行。可用 --model 指定其他存放位置。--out 必须是新文件。优先指定素体材质，可重复 --material，避开硬甲、裙摆和道具。使用紧身衣时标明只看外轮廓。文件保存的当前帧用于对照，确认禁用自动脚本后驱动仍然有效。

默认关节链为 UpperArm、LowerArm、Hand 和 UpperLeg、LowerLeg、Foot，各带 _L 或 _R。--map 接收 JSON，例如 `{"bones":{"UpperArm_L":"upper_arm.L"},"extra_groups":{"UpperArm_L":["twist.L"]}}`。骨名同步映射同名顶点组。扭转骨仅在确认属于该段后才加入。

## 解释报告

- rest_proximal_distal 为上臂除以前臂、大腿除以小腿的关节中心距比例。gnm_proximal_distal 是相应模板值。
- 沿每段近端至远端 20%、35%、50%、65%、80% 处切平面。保留组权重至少 0.25 的边交点，取 12 个方向的平均投影宽度。交点少于 6 或角度缺口大于 90 度记 null。缺测不能判通过，断面不闭合或混入其他表面时用[截面测量](section-profile.md)复核。
- normalized_vs_gnm_pct 比较各自宽度除以段长后的比例。side_vs_opposite_pct 比较基础网格本侧与对侧。evaluated_vs_rest_pct 比较场景求值网格与基础网格，包含形态键及所有可见修改器。正值表示更宽，负值表示更窄。原始模板和场景单位独立。
- 先查单侧异常和姿势压缩，再对照[权重](rigging.md)与[肌肉轮廓](anatomy.md)。必要时复测中立、屈伸极值和镜像姿势。禁止按模板差值自动修改角色。
