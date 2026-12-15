# 卡通着色、脸部阴影与描边

## 决定走哪条路

- 已有项目着色器，先用当前引擎和原节点拍基准图，检查贴图通道、色彩空间、灯光驱动和描边来源。保留能工作的材质，只修对应分支。
- 已装课程预设，按其端口实际含义接线。没有时可使用[随附原生节点库](node-library.md)，或按下方逻辑手搭。库是为这项技能重新实现的练习材料，未包含作者的插件、材质、模型或贴图。
- 做手绘 Q 版，先让底色、线条与分区在平光下成立。需要场景光移动时再拆明暗、高光和投影。目标是引擎实时资产时，保留贴图、色阶、轴向和公式说明，验证目标引擎的材质。Blender 节点组不会自动随普通网格导出完整迁移。

## 从干净底色增加一个个可关闭的效果

1. **还原输入**。在材质副本中让底色单独经自发光显示，确认 UV、色彩和原画关系。纹理按实际编码读取，普通颜色图常用 sRGB，遮罩、阈值、法线等数值图用 Non-Color。同一图像数据块若兼作颜色和数据，先拆开设置。比较时保持视图变换、曝光、背景一致。[爻光底色与顺序 00:44](https://www.bilibili.com/video/BV1W3WT6HEiw/?p=1&t=44)、[Blender 色彩空间](https://docs.blender.org/manual/en/latest/render/color_management/color_spaces.html)
2. **建立明暗边界**。用同一空间的单位法线 N 与指向光源的单位向量 L 求点积。调分界位置、过渡带宽和边缘软硬，再决定亮、中、暗三色。检查主光从正面移向背面时色块的运动。主光方向、明暗形状和阴影颜色分开控制。[方向控制 P6 03:14](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=6&t=194)、[光照与法线 P6 05:30](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=6&t=330)、[控制边缘 P7 01:43](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=7&t=103)、[渐变取色 P8 00:31](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=8&t=31)
3. **分材质和分区域**。白发的暗面可以先试冷色，深色衣料留纹理层次。亮部与暗部都要转着看。皮肤和衣服占同一张底图时，用同一黑白遮罩分别混合两套亮色、中色、暗色，边界才会随光保持一致。[逐部位配色 02:14](https://www.bilibili.com/video/BV1W3WT6HEiw/?p=1&t=134)、[一张遮罩分三档 03:09](https://www.bilibili.com/video/BV1W3WT6HEiw/?p=1&t=189)。若用多级灰度 ID 划分多个区域，按区间解码并单独预览，避免线性过滤在交界处拼出第三种材质。[灰度分区 P11 04:57](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=11&t=297)、[按 ID 调光 P12 03:55](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=12&t=235)
4. **区分投影、遮蔽、固定暗纹**。转灯会移动的是光照层。缝隙处的近距离遮挡可用 AO 后接渐变，再混入带颜色的暗部。画在衣褶里的固定暗部，用单独遮罩与阴影色相乘。已有手绘深色时降低叠加量。若整块发黑，单看遮罩极性、混合系数和颜色输入，再决定是否反相。[AO 与颜色 P9 01:55](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=9&t=115)、[固定阴影 P12 00:38](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=12&t=38)、[衣褶遮罩 03:35](https://www.bilibili.com/video/BV1W3WT6HEiw/?p=1&t=215)
5. **最后开高光、边缘光与描边**。先让明暗独立可读，再逐个开启。菲涅耳或视线与法线的夹角能给边缘光形状。单独调整宽度、软硬和亮度。它是随视角变化的亮色，不代替外轮廓线。[硬边与软边 P10 01:15](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=10&t=75)、[动态边缘光 P51 02:58](https://www.bilibili.com/video/BV1P3E96gE9A/?p=51&t=178)

使用 Shader to RGB 时核对引擎。该节点限 EEVEE。手算方向和色阶可以跨引擎使用，但不会自动计入其他物体的投影。需要真实遮挡时再加入适合目标引擎的光照分支。见 [Blender Shader to RGB](https://docs.blender.org/manual/en/latest/render/shader_nodes/color/shader_to_rgb.html)。

## ILM 通道核对

先把拆出的单通道当灰阶显示。找一个应当受影响和一个不该受影响的位置，开关该效果做对照。下表只描述课例，接入现有工程以工程实图为准。

| 可琳示范 | 如何制作或使用 | 错误征兆 |
| --- | --- | --- |
| R 金属 | 对照底图抠出金属区。用 R 混合普通明暗与金属结果 | 皮肤也反光，先查通道和混合顺序 |
| G 固定暗部 | 单独画稳定的暗部形，G 作为正片叠底系数 | 受光侧也大面积发黑，查反相或二次压暗 |
| B 自选 | 可放发光或高光等额外信息。没有定义时关闭 | 全头同亮或衣服自发光，先断开本路 |

证据见 [ILM 绘制 P5 02:02](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=5&t=122)、[蓝通道的选择 P5 02:56](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=5&t=176)、[金属接线 P22 01:23](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=22&t=83)、[固定暗部接线 P22 04:47](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=22&t=287)。三通道是可独立叠加的信息，多档灰度 ID 则描述每像素属于哪一类。转换前先写明对应表。

**金属**。把法线变换到相机空间，取 XY 乘 0.5 再加 0.5 采样 MatCap。确认源法线在哪个空间，避免重复变换。先看反射带是否跟着视角移动，再限定到金属遮罩，最后调暗部下限、亮带与偏色。[MatCap 采样 P11 01:13](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=11&t=73)、[法线变换 P11 02:15](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=11&t=135)

**头发高光**。用 UV 图画出设计位置，再与中央亮、边缘暗的视角衰减相乘。对背光侧可再乘受光权重，别让高光绕到每束背面。先看纯黑白图，再调色和亮度。[两张图的分工 P13 01:18](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=13&t=78)、[掠射衰减 P13 03:12](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=13&t=192)、[正面画高光形 P80 29:36](https://www.bilibili.com/video/BV1P3E96gE9A/?p=80&t=1776)

## 脸和眼睛另做判断

- 给脸部独立材质或可控遮罩，保留眼白、虹膜、睫毛和眼上阴影各自的控制。眼白变灰时可将其三档颜色调近。检查透明眼影的材质方法、排序、前后间隙和描边。课里的旧版透明开关须对照当前 [EEVEE 材质设置](https://docs.blender.org/manual/en/latest/render/eevee/material_settings.html)。[眼白与眼上阴影 04:20](https://www.bilibili.com/video/BV1W3WT6HEiw/?p=1&t=260)
- 需要脸部明暗按设计越过鼻梁，使用脸专用阈值图。导出最终脸 UV，用同一画布画一组黑底白区逐步扩张的遮罩。示范用了约 6–8 张，眉弓、鼻尖与嘴角的过渡要有意设计。顺序固定，去掉 UV 线稿再导出。[按角度绘制 P15 00:32](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=15&t=32)、[鼻部的变化 P15 01:09](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=15&t=69)
- 课程用外部生成器合成灰度场，再将采样值与随灯光变化的阈值比较。先在平面手动扫阈值，确认形状和明暗极性。将光方向变换到头部局部坐标，用前后分量推阈值，左右分量决定是否镜像采样。按实际 UV 中心处理。脸不对称、脸分散多岛或使用半脸重叠 UV 时，先验证坐标是否可镜像。必要时使用两份独立数据。[课例外部生成 P16 00:30](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=16&t=30)、[阈值比较 P17 01:20](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=17&t=80)、[正向点积 P18 03:12](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=18&t=192)、[反向采样 P19 02:40](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=19&t=160)、[落实到脸部材质 P23 04:06](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=23&t=246)
- 正、侧、背光各看一次，再固定光源只转头。阴影若粘在世界方向，排查头部基准与局部光向。如果左右相反，先分辨采样翻转和颜色反相。单张脸图不能代替刘海投影。可选的[灰度场生成与接线](node-library.md)提供一个独立实现。

## 描边和出图

在最终相机与交付分辨率下定粗细。先身体与外发，再细调脸和小饰品。眼白、高光、眉睫、贴花若已有画线或独立轮廓，先关掉重复描边。交界局部发黑时临时关闭描边验证，再减小相应顶点组权重。检查眼眶、腋下、肩饰、发尖、裙层。[相机中调线宽 P51 04:29](https://www.bilibili.com/video/BV1P3E96gE9A/?p=51&t=269)、[局部减权 P24 01:44](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=24&t=104)、[检查相近表面 05:44](https://www.bilibili.com/video/BV1W3WT6HEiw/?p=1&t=344)

缺课程插件时，可用副本做外扩背面壳，或用当前引擎提供的线条方案。外扩壳检查缩放、法线朝向、背面剔除、顶点组方向与内部相交。固定世界厚度在透视远近处会变像素宽度。需要恒定像素描边时改用屏幕空间方式或相机相关控制。

最后在中性背景和目标背景各看一次，确认主轮廓、眼神、发色和最暗衣料都能读清。确认活动相机、分辨率百分比、透明背景与保存路径。出图后打开实际文件，检查色偏和裁切。[相机视角 P25 03:28](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=25&t=208)、[出图设置 P26](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=26)、[保存渲染结果 P18 06:09](https://www.bilibili.com/video/BV1P3E96gE9A/?p=18&t=369)。
