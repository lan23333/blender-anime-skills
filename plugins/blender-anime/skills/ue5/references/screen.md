# 屏幕效果与复检 · P15–P16 实践

这里把等距定义为同一输出分辨率下，改变相机距离后沿轮廓法线测得的像素宽度近似不变。先问清是否实际要求世界空间宽度。单独的 Fresnel 对曲率和视角敏感，无法保证像素宽度。

只做几何描边时直接看 P16。做边光时，[P15](lessons.md#p15-等距边缘高光) 把邻域深度变化和随距离淡出分开，再用模板限定对象。以下方向权重、取样和防穿透公式为迁移设计。把边缘检测、距离和模板分别输出灰阶，逐层相乘。距离项可取 1−smoothstep(Near,Far,SceneZ)，Far 必须大于 Near。测试宽度时先禁用距离淡出，避免把强度变化误判为宽度变化。

## 先证明能选中可见角色

1. 查目标平台、项目 Custom Depth-Stencil Pass 是否支持模板、已有编号用途、网格 Render CustomDepth Pass 和当前后处理挂载点。复用可用的独立非零编号。没有可区分的缓冲时，先说明依赖和影响范围。若整张网格共用一个值，不假设能单独选头发。
2. Material Domain 选 Post Process。SceneTexture 选 PostProcessInput0，其 RGB 原样接 Emissive Color，挂载到实际相机或生效的后处理体积。先确认开关无色差，再分别预览 SceneTexture 的 SceneDepth、CustomDepth、CustomStencil 的 R。深度做范围映射便于查看，模板和深度关闭过滤。
3. 用 ScreenPosition 的 ViewportUV 接 SceneTexture 的 UV。UE5.7 内置节点会将显式输入换算到目标纹理空间，勿再手动做一次转换。可在引擎源码 HLSLMaterialTranslator.cpp 的 ViewportUVToSceneTextureUV 调用处复核。相邻位置用 ViewportUV + direction * WidthPx / ViewSize，ViewSize 取当前通道视口宽高。手写纹理读取时须另核对缓冲 UV。窗口非全屏、动态分辨率或 TSR 下，当前通道像素和最终像素可能不同。按目标输出宽高换算，先用 100% 屏幕百分比作基线。

```
visible(p) = (Stencil(p)==ActorID) AND abs(CustomZ(p)-SceneZ(p)) <= tolerance
```

以 If 比较，布尔交集用 Multiply。两种深度须同空间、同单位。先设小容差，只增加到能消除目标面误判。用墙挡住一半角色验证隐藏部分为黑。半透明材质可能不写场景深度，单靠此式无法可靠处理。不要放大容差来掩盖整块缺失。

## P15 内侧边光

取四个轴向单位方向，斜线有缺口再增至八个，斜向也归一化。q 是向外试采的位置。对每个方向做以下测试，越界样本忽略。

```
gap = SceneZ(q)-SceneZ(p)
edge = visible(p)*(1-visible(q))*smoothstep(z0,z1,gap)
rim = max_over_directions(edge * saturate(dot(direction,Light2D)))
```

z1>z0>0，用来拒绝邻近同平面。可先关方向项确认整圈。Light2D 用指向光源向量沿相机右、负相机上方向投影后归一化，长度接近零时淡出方向项或使用整圈。多相机要分视图传值。将 rim 乘色与强度后加到输入颜色，注意色调映射前后的亮度差。此式排除同编号内部轮廓。需要衣袖对身体的边光时另按部位或深度断差控制。背景紧贴角色会削弱深度边光。

## P16 法线外扩描边

[本课 P16](lessons.md#p16-描边) 的主线是额外的描边网格。此路径可独立于屏幕效果使用。以下是迁移建议。

1. 先用重合的两颗球验证，再给角色加一次外壳绘制。附加骨骼网格需保持同变换、同姿势和对应 LOD。检查 Leader Pose、表情形变、布料、发片位移和动画，避免相对滑动。外壳通常关闭投影和碰撞，避免写入其他效果依赖的辅助深度。
2. 用 VertexNormalWS × WidthWorld × WidthMask 接 World Position Offset。先用常数线宽和醒目纯色 Unlit 验证。只保留背面，可在未反转绕序的壳上使用 Two Sided + Masked，以 saturate(−TwoSidedSign) 控制 Opacity Mask。若网格已反转，重新核对面向与扩张向量，避免二次反转。正面整块变黑时将 WidthWorld 置零检查剔除和层次。
3. 不参与描边的眼球、眉睫、发影等槽可在外壳使用恒零 Opacity Mask。眼眶等局部区域用现有顶点色或已核实的贴图遮罩减小 WidthMask。顶点阶段采样纹理需显式 mip，网格稀疏处的细边界可另由像素阶段裁剪。若只改宽度仍在眼内露线，直接排除对应片元。
4. 硬边顶点处多个法线把相邻三角形推往不同方向，会开裂。用球体和硬边立方体对照。为壳单独准备跨接缝平滑的扩张方向，保留原材质的硬边法线。检查动画、剔除包围盒和远处 LOD。固定世界线宽会随距离改变屏幕宽度，要求恒像素时可用以下方案。

## 可选的屏幕空间外线

复用同一套采样，单独设置线宽和颜色。外线只画在背景侧，优先保留更近的遮挡物。

```
stroke = (1-visible(p))*max_over_neighbors(visible(q)*(SceneZ(p)>SceneZ(q)+bias))
output = lerp(inputColor + rim*RimColor, InkColor, stroke*InkOpacity)
```

先测 1–2 像素。较粗线应纳入中间半径，避免跳过发梢。若只用四向采样，斜边可能更窄。线条断续先看 visible 和深度差，再检查 AA、后处理顺序和 LOD。已有反壳时先关一路排除双线。只有法线外壳时可跳过屏幕深度和模板设置。

## 实机核对

- 记录角色、关卡、运行模式、姿态与动画帧、灯光、相机变换与 FOV、曝光、分辨率、屏幕百分比、AA、LOD 和后处理顺序。等着色器编译及曝光与时域历史稳定。保持一致，逐项开关，比较原图、中间遮罩、结果。
- 正面与 45° 检查鼻影和眉毛，转头及左右扫光检查反向和跳变。背光、顶光、两人同框检查异常值与共享参数。固定灯旋转镜头，检查发束、布料、金属反光是否分得开。
- 近远两个距离在相同轮廓段垂直量线宽，记录实测像素。再用真实屏幕百分比、窗口调整、相机移动与前景遮挡复验漏光、闪烁和拖尾。对比关闭效果时的 GPU 耗时和采样开销。
- 检查材质编译错误、运行时实际绑定和重开后是否保留。仅完成节点草案或静态核对时如实标注，给出下一项可执行的验证动作。
