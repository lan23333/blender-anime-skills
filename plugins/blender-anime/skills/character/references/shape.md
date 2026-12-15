# 参考、素体、五官与表情

## 先校准正侧图

1. 记录目标用途与主镜头。正交三视图用来量体块，带透视的立绘用来确认气质、遮挡关系与节奏。只有单图时，给出可回退的侧后假设。标注头顶、下巴、肩、腰、胯、膝和足底的高度。头高量到颅顶，帽檐与发量另算。
2. 从正交正视添加参考图，侧视添加另一张，或绕竖轴转 90° 再对齐。统一足底、眼线和身体中线。用对象不透明度或 `Alt+Z` 核对。检查是否镜像、不同视图姿势是否一致。关掉参考的可选性，避免误拖。[复制并转侧面 P22 04:18](https://www.bilibili.com/video/BV1P3E96gE9A/?p=22&t=258)、[参考与线框 P81 02:00](https://www.bilibili.com/video/BV1P3E96gE9A/?p=81&t=120)
3. 先定头身比，再是躯干、四肢、颈部连接，最后调面部。正面管宽度与高度，侧面管前后厚度。具体轴按当前模型确认。先固定对准的一轴，再微调另两轴。每次回正交视图都加看一次四分之三视角。[退远看全身 1:03:23](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=3803)、[头部与手臂 P52 06:23](https://www.bilibili.com/video/BV1P3E96gE9A/?p=52&t=383)、[转入眼眶 P52 19:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=52&t=1177)
4. 两张参考互相冲突时，先检查图片缩放、视图透视、头部转角和脚底线。仍冲突则优先保住主视图的剪影和眼神，以侧面限定合理深度。脸在正面像、转一点就塌，多半需要改厚度、眼窝和颊弧。[正侧图有偏差 P81 14:43](https://www.bilibili.com/video/BV1P3E96gE9A/?p=81&t=883)、[多视图取舍 P40 34:22](https://www.bilibili.com/video/BV1P3E96gE9A/?p=40&t=2062)

## 选网格起点

有合法可用的素体，先看轮廓、网格流向、修改器、形态键、骨架、比例与 UV。保留一份原件。课例中的多个步骤从已有头模或素体开始，不能默认用户持有同一套文件。只改轮廓且要保留表情时，优先用现有拓扑编辑或晶格，避开改变顶点数或顺序的重建。

没有素体时，可用以下补充路径起形。先以低面数圆体或细分方体概括颅顶、脸颊和下颌，按比例放好胸廓、骨盆与四肢，确认关节弯折位置才决定连接方式。镜像侧的中线先归到本地对称面。尽量由稀疏控制笼完成体块，密度随轮廓曲率、表情与弯折需求增加。用平滑预览同时看线框，避免靠盲目细分处理凹凸。[从圆头开始 P2 06:00](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=360)、[点心的五瓣轮廓 P2 03:30](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=2&t=210)、[给每圈线一个用途 24:09](https://www.bilibili.com/video/BV1oZJk6wEFF/?p=1&t=1449)、[调间距 28:13](https://www.bilibili.com/video/BV1oZJk6wEFF/?p=1&t=1693)

- Q 版要先守住脸颊负形、眼间距、下巴与短肢轮廓。关掉头发和帽子检查颅顶，再带回发型看脸被遮了多少。玩偶外套在颈部收小、腹部鼓出，让侧面也有支撑。[面颊体积 P28 10:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=28&t=625)、[外套腹部 P41 25:11](https://www.bilibili.com/video/BV1P3E96gE9A/?p=41&t=1511)
- 较写实比例或需要动作的角色，肩口环线要能过渡到胸背，关节内侧留压缩空间、外侧留伸展长度。用一个抬臂与一个屈膝姿态验证。服饰遮住身体时仍要检查体积，按需要在导出副本中剔除永远不可见的部分。[肩口衔接 P22 31:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=22&t=1891)、[服装拆件](../../wardrobe/SKILL.md)

## 眼睛有三条可复现路径

| 画面需求 | 主步骤 | 失败时看哪里 |
| --- | --- | --- |
| 简单贴绘、少数正面表情 | 在脸上选覆盖眉睫和嘴部变化范围的面，复制分离，保留一点绘制余量。可直接手绘脸或设置独立透明图层 | 检查边界是否切断眉梢，转头是否闪烁，透明区有没有投影。[决定面片范围 P25 02:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=25&t=130) |
| 趴在曲面上的独立眼片 | 平面细分成柔和椭圆，先对准目标曲面，再用缩裹贴合，按最终预览修偏移与边缘 | 隔离检查缩裹目标、法线与修改器顺序，防止背面吸附或边缘浮空。[眼片起形 P3 12:26](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=3&t=746)、[缩裹与细分 P3 14:09](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=3&t=849) |
| 近景、需要转头的立体眼眶 | 沿眼眶保留窄厚度，向后挤出遮挡内侧。另做眼白、虹膜与上睫毛。眼片可从朝向镜头的圆柱端面起形，再调扁、旋转与偏移 | 确认侧视不突眼、仰视无洞、高光与瞳孔不穿眼皮。[眼窝内收 1:23:48](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5028)、[圆眼片 P53 32:29](https://www.bilibili.com/video/BV1P3E96gE9A/?p=53&t=1949)、[深度与角度 P53 38:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=53&t=2311) |

**上睫毛**。先在眼眶取一段面，复制、原位分离，贴着上缘调外轮廓。做清眼头、最高点、外眼角和末端小尖，保留外眼角较厚的节奏。用斜视和仰视检查是否挡住眼球。眉毛按表情独立。眼下小标记可在贴图中完成，需要独立切换时保留面片。[取面做睫毛 P53](https://www.bilibili.com/video/BV1P3E96gE9A/?p=53)、[拉出睫毛尖 P3 09:55](https://www.bilibili.com/video/BV1Dkja6SEdK/?p=3&t=595)、[眼片前后关系 P55 53:30](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=55&t=3210)

**表情**。课例在中性表情基础上另做眼、嘴组合，眉毛位置没变就复用。按状态分组，例如 `Eyes_Open`、`Eyes_Smile`、`Mouth_O`。视口和渲染可见性一起确认，同一时刻只显示要用的组合。张嘴时先看嘴角和弧度，再加口腔深色、舌与亮面。不要让两个表情同时占同一深度。[第一套眼部 P35 36:07](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2167)、[保留眉毛 P35 43:02](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2582)、[仰看间隙 P50 1:08:31](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=50&t=4111)、[组合检查 P9 2:11:41](https://www.bilibili.com/video/BV1qv16z6ExL/?p=9&t=7901)

需要连续眨眼、口型过渡时，另选形态键或骨骼控制。保留 Basis，顶点对应与顺序不变，在 0、0.5、1 及两个表情混合时检查眼睑穿插和嘴角扭曲。绑定与变形前确认交付引擎支持的方式。见 [Blender 形态键](https://docs.blender.org/manual/en/latest/animation/shape_keys/introduction.html)。

## 离开灰模前

在同焦距和同构图下切纯色正面、侧面、四分之三面与仰视。先看剪影，再看中线、眼神、嘴角和两侧转折。关闭参考，检查耳后、腋下、颈根、下巴与眼睑内沿。眼神偏时先调瞳孔的朝向和露白量，脸发灰时切到平光分辨是网格还是着色。随后进入[头发](../../hair/SKILL.md)、[服装](../../wardrobe/SKILL.md)或[手绘](../../paint/SKILL.md)。

## 13 素体改形 · 从参考叠图到睫毛尖

调脸时要在局部特写和整张脸之间切换。先把贴图或参考关掉一次，记住眼窝、口角在灰模上的真实位置，然后再叠图。下表按处理问题的顺序查，不必照着直播的中场停顿播放。

| 要解决的事 | 回看操作 | 把动作迁移到新模型 |
| --- | --- | --- |
| 定全身基准 | [半身与正侧图 13:55](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=835)、[手臂末端 17:41](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=1061)、[胯侧轮廓 22:46](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=1366)、[小腿侧弧 29:06](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=1746) | 先确认两张图的足底在同一高度。姿势不同，先转整段手臂到大致方向，再调局部宽度。保留膝与肘的弯折点。 |
| 头对不上发型 | [斜视转正 39:12](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=2352)、[整头侧面对齐 50:38](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=3038)、[颅顶轮廓 51:53](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=3113)、[下巴侧线 53:08](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=3188) | 先把头当整体调整位置与倾角，检查颈根连接。停在侧面收下颌弧，侧脸厚度与发量分开判断。 |
| 眼神散或眼睛显小 | [单看空眼眶 1:05:48](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=3948)、[眼缘叠参考 1:09:39](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=4179)、[下眼睑连带调整 1:15:59](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=4559) | 先看眼眶开口和间距，再叠回参考。挪眼角时连着旁边一两排点做渐变，避免眼缘平顺、外圈却突然挤出皱褶。 |
| 嘴唇像一道刻痕 | [口角选区 1:18:29](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=4709)、[画出鼻唇侧弧 1:19:44](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=4784)、[近看嘴缝 1:21:04](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=4864)、[斜看下巴 1:22:19](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=4939) | 侧看鼻底、上唇、下唇到颏部的四次转折。把口角、唇中点和邻近面分开改。切平滑预览看唇中线有没有被抹掉。 |
| 眼窝显得像纸片开洞 | [眼缘后挤 1:23:48](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5028)、[扩大内圈 1:23:57](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5037)、[向后收口 1:24:05](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5045)、[看窝底放射线 1:25:00](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5100) | 编辑模式选眼缘边环，留一小段厚度，向后挤出内部空间。回正面稍展内圈，避免露出平直边墙。侧面确定深度，再向后缩小闭合。片中窝底可见放射形收点。需要变形时把汇点藏到内侧并试眨眼。 |
| 眼下出现暗坑 | [眼下到鼻侧补线 1:24:28](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5068) | 从平滑切到线框，看下眼睑到鼻翼是否突然跨过一张大面。先试滑动相邻点，再比较局部加线前后。 |
| 虹膜突出来 | [圆片叠瞳孔 1:26:05](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5165)、[侧看薄弧与副本 1:26:23](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5183)、[前后层次 1:27:17](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5237) | 先让正面的瞳孔落点对齐参考，再从侧面把厚度压到眼皮能盖住的程度。分清眼窝底面、虹膜和高光片的位置，斜看无闪烁后再复制。 |
| 上睫毛扁或悬空 | [先看弧形睫毛 1:29:55](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5395)、[调整尖端前后 1:32:25](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5545)、[侧面分叉 1:36:15](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5775)、[回看两处尖角 1:38:45](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=5925) | 先留贴着上眼缘的主弧，后半段略增宽，从外侧抽一大一小两处尖。到侧面把尖往前送，查眼角没有穿入面皮。 |

这一课后段还有骨架。[手腕和手掌对位 2:07:52](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=7672)、[头颈转到手部 2:09:56](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=7796)、[手指骨的位置 2:10:27](https://www.bilibili.com/video/BV1yd4r6FEZK/?p=1&t=7827)可用于认清关节与网格的关系。单独练权重和姿态验证时，转到[绑定与动画](../../motion/SKILL.md)。

## 01 P35 菲比 · 五套表情怎样共用一张脸

先检查最终用途。这一课按表情分别制作眉、眼、睫毛和嘴片，适合切换几套有明确剪影的脸。勾线和上色在 01 P36，三视图和换脸出图在 01 P39。若需要连续变形，参照前面的形态键说明。

| 原片入口 | 画面里的变化 | 迁移到新脸上 |
| --- | --- | --- |
| [从脸取面缩裹 P35 00:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=55)、[眉毛独立 P35 03:00](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=180)、[对照额前弧线 P35 11:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=717) | 隐掉帽子和发型，利用脸的曲面取出薄片，再按参考切出外缘。 | 留足要做的最大表情范围。设缩裹时目标指回脸部，检查新片没有把自己当目标。 |
| [睁眼上睫毛 P35 19:17](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=1157)、[隔离看两条弧 P35 21:16](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=1276)、[眼片取面 P35 24:06](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=1446)、[圆眼布线 P35 26:46](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=1606)、[眼片装回 P35 34:09](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2049) | 单独看眼角的几个尖，回脸上决定圆眼的高度，圆片放到睫毛下方。 | 先看上睫毛有没有盖住需要压住的部分。侧面贴得太紧会闪烁，拉得太远会悬浮。 |
| [微笑嘴取面 P35 37:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2232)、[嘴线弧度 P35 40:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2408)、[切笑脸参考 P35 42:44](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2564)、[保留眉毛 P35 43:02](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2582) | 第一套合看完，切换参考。原眉形仍适用，复制后只留下要用的部分。 | 先列出表情间真正变化的对象，未变的眉毛只显示一份。备份组和工作组不能同时渲染。 |
| [笑眼取片 P35 44:34](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=2674)、[沿脸检查贴合 P35 50:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=3010)、[笑眼外尖 P35 56:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=3410)、[笑嘴外形 P35 1:04:38](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=3878)、[整脸切换 P35 1:10:19](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=4219) | 弯月形睫毛和张嘴同时改变。切到贴着额头的角度看薄片是不是跟着脸走。 | 暂时关掉原圆眼和原微笑线。退远时眉、眼、嘴都要读成同一种情绪。 |
| [惊讶眼尾 P35 1:15:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=4537)、[缩小虹膜 P35 1:22:41](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=4961)、[惊讶张嘴 P35 1:27:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=5240) | 眼睛外轮廓放大，里面留的深色小圆相对更小，张嘴也变宽。 | 分开控制眼白范围与虹膜比例。同比缩放整只眼睛很难获得同样的神情。 |
| [生气表情 P35 1:32:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=5557)、[压低眉心侧 P35 1:41:41](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=6101)、[怒嘴轮廓 P35 1:46:13](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=6373)、[符号眼尖角 P35 1:52:02](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=6722) | 两套表情改用大斜边和尖角表达动作，嘴型从大开口换到小嘴。 | 先抓最重要的斜边方向，再做厚度。符号眼要在头部转动时检查侧缘。 |
| [合看全身 P35 2:06:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=7565)、[圆眼展开 P35 2:08:23](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=7703)、[符号眼展开 P35 2:11:44](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=7904)、[表情岛排布 P35 2:21:41](https://www.bilibili.com/video/BV1P3E96gE9A/?p=35&t=8501) | 画面换到 UV 窗口，分别选中各套表情的薄片，再整体移动各组岛。 | 每套状态至少切一次视口和相机，确认新片有 UV。形状相同而颜色不同的片不能直接共用同一块贴图。 |

## 24 P2 小猪妖 · 从方块做出鼻口、口腔和分开的手指

这节可以看没有现成素体时怎样起形。课中做了口腔、眼眶和指缝等结构。若用于动画，仍要单独检查关节布线、权重和表情。下列检查是把课中造型用到其他角色时的建议。

| 原片入口 | 画面中的步骤 | 哪个角度看得清 |
| --- | --- | --- |
| [半边圆头 P2 01:56](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=116)、[轮廓和正稿 P2 05:22](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=322)、[侧看鼻口 P2 09:27](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=567)、[眼区边界 P2 12:46](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=766) | 在半边圆头上拉出鼻口，预留大圆眼区，正面鼻盘的宽度和侧面前伸量分别调整。 | 看俯视图能分清圆头和前突短筒的连接。鼻尖两侧不应把眼窝拉尖。 |
| [鼻侧收边 P2 16:57](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=1017)、[鼻口转角 P2 20:48](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=1248)、[切开嘴线 P2 34:35](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=2075)、[嘴角接下巴 P2 41:14](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=2474)、[检查前突量 P2 45:39](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=2739) | 嘴线变成真的开口，靠嘴角的边逐段接回脸颊。 | 暂时忽略颜色。从下方看两侧嘴角有没有错开，侧面确认上唇、下唇和下巴不会折到一起。 |
| [脸颊边环 P2 50:36](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=3036)、[仰看口腔内侧 P2 54:11](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=3251)、[单独看内壁 P2 57:21](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=3441)、[眉峰转折 P2 1:02:48](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=3768)、[贴脸弯牙 P2 1:13:56](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=4436) | 先处理嘴内厚度，再单做眉和牙。鼻盘的鼻孔颜色留给后面的绘制。 | 会改变侧影、有前后遮挡的部位优先做成立体，浅图案可留贴图。 |
| [耳尖与耳内 P2 1:24:47](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=5087)、[耳根接合 P2 1:31:05](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=5465)、[头顶接点 P2 1:32:49](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=5569)、[耳根收尾 P2 1:37:56](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=5876) | 两边耳朵基部从插入头部的独立形状变成有连续走线的过渡。 | 顶视看耳朵开合方向。斜后方查根部是否夹出暗三角，再看耳内有没有留出画颜色的宽度。 |
| [身体侧影 P2 1:41:18](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=6078)、[躯干下缘 P2 1:52:02](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=6722)、[裤腿开口 P2 1:56:37](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=6997)、[仰看两腿 P2 2:00:57](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=7257)、[脚掌前伸 P2 2:06:48](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=7608)、[鞋底厚度 P2 2:12:34](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=7954)、[鞋口折边 P2 2:18:28](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=8308) | 用整身轮廓延续出裤腿和鞋，单独调整脚尖的长度。 | 正面看两腿间距，底面看开口是否分成两圈。侧面看鞋底是否着地。需要换装时先保留可替换的分件。 |
| [肩侧开口 P2 2:31:50](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=9110)、[前臂比例 P2 2:36:26](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=9386)、[掌根和拇指 P2 2:43:58](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=9838)、[拇指外展 P2 2:52:44](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=10364)、[分指前留面 P2 2:56:42](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=10602) | 肩臂先做成简化柱体，掌部收扁，拇指从侧面独立出去。 | 先看腕部折角，再决定每指需要的边数。拇指与别的指头要有朝向差，手掌保留厚度。 |
| [分开手指 P2 2:58:30](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=10710)、[各自原点收缩 P2 3:01:56](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=10916)、[手背与指根 P2 3:06:40](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=11200)、[整掌大小 P2 3:10:41](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=11441)、[调整手臂角度 P2 3:13:12](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=11592)、[肩部回查 P2 3:17:16](https://www.bilibili.com/video/BV1assr6eEDR/?p=2&t=11836) | 单独控制指尖宽度，回头处理掌背和指根，远看手的夸张比例。 | 各指一缩就挤在一起时，核对选区有没有从掌面连通，枢轴是否该用各自原点。最后正、侧、掌心三面看指缝。 |
