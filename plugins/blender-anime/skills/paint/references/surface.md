# 手绘底色、转折和纹样

## 开画前做一次往返

选定一件物体的 UV，在最终要用的绘制软件上画出一个容易辨认的小记号，保存贴图，在 Blender 重新加载确认位置、方向和颜色，再撤掉记号。用平光、同一视图变换和同一镜头比较前后。确认这次要交付可继续编辑的分层源文件，还是压平的底色、ID、ILM 等运行时贴图。

### BodyPaint 3D 和 Photoshop

1. 用导出的 OBJ 在 BP 中核对比例、材质槽、UV 和面的方向。给绘制副本指定正确的颜色纹理，另存到可写的工作目录，保留分层 PSD。[导入 OBJ P6 01:33](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=93)、[另存 PSD P6 02:30](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=150)
2. 根据 UV 建独立的网格参考层，放在绘制层上面，改成与当前底色反差明显的颜色。关线稿能看到完整作品，线稿绝不烘到底色。没有生成网格的选项时检查当前对象、材质和图层。[建网格层 P6 05:02](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=302)、[白色线框 27:53](https://www.bilibili.com/video/BV1QbeG66Epq/?p=1&t=1673)、[找不到网格层 1:54:55](https://www.bilibili.com/video/BV1QbeG66Epq/?p=1&t=6895)
3. 在三维窗口画跨岛的主明暗、连续花纹。在二维纹理窗口或 PS 用选区补被头发、领口、腰结遮住的底色。要改另一面时先绕过去，别隔着物体涂。[遮挡区补色 P70 21:52](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=1312)、[红色衣片补缝 P70 41:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=2497)
4. 普通 3D 笔刷用于沿曲面走线。投射笔刷适合从主视角组织大色块。固定当前视图，在投射层画、擦、修边，确认投射回纹理后再转模型检查背面和边缘。BP 有些模式在移动视图时提交投射，先在临时层试一笔。[两种笔刷 P7 03:51](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=7&t=231)、[投射一笔 P7 08:29](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=7&t=509)、[局部投射 1:21:09](https://www.bilibili.com/video/BV1QbeG66Epq/?p=1&t=4869)
5. BP 和 PS 轮换时一次只让一个程序写同一文件。改完保存，另一端先确认没有未存修改，再重载。分层源文件继续保留，游戏或 Blender 读取另导出的干净颜色图。防止误把参考网格或测试色导出。

### 只用 Blender 的补充做法

- 材质副本里给 Image Texture 指定新图或已有图的副本，选对活动纹理节点、UV 层和绘制槽。两个窗口分别放三维纹理绘制与图像编辑器。先做上一节的试笔往返。材质颜色正确但画不到时，查绘制槽、面遮罩、法线、可见性、当前笔刷混合模式及图像是否可写。
- 一个基础层先画干净，再用独立图像承载线条、补色、遮罩，每层通过明确的遮罩或 Alpha 混合。项目已有分层源文件时，保留原有管理方式。预览用自发光接最终颜色，光照着色留到分区确认之后。
- 对遮挡复杂处用局部视图、面选择遮罩、限制背面绘制。三维画连续线，二维修 UV 边与留白。逐张保存修改过的图像或打包到副本。另存 .blend 后重新打开，核对外部图片确实有写入。

## 01 P70 火花 · 先在模型上认部位，再到平铺图补满

**从模型交给画布。** 在 Blender 中[导出选中模型 P70 00:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=12)，切到[BodyPaint 看几何和材质 P70 00:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=35)。把参考图、模型与二维纹理放在同一工作区。看[从参考取色 P70 01:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=75)、[在纹理菜单另存 P70 02:48](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=168)，区分模型文件和能继续分层的 PSD。先选对材质对应的颜色纹理，再保存一份。在模型里新增颜色后，检查平铺图上也出现了同样的变化。

| 原片入口 | 画面中发生的事 | 操作时注意 |
| --- | --- | --- |
| [后腰结带标红 P70 28:23](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=1703)、[沿衣片补缝 P70 41:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=2497) | 后腰垂带在三维里先有一块红色，切平面后按网格边界补足。处理衣片时，细长的白缝在平铺图里比在模型上容易看。 | 每个不容易辨认的部件先点一笔。到二维按岛选区填满，给边缘留少量扩色，别越到隔壁岛。 |
| [从参考取裙底浅色 P70 50:46](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3046)、[单独存裙子贴图 P70 51:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3080)、[切回网格 P70 51:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3110)、[定位小礼帽和耳片 P70 52:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3155) | 裙子先有一层浅底色。随后打开网格，布偶、结和垂带的区块才容易分辨。 | 材质或画布切换时看一次左侧平铺图。还显示上一件的颜色时先排查活动纹理。 |
| [对照布偶左右脸 P70 53:26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3206)、[布偶双颊同时出现黑块 P70 53:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3215)、[转去标红带 P70 53:46](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3226) | 参考图上一半深色一半白色。布偶脸上却同时出现两块对称的黑笔迹。UP 说需要给这一处单独处理 UV，然后接着标其他位置。 | 暂停这个局部，保留试笔证据。去[UV 展开](../../uv/SKILL.md)看怎样区分笔刷对称、重叠岛和镜像副本。先验证单侧可以独立着色，再画高光。 |
| [两侧裙面贴饰分色 P70 54:03](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3243)、[仰看花边 P70 54:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3280)、[转到背面 P70 55:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3335)、[另存后转二维 P70 56:03](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3363) | 模型转过正侧和下方，查看多层褶边内外。随后在平铺图上能看到分散的颜色记号。 | 不能从正面确定归属时转到背面和下方。对重叠的部件分别做临时记号，辨清哪一层才落笔。 |
| [红带整片填充 P70 57:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3428)、[补蓝结和灰紫带 P70 58:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3530)、[耳片里外分色 P70 1:00:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3640)、[回看布偶仍需改 UV P70 1:01:36](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3696) | 平铺图上几笔红色扩展成整条色块，接着填结瓣等小件。回到三维时能立刻看到裙面各件的相对位置。 | 大色块补齐后，先从远处看两边色量，再放大检查边缘。三维标记和二维填充可以轮换。 |
| [靴面点色 P70 1:04:02](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3842)、[靴面平铺补深色 P70 1:07:49](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=4069)、[整身回读 P70 1:10:14](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=4214)、[说明留到课后处理 P70 1:10:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=4235) | 脚上的小记号在平面上成了填色依据，切回三维能看到两边靴面变深。末尾明确还有问题留到课后。 | 保存分层图和使用中的网格版本，记录未解决区域。录像里没有演示布偶脸的 UV 修复过程。 |

后续结果在[布偶黑白半脸 P78 00:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=5)。这能确认后来左、右颜色已经分开，无法仅凭成品断定中间究竟移动了哪座岛。

## 先做覆盖，再做表情和面料

**底色**。从大部件向小部件铺。以一种醒目的临时色填背景，围绕头部、皮肤、白发、上衣、裙装、五金、细绳逐组替换。对着参照图取中间色，先保持亮暗可区分。近景检查边缘，缩回整身看配色，最后扩边消除 UV 交界的亮缝。[上衣分色 P20 26:31](https://www.bilibili.com/video/BV1Dkja6SEdK/?p=20&t=1591)、[口鼻侧边 P35 48:40](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=35&t=2920)。

**脸与眼睛**。隐藏挡脸物体或隔离眼片。先比较内外眼角高度、上眼线厚度、瞳孔位置、上下露白量，两眼同时对焦再放大。按以下顺序试画，每一步都能单独关闭。

| 层 | 画什么 | 检查 |
| --- | --- | --- |
| 脸底 | 发际下方、耳内、鼻底和颈侧的浅暖转折，眼下淡淡变色 | 平光看脸干净，眼白没有被肤色覆盖。[腮红区域 P71 08:36](https://www.bilibili.com/video/BV1P3E96gE9A/?p=71&t=516)、[眼下范围 1:00:05](https://www.bilibili.com/video/BV1ov1QzuEQx/?p=1&t=3605) |
| 眉睫与虹膜底 | 外眼角略厚，虹膜上部受睫毛遮挡而更暗，下部再提亮 | 暂时关反光，看瞳孔是否仍对焦。[眼睫渐变 P71 17:47](https://www.bilibili.com/video/BV1P3E96gE9A/?p=71&t=1067)、[下半部先提亮 P71 24:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=71&t=1455) |
| 内圈与反光 | 在独立层内画瞳孔、次级环、下方反射和少量局部色。需要时用蒙版收回 | 保住最深的形状和亮区之间的过渡。[蒙版修边 25:23](https://www.bilibili.com/video/BV1ov1QzuEQx/?p=1&t=1523)、[以柔光提亮 45:07](https://www.bilibili.com/video/BV1ov1QzuEQx/?p=1&t=2707) |
| 主高光 | 依主光方向点出最醒目的反光，缩小检查读形，再决定小高光 | 若材质还有动态高光，分别关闭两层比较，防止重复。[高光落点 P71 37:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=71&t=2260)、[反光补色 1:19:37](https://www.bilibili.com/video/BV1ef1NzTEGY/?p=1&t=4777) |

画嘴先定轮廓与嘴角，按表情分出口腔深色、舌与牙齿。微笑线中段与端点粗细要有变化。交换表情时，把眼与嘴一起验收，防止另一套面片透出。[嘴线收尾 P21 12:15](https://www.bilibili.com/video/BV1Dkja6SEdK/?p=21&t=735)、[张嘴分色 P36 45:32](https://www.bilibili.com/video/BV1P3E96gE9A/?p=36&t=2732)

## 头发的四次检查

1. **只看大明暗**。外层亮、遮住的内层暗。浅发先用带冷暖变化的浅灰紫，深发留出暗线还能读出来的余量。沿刘海下缘、扎发点和分叉根部摆暗形。[白发背面 P73 1:58:27](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=7107)、[帽檐投影 P48 17:11](https://www.bilibili.com/video/BV1P3E96gE9A/?p=48&t=1031)
2. **只看发流**。沿隆起方向走笔，深线放两束接触的一侧。由粗到细，末端擦尖。编发在每次上下交替的凹处收笔。避免把所有纵向网格都描出来。[发尖收线 P23 41:52](https://www.bilibili.com/video/BV1Dkja6SEdK/?p=23&t=2512)、[编发交叉 P86 47:06](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=86&t=2826)
3. **只看大亮带**。正面先画出跨几束的连续高光，再按发束前后切开。需要高光随视角动时把形状单独留给遮罩。[金发亮带 P38 35:22](https://www.bilibili.com/video/BV1P3E96gE9A/?p=38&t=2122)、[白发高光形 P80 29:36](https://www.bilibili.com/video/BV1P3E96gE9A/?p=80&t=1776)
4. **转到侧后**。查根部、内层小尖和红色挑染在跨岛时有没有错位，近看和最终展示距离各看一次。[挑染边界 P74 34:42](https://www.bilibili.com/video/BV1P3E96gE9A/?p=74&t=2082)、[后侧整体 P74 54:30](https://www.bilibili.com/video/BV1P3E96gE9A/?p=74&t=3270)

## 01 P73 火花 · 把白发的暗形和挑染分开

这是白发底色与遮挡的一整节。04 的单独版从帽子跳到了头发勾线，缺的这段可用 01 P73 或 21 P85 对照。下一节 01 P74 才集中勾线，最后还会回到 01 P80 做高光图。

| 原片入口 | 画面里发生了什么 | 换到自己的贴图 |
| --- | --- | --- |
| [比对原图 P73 00:16](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=16)、[内层平铺底色 P73 02:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=160)、[帽檐下开网格 P73 08:17](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=497) | 先在二维图辨认长条和尖梢的内外层，再回头顶看帽子挡住的位置。 | 先藏帽子，弄清哪些面平常朝里。只让真正被遮住的一面吃到整块底暗。 |
| [正面看刘海灰度 P73 15:36](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=936)、[鬓发的内侧窄影 P73 24:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=1465)、[短尖收笔 P73 36:34](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=2194)、[缩远看发量 P73 41:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=2485) | 白色占大面，灰紫色主要落在交叠的一侧。笔触随尖端收细，镜头经常退远看脸。 | 白发画脏了，先关内部勾线，把暗面和纯白底分别看一次。若远看每股都像黑边，先收窄暗形并降低对比。 |
| [眼尾与侧发 P73 1:00:23](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=3623)、[短辫下的阴影 P73 1:08:59](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=4139)、[仰看后发内层 P73 1:21:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=4910)、[马尾转折 P73 1:39:43](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=5983) | 脸旁、细辫压住的地方和后颈的明度层次不同。发束转弯时，不断开关网格认朝向。 | 一笔画过交界后转到背面查。内层整体受遮挡，外层只沿交界落小片影子。 |
| [分缝两侧 P73 1:53:33](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=6813)、[后颈错开的尖 P73 2:04:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=7495)、[耳后的层次 P73 2:16:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=8180)、[转看颈侧 P73 2:33:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=9192) | 后脑大束顺发流分层，下缘渐暗，耳朵附近留了短而明确的尖角。 | 先确认后脑向哪边汇聚。把接缝看成两束谁压住谁，避开平均铺满整圈的硬阴影。 |
| [沿辫节挨个修 P73 2:41:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=9680)、[回到整头 P73 2:51:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=10275)、[看交叠线位置 P73 3:06:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=11172)、[关网格看交界 P73 3:12:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=11577) | 长辫放大到看见单个辫节，交叠线在两排网格之间。缩远后仍是一根连续的辫子。 | 每一节只在压住下一节的地方提示走向。若缩小后像串珠，减弱每节闭合的外轮廓，留出连续亮面。 |
| [红线定边 P73 3:18:03](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=11883)、[红白交替 P73 3:20:00](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=12000)、[沿弧收尖 P73 3:22:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=12157)、[从侧面核对挑染 P73 3:25:52](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=12352)、[补尖角 P73 3:28:16](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=12496) | 红色最后加在额侧小辫上。先看弧形边界，再填出红白相间的片，退出近景看比例。 | 挑染画到另一边时，在空白层点一笔并旋转模型。两边同步先查共享 UV 和对称画笔，背后多一笔查投射范围。核清后撤销标记再画。 |

## 面料、装饰和数据图

先画稳定的遮挡，再画接缝和滚边，最后补图案与小高光。白裙褶影先沿折叠根部定方向，再往下收细，间隔有变化。大面积对称纹在正面或平铺图处理，绕一圈的镶边要在背后核对接头。金扣可按小平面分两三档，不要用同一条亮线围满整圈。[裙褶平铺图 P77 25:01](https://www.bilibili.com/video/BV1P3E96gE9A/?p=77&t=1501)、[领边花纹 P76 57:51](https://www.bilibili.com/video/BV1P3E96gE9A/?p=76&t=3471)、[金星折面 P52 1:07:11](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=52&t=4031)、[腿带扣 P79 15:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=79&t=905)

复用已有选区输出两类数据图时先写一张对应表。灰度 ID 表达互斥区域，每个区域只占一个值。ILM 把互相独立的遮罩放进不同颜色通道。分通道预览一处该亮、一处该暗的像素，检查是否有色彩变换或压缩改值。在 Blender 用 Non-Color 读取数值图，普通颜色纹理按源编码读取。[灰度 ID P11 04:57](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=11&t=297)、[ILM 分通道 P5 02:02](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=5&t=122)

交付前关 UV 网格、隐藏测试层、检查有无漏涂或溢色，并在目标视距和缩小一级的分辨率看一次。把“平光正确、带材质出错”的问题交给着色阶段。

想细看每次怎么从平面改回三维，可打开[爻光衣饰、鲸鱼娘蓝眼与林珑绿眼的操作表](painting-cases.md)。

## 01 P78 火花 · 近看画细节，远看配饰能不能读清

1. **先看整体，再隔离一组。** [布偶和宽带的叠放 P78 08:00](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=480)能看到小蓝结被浅色大瓣压住的程度。跳到[从结心画出折痕 P78 11:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=715)，孤立小结，暗部从结心向外展开。看[结心窄亮面 P78 16:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=991)和[回到角色上 P78 16:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=1010)前后的区别。大瓣先留整块明暗，最深的折痕聚在被收紧的一端。
2. **分出一深一浅的半脸。** [帽檐下的黑白分界 P78 27:51](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=1671)、[深色面上留白 P78 28:34](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=1714)、[小红鼻 P78 29:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=1771)、[口鼻下方浅紫影 P78 31:53](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=1913)。红鼻靠近两色交界，用网格确定中心。下方用偏冷的浅色把两瓣白色口鼻分开。退远看时，鼻头、口部和铃铛应当仍能分开。
3. **两只眼分别处理。** [浅色面落蓝眼 P78 37:49](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2269)、[深色面画红眼 P78 39:18](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2358)、[把两眼放在一起看 P78 40:42](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2442)。两边形状、亮度和装饰都不同。先在三维视图定位，转到平铺图看[红眼对应的岛 P78 41:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2500)和[金色眼圈 P78 42:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2540)。看[金圈内外的明暗 P78 43:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2590)，再跟着[从整身回到裙前 P78 43:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=78&t=2630)。红眼、金圈、蓝眼即使缩小也能各自辨认。

## 24 P4 小猪妖 · 展开、平涂、内线和接缝

1. **安排切口。** [从头部开始 P4 00:52](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=52)，[锐边转缝后复查 P4 01:28](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=88)，[检查耳后切口 P4 03:05](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=185)，[手臂切缝 P4 04:25](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=265)，[指间与腋下 P4 06:07](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=367)。课中用扩展批量取一批边，再手补。没有同样的扩展时，借用锐边选区，按展开需要增减，再执行“标记缝合边”。锐边控制着色，缝合边控制展开。
2. **看整张图。** [围巾开侧缝 P4 08:47](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=527)、[附属件展开 P4 10:34](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=634)、[局部岛对照 P4 16:53](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1013)、[小岛回填 P4 18:12](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1092)、[全身排布 P4 21:11](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1271)、[回到完整模型 P4 23:53](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1433)。对称面只画一边能省空间。若两面受光要分别画，先拆开共用区。
3. **先铺底。** [三维和平铺画布 P4 26:42](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1602)、[铺身体色 P4 28:34](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1714)、[眼和牙分色 P4 31:26](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=1886)、[衣裤分区 P4 36:05](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=2165)。在平光下先看所有颜色边界，别急着画高光。
4. **鼻孔和嘴要分工。** [检查鼻侧面 P4 44:56](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=2696)、[由正面转侧面 P4 48:19](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=2899)、[画鼻孔 P4 52:21](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=3141)、[嘴边内线 P4 54:58](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=3298)、[眼眶描线 P4 58:24](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=3504)、[耳内着色 P4 1:04:17](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=3857)、[尖牙根部 P4 1:07:27](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=4047)。鼻口有真实体积，鼻孔是颜色形状。嘴已有几何开口，画内线只需提示局部转折。先关网格看一次笔触，再靠近看牙根和眼角的接触色。
5. **软硬边分开。** [颈下投影 P4 1:15:07](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=4507)、[手臂背光 P4 1:21:12](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=4872)、[围巾下缘 P4 1:34:23](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=5663)、[看结片走线 P4 1:39:07](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=5947)、[围巾结转折 P4 1:43:28](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=6208)。手臂用大块转面，围巾交叠处边缘清楚。留心后续材质描边本来就能画出的外轮廓，优先补内部遮挡。
6. **回查岛边。** [裤脚越过岛边补色 P4 1:54:18](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=6858)、[从下方查漏 P4 1:58:27](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=7107)、[鞋口暗线 P4 2:02:57](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=7377)、[腰带边界 P4 2:17:55](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=8275)、[复用件明暗 P4 2:22:06](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=8526)、[裤脚堆褶 P4 2:27:07](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=8827)、[切回平铺图 P4 2:31:53](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=9113)、[窄边补色 P4 2:33:42](https://www.bilibili.com/video/BV1assr6eEDR/?p=4&t=9222)。色块在缝外留余量，先看相邻岛间距。两边一改就同变时，先确认是不是共用同一块 UV，再决定是否重排。
