# 基础与分材质 · P1–P7 实践

## 从课程画面到节点

- [P3 通道检查](lessons.md#p3-逆推贴图功能) 和 [P5 衣料分析](lessons.md#p5-衣服知识点拆分) 可配对使用。给一个测试实例暴露 TextureSampleParameter2D 和 StaticComponentMaskParameter，逐通道观察。若频繁切换导致重编译，改用线性 RGBA 采样与单热向量 DotProduct，如 (0,1,0,0) 只取 G。法线要另用匹配的采样类型。
- [P4 皮肤](lessons.md#p4-皮肤材质) 的角度遮罩可用 1−saturate(dot(N,V)) → SmoothStep → Lerp 演练。P4 画面使用顶点法线，若像素阶段不能直接取 VertexNormalWS，可经 VertexInterpolator 传递再归一化。PixelNormalWS 可能包含细法线，二者效果不同。亮边压过裙下阴影时，把 AO 混合放在亮边之后测试。
- [P6 法线](lessons.md#p6-衣服基础材质) 与 [P7 衣服质感](lessons.md#p7-衣服质感) 先核对法线和光向坐标系，再拆分 GGX 与 Matcap。若材质函数要求切线空间光向，TransformVector 将世界光向转至切线空间。已是粗糙度的图不要反相。
- 自拟 Matcap 练习可用 R=normalize(cross(Up,V))，U=cross(V,R)，uv=0.5+0.5*(dot(N,R),−dot(N,U)) 采样自有高光图。Up 与 V 平行时改用相机右轴投影到垂直于 V 的平面。若亮面翻转，先看 UV 红绿渐变确认轴向。用独立强度和区域遮罩控制混合，避免同时叠满 GGX 与 Matcap。

## 输入和调试

1. 在运行时记录网格各 LOD 的 Section → Slot → 实例 → 父材质。若改了实例没变化，先替换成明显纯色，核查构造脚本、动态实例和 LOD 重映射。
2. 为每张数据图记录 UV 集、通道、范围、导入设置与置信度。TextureCoordinate → TextureSample → ComponentMask → 临时 Unlit Emissive。逐通道换成 0、0.5、1，分别看覆盖范围、对亮带宽度和强度的影响。缝隙固定变暗可能是 AO，大片硬分区可能是 ID，亮暗反转可能是光滑度。用第二种光向再验证。
3. 色彩图按原编码导入。线性遮罩关 sRGB，使用匹配的 Masks 或 Linear Color 采样。法线用 Normalmap 压缩和 Normal 采样，先用平法线确认凹凸方向。不要二次解码。若不存在控制图，先用材质槽或常量建立基线，明确哪些精度需要另画遮罩。

## 光照接线

- L 是表面指向主灯的世界单位向量。方向光以负 Forward Vector 为起点，在朝光平面上验证 dot(N,L) 接近 1。由灯光控制器更新 Material Parameter Collection 的向量，材质 CollectionParameter 取 RGB。V 用 CameraVectorWS，N 用 PixelNormalWS，均在世界空间。不要让依赖 PixelNormalWS 的结果再接回 Normal。
- 头部世界单位轴 F、R、U 分别向脸前、角色右、头顶。按骨骼真实朝向校正，剔除缩放。在动画姿态更新后读取头部 Socket 世界旋转，把轴写入该角色各槽的动态材质实例（MID）。两人同时相反转头用于检测参数串用。
- 要接收场景真实投影、多灯和反射，优先延续 Default Lit 或项目既有光照路径。给 Base Color 输入固有色，按区控制 Roughness、Metallic、Normal。已经烘进底色的强明暗再受照容易双重变黑。常规表面图没有可随意读取的主灯阴影衰减值。
- 要手控色阶，可用 Surface / Unlit 的 Emissive 输出最终线性颜色。它不会自动接收场景光照或投影。需要动态遮挡时查项目是否已有可采样的可见度输入，否则说明近似范围。需要真实投影时评估 Lit 路径。不要把整个着色结果又叠给 Lit 的 Emissive。

## 一条可拆解的 Unlit 节点链

以下均为伪代码。dot、smoothstep、lerp 分别对应 DotProduct、SmoothStep（Min、Max、Value）、LinearInterpolate。所有混合权重限制到 0–1。

```
x = dot(N,L)
w = max(Softness, 0.5*(abs(ddx(x))+abs(ddy(x))), 0.001)
lit = smoothstep(Cut-w, Cut+w, x)
a = min(lit, visibility)
diffuse = lerp(Base*ShadowTint, Base*LightTint, a)
result = diffuse * lerp(1, AO, AOStrength) + SpecColor*spec*a
```

三项 max 用两个 Max。导数仅用于像素阶段。visibility 白为见光，无输入取 1。先让 AO=1、spec=0，单看 a。试 Cut=0、Softness=0.04，阈值升高应收窄亮面。需要多段色相时用 a 作横坐标采样 Clamp 的一维色带，纵坐标取行中心，避免串行。若色带已经给出最终色，避免重复乘底色。

## 区分质感

- **皮肤**　先以手臂或颈部调较柔和的过渡，ShadowTint 保留暖色，减少偏灰的 AO。高光只在局部遮罩内低强度铺开。脸和脖子色差大时先比较纯底色，再比较明暗权重。
- **布与皮革**　同色样下先禁用细法线，保留深色褶皱层次。Lit 中让布更粗糙、皮革反射收窄，再加细法线。Unlit 可用 H=normalize(L+V)，spec=pow(saturate(dot(N,H)),p)*SpecMask。若 L+V 长度接近 0 则令 spec=0。先同强度比较 p=8 和 64，再独立调幅度。
- **金属附件**　用独立遮罩。Lit 检查反射环境、Metallic 和粗糙度，缺反射会黑。Unlit 可用 ReflectionVectorWS 采样自有环境立方图，以遮罩替换一部分漫反射，再调亮带。无环境图时用窄亮带作为近似并标明限制。把布料变亮无法修正错误的金属分区。
