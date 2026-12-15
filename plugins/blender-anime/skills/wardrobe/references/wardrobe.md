# 服装、裙褶和小配件

## 第一件事是判断衣料在哪里离开身体

把正侧参考叠着看。在肩、胸廓、腰、髋、袖口和下摆标出支撑处、悬空处和收紧处。把它们连成衣服的外包络。衣料会跨过凹处，紧身、宽松和厚外套需要不同余量。先定层次，再画结构线。[立绘和三视图 01:00](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=60)、[服饰拆件 02:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=130)、[按腰部分段 13:36](https://www.bilibili.com/video/BV13bWA6WEVk/?p=1&t=816)

| 起点 | 操作 | 立即检查 |
| --- | --- | --- |
| 已有拓扑可用的素体，肩袖较贴合 | 只取适合的肩、臂或腰部面作种子 | 原件完整，衣领与腋下留足布线空间 |
| 原网格过密或走线方向与衣料完全不同 | 沿领口或腰围搭低段环，向下分段挤出，也可从少量面片搭建 | 前后片在侧缝能接上，衣服跨过体表凹陷 |
| 宽外套、多层裙、悬挂飘带 | 由内向外定每一层的边界，版片分件，暂留可改的单层面 | 转到背面、低角度看有没有粘连、穿模或空洞 |
| 重复排扣、包边带、细绳 | 先做一个局部样件，试贴合后再复制、沿边或曲线排布 | 先检验转弯处和末端，再增加数量 |

## 贴身上衣的可复现步骤

1. **取面**。在素体编辑模式选半边合适区域，`Shift+D` 复制，右键取消位移使新面留在原位，`P → 选中项` 分离。回物体模式只选衣片。检查从素体继承的修改器、顶点组、形态键和材质是否符合预期。衣片要单改材质时先分出独立材质。[给圆领留量 07:37](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=457)、[复制分离 08:41](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=521)
2. **对称并留量**。确认镜像平面、轴向和原点。必要时用对齐的空物体做镜像基准。中心顶点移到真正的对称面，开启合并与限位，给非中心区域适当法向偏移或衰减编辑。`S X 0` 只会沿当前基准压平到枢轴，需复核实际坐标。[镜像半身 09:11](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=551)、[镜像限位 P13 04:16](https://www.bilibili.com/video/BV1P3E96gE9A/?p=13&t=256)
3. **重新组织躯干**。保留肩袖的走线，按衣料需要重建胸腹的连续面。从已有边沿 `E` 挤到下一道高度，沿合适轴压平候选边，再从侧面推成弧线。先对齐前、侧、背的关键圈，接合前核对点数。衣料在胸下、腋下和腰部留出可读间隙。[体表与衣料差异 13:26](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=806)、[对齐后再接片 16:15](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=975)、[肩臂余量 35:48](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2148)
4. **收口形成堆积**。下摆用少数环控制向内折返。袖口先加一圈收紧，紧邻的上方再加一圈放宽，调出布量堆积，让弯折位置有主次。预览平滑和细分，只有轮廓不够或需要控制转折时才增线。课里的“流连接”依赖扩展。原生可用环切、边滑移和逐段调整，开口附近手动补面。[扩展的用途 40:07](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2407)、[袖口两圈 43:03](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2583)、[布料堆积 44:11](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2651)
5. **领口和厚度最后定**。沿开口做窄翻边，按需要回折，或保留实体化修改器。校验法线、非均匀缩放、厚度方向和背面交叉。标锐边控制着色，支撑线和折痕控制细分轮廓，两者独立。[从造型转入细节 47:48](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2868)、[领口回折 1:49:39](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=6579)

## 火花直播里的短百褶裙

- 从腰口建立稀疏裙壳，先定腰头、髋部余量、外扩量和裙摆的前后高低。顶视图查截面，侧视图查是否卡臀。跨过中心的连续褶或明显不对称出现前才考虑在副本上应用镜像。中心线只选需要缝合的点，使用局部小阈值合并。[腰围起形 51:45](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3105)、[检查弧度 1:02:44](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3764)、[接中缝 1:04:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3850)
- 先看转折从多高开始。此例腰下相对平整，褶从下半段展开。沿下摆分配节奏，切出上收下宽的窄条，条与条之间留外侧宽面。先试相邻两褶，确认间距、深度与方向，再绕一圈。通长褶、箱褶、放射褶要按参考另排。[决定褶的高度 1:11:53](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4313)、[分配间距 1:12:46](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4366)
- 面选择窄条，`Alt+E → 沿法向挤出` 向内压出谷底。从下方检查并清理封住下摆的多余小面。按相同的环绕方向处理每褶同一侧边，把谷口压成有倾向的叠层，向上逐渐消失。检查内侧与腿部、相邻折面有没有相交。[裙褶选窄条 1:15:43](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4543)、[裙褶谷底内压 1:16:09](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4569)、[裙褶统一倒向 1:17:43](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4663)
- 裙摆如果变成齿轮状，先降低谷深、放宽外面、减少上部折线。仅剩颜色明暗的细纹放进贴图。在主相机距离判断是否还需要补几何。

## 腰带、蝴蝶结和花纹

**腰带**沿裙壳已有弧线取带面，检查贴身距离和上衣压住腰带的关系。**蝴蝶结**先定结心、左右主瓣、下垂带三层。主瓣可从一侧做镜像，校正镜像基准后再拆开调整高低、倾角和厚度。带尾先做单面弧度，再补厚度。[腰带走向 1:24:23](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5063)、[镜像基准 1:35:07](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5707)、[拆开打破对称 1:38:25](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5905)、[带尾厚度 1:46:32](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=6392)

**图案**优先判断用途。

- 已有正式 UV，图案随布变形时，画入底色或材质遮罩。沿裙摆一圈的饰条按实际面流做带状 UV，先核首尾接缝。
- 临时展示局部印花、主衣还没展 UV 时，可在副本上取局部衣面，沿法向微移、单独展开，接透明图案并用 UV 调位置与拉伸。虽然主衣尚无 UV，贴花层仍需要纹理坐标。转到斜视和远景看深度闪烁、透明排序、阴影与描边。需要动画时验证贴花跟随，必要时并回正式贴图。[贴花层 1:59:43](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7183)、[透明与位置 2:01:02](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7262)、[正式 UV 和临时贴法 2:01:42](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7302)

## 01 P63 火花 · 从参考图找到袖口蝴蝶结的位置

01 P63 是系统课，和直播的腰结分开看。开头 UP 旋转已合好的上衣和身体，[说明这段没录 P63 00:03](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=3)，[讲解删去遮挡面 P63 00:29](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=29)。这里能看到的是接好的结果和口述。要换装就保留独立身体和衣服，先确认使用目标再决定是否删内面。

- **先看裙壳**。[隔离下裙 P63 02:28](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=148)，[后高前低 P63 03:04](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=184)，[侧稿关联副本 P63 03:48](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=228)。编辑共享网格时两边都变。物体模式移动参照副本可以单独对齐另一视图。前后落差根据臀部和裙摆剪影决定。
- **切换到袖口**。[回到手腕参考 P63 11:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=717)后，压扁方块做一瓣。[控制折翼边缘 P63 14:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=845)时对要保形的边调折痕，细分预览下看边缘是否收住。折痕 `Shift+E` 和标记锐边用途不同，前者影响细分形状。
- **先调翼片，再做结心**。[晶格包住翼片 P63 16:32](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=992)，将未变形的晶格对齐模型后指定给翼片的晶格修改器。进晶格编辑模式，缩小靠结心的一排，外端略宽。[整体收口 P63 17:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=1075)后再修网格，[结心倒角 P63 21:33](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=1293)，从侧面检查两者有没有接触。
- **用另一个视角认位置**。[校对翼片侧影 P63 23:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=1437)时画面正好压在裙子菱纹上。[复查背面漏选 P63 25:43](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=1543)，调弯、压薄。[按结心镜像 P63 29:11](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=1751)后，顶视对手掌，[移到袖口 P63 29:51](https://www.bilibili.com/video/BV1P3E96gE9A/?p=63&t=1791)。最后检查它是否会跟着手臂动。重收录见[手腕处近看 P75 29:49](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=75&t=1789)和[正侧关系 P75 30:12](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=75&t=1812)。

## 交付前看四处

肩腋有无夹肉和空洞，袖口有没有硬塑料般等粗的圈，腰口在前后侧有无色块断穿，薄片在相机下有无双线。可动资产另测抬臂、坐姿和迈步。整套的线密度随轮廓与弯折需要变化，比例相近的区域保持一致精度。[多看侧面 1:10:35](https://www.bilibili.com/video/BV13bWA6WEVk/?p=1&t=4235)、[衣裙密度对比 1:57:02](https://www.bilibili.com/video/BV13bWA6WEVk/?p=1&t=7022)

镜像行为见 [Blender 镜像](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/mirror.html)，厚薄不均时看[实体化与物体缩放](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html)。

## 同样的衣服难点，换一个案例怎么做

若需逐步对照选区、衣壳和视角，直接看[九堂服装直播](tailoring.md)。

**原网格不合适**。从低段柱体起衣壳，去掉无用封盖，沿胸、腰、髋和下摆设置必要环线。先把衣壳做成立得住的体积，再按原画切开口和分前后片。肩胯已经有合适走线就只保留有用的部分。紧身处靠近支撑点，宽松处跨过洼陷。[旗袍从柱体起形 10:35](https://www.bilibili.com/video/BV1wChG6nEat/?p=1&t=635)、[松量对比 44:21](https://www.bilibili.com/video/BV1qZtE6WEQ4/?p=1&t=2661)、[并排检查面流 1:19:57](https://www.bilibili.com/video/BV1GXYX6WEy7/?p=1&t=4797)

**斜襟和露肩**。保留对称的基础衣壳。把跨中线、单侧开口放到副本上做，先沿原画标两个端点和一处转折，再顺当前面流切出边界。肩带与孔边先调成连续曲面，预留接缝。确认需要左右独立绘制的部位已经分开 UV。宽袖从臂根往袖缘扩，抬视角检查袖里，切回正面查看衣领是否遮住开口。[肩带边补点 49:10](https://www.bilibili.com/video/BV1o3tq6qExj/?p=1&t=2950)、[斜纹的分叉 1:18:27](https://www.bilibili.com/video/BV1o3tq6qExj/?p=1&t=4707)、[袖内侧 48:25](https://www.bilibili.com/video/BV1yrxi63EcD/?p=1&t=2905)、[波浪花边 P12 34:57](https://www.bilibili.com/video/BV1Dkja6SEdK/?p=12&t=2097)

**裙褶不规则或叠层**。安魂曲课例在遮住的区域弱化褶量，让褶在不同高度停下。先从底面确认褶的节奏，边调边从侧面看纵向鼓起。要加密就局部细分，应用前确认相邻折层有间隙。内层另作，底边错开，目标是侧面可读且走动时不露洞。[为挂件让位 P87 06:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=87&t=385)、[移动褶的终点 P87 33:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=87&t=1988)、[加密前查相交 P87 43:07](https://www.bilibili.com/video/BV1P3E96gE9A/?p=87&t=2587)、[内层露白 P100 04:45](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=100&t=285)

**鞋靴与绳结**。先画鞋底在顶视与侧视的外轮廓，把鞋面包到脚背，留出靴口、后跟、鞋舌。鞋带选一段最贴鞋面的位置做曲线路径。先试一排交叉，再复制到下一排，弯折处错开上下两条的深度，最后单独做结。绳带从侧面不能漂在空中，脚背活动时也要测。[鞋头 P91 39:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=91&t=2395)、[先贴合鞋面 P92 04:49](https://www.bilibili.com/video/BV1P3E96gE9A/?p=92&t=289)、[交叉层次 P104 10:05](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=104&t=605)、[结心与上一段 P92 16:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=92&t=1000)

**抽绳与圆结**。把短裤裤口、腰口、穿绳口分别从不同方向看清，再决定绳子应该从哪里穿出。曲线半径在结心附近允许略微收窄，揣摩重力弧度后才加小端帽。[裤口 1:54:21](https://www.bilibili.com/video/BV169ht6ZEs8/?p=1&t=6861)、[抽绳 2:10:30](https://www.bilibili.com/video/BV169ht6ZEs8/?p=1&t=7830)、[腰间环结 P66 45:45](https://www.bilibili.com/video/BV1P3E96gE9A/?p=66&t=2745)

## 01 P93 安魂曲 · 不从身体取面时怎么接宽袖

这一节可以从[开始建衣身 P93 18:26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=1106)进入。中途有课程介绍，连续的后段建模可从[回到腋下 P93 2:04:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=7475)接着看。借这件外套看怎样让稀疏的体块长成有转折的宽袖。

| 原片入口 | 画面里的做法 | 判断位置 |
| --- | --- | --- |
| [留半张平面 P93 19:28](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=1168)、[从侧面定厚度 P93 21:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=1300)、[对内侧衣缘 P93 25:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=1525)、[绕到后背 P93 29:52](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=1792) | 用正对立绘的面片搭衣身。透视叠稿时只处理真正属于这件外套的边界，转侧后围起躯干。 | 若内衬露出的宽度不对，先校正外套内缘。正面两条线够用时，先从侧面围出厚度。 |
| [肩下的空隙 P93 33:16](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=1996)、[图示截面 P93 37:49](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=2269)、[领肩续面 P93 42:28](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=2548)、[袖筒接到上身 P93 46:21](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=2781) | 先用宽面定方向，袖筒保留比较方的截面。身体、衣身和袖子在同一视图里反复开关。 | 先让上臂通过，再做腋窝。肩上缘和下缘分别决定倾斜和活动余量。 |
| [看袖口截面 P93 49:22](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=2962)、[仰查接缝 P93 53:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=3211)、[肩袖补线 P93 55:17](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=3317) | 沿着上臂看进去，开口是有前后深度的多边形。肩下用局部面把差额接平。 | 在低密度状态下数边。多余线尽量在平坦处结束，别把密集顶点挤到腋窝同一点。 |
| [袖端补环 P93 59:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=3565)、[前后轮廓 P93 1:02:27](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=3747)、[袖端放量 P93 1:05:09](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=3909)、[肩部折面 P93 1:11:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=4285) | 袖口先窄后鼓，手所在的出口仍然看得见。上臂到袖口的棱面逐段变圆。 | 从袖端看掌根是否被夹住，再从侧面看堆量。两处都对才加密。 |
| [腋下折线 P93 1:16:46](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=4606)、[反看袖底 P93 1:20:45](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=4845)、[整理线距 P93 1:23:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=4995)、[肩上宽带 P93 1:26:51](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=5211) | 转到底面修穿插，回正视调整外侧带宽。 | 已有轮廓只需整理布线时，用沿边滑移减少表面漂移。移动后复查相邻面宽。 |
| [正中领口 P93 2:10:42](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=7842)、[肩领交界 P93 2:14:48](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=8088)、[顺线滑点 P93 2:17:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=8228)、[穿回角色 P93 2:20:41](https://www.bilibili.com/video/BV1P3E96gE9A/?p=93&t=8441) | 单看外套，从中央翻领检查到两侧袖子，最后恢复角色。 | 外套单独看对称且干净，还要和内衬、领带、肩带一起回到相机看。细小绑带和收口续看 01 P94。 |
