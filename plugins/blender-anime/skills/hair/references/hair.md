# 发型从分组到一体化

已有发型出现塑料感、发束成块、后发悬空或减面折角时，先读[二次元游戏头发的分层、发流和受光](fine-hair.md)。下文按起形工具与课例展开。

## 先画遮挡关系

从目标镜头把头发看成几个相互遮挡的体积。标发旋、发际线、耳前和耳后、后脑最高点、扎发点与每组末端。沿发根 → 隆起 → 转折 → 发尖画主线，记下哪一组压住另一组。先用正面黑剪影看缺口，再用侧面和顶面检查离头皮的距离。参考若有矛盾，保住目标镜头的识别特征，记录侧后的推断。

先摆占面积最大的发束。关掉纹理后改变轮廓、露出皮肤或投下稳定遮挡的部分值得建模。只在一束内部改变颜色的分叉可交给贴图。Q 版往往靠少数宽块与负形识别脸，精细比例则可增加层次。不要按每根笔触挤一根管。参见 [发束分组 00:50](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=50)、[剪影与画线的取舍 06:50](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=410)、[Q 版轮廓 P1 01:51](https://www.bilibili.com/video/BV1qv16z6ExL/?p=1&t=111)。

## 选一种起形方式

| 参考里的结构 | 先做什么 | 何时换方法 |
| --- | --- | --- |
| 一整片弧面，边缘有几个缺口 | 用稀疏网格做弧面和中脊，再切负形 | 两支在侧面相距很远时，拆为两束 |
| 宽窄和朝向沿长度变化 | 用路径控制走向，另用压扁的闭合曲线控制截面 | 需要共享发根、精修切口或连续 UV 时再转网格 |
| 飞丝、呆毛或细飘带 | 少量控制点加圆形或扁形倒角，局部收尖 | 轮廓有多处分叉时回到主束处理 |
| 扎发、长辫或后脑 | 先定发量、重力弧线和汇聚点，再包次级发束 | 需要单独摆动的组保留独立根部与变形空间 |

### 宽发片

从面片沿弧线延伸，中央加脊并略向外鼓。先从正侧两面检查弧度。再用切刀围出 V 形缺口，删掉被圈的面，清掉悬边，把分叉的根部接回主面流。用实体化预览侧厚度，检查尖角内壁是否交叉。视角能看到背面时补好背形。可借同一办法做有折线的耳饰或飘带。参见 [塔菲刘海切口 02:41](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=161)、[发片厚度 04:26](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=266)、[后脑长片起脊 07:35](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=455)。

### 路径与截面

1. 在物体模式创建一条路径及一个贝塞尔圆。选路径，在曲线数据的几何数据 → 倒角 → 物体里指定圆。编辑截面，使面向观众一侧饱满，背面收平。顶视图检查鼓面朝向。先用低分辨率观察线框，分别控制横截面与纵向采样。首根顺滑后保留路径和截面副本。[自定义截面 02:25](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=145)、[分辨率与备份 03:22](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=202)
2. 路径编辑模式用少量控制点确定根、弯、尖。根埋入发量之内，再向外鼓再落下。按正视图确定左右位置，侧视图调前后，返回正面时约束到需要改的轴。只在弯度无法表达处细分。[发根方向 08:06](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=486)、[正侧面互校 15:00](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=900)
3. 用 `Alt+S` 调半径，`Ctrl+T` 调倾斜。窄面突然翻到正面，先检查路径方向、倾斜渐变及截面的朝向。整体胖瘦改截面，局部胖瘦改半径。共享同一个截面的路径会一起改变，需要独立轮廓时复制截面并重新指定。[截面扭转 11:49](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=709)、[细发收尖 13:18](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=798)
4. 同组复制后改变长短、起伏和叠压，避免间隔一样的平行管。长发先放主束，再围绕主束排细束，顶视图检查和肩、领、背的关系。[长束主线 P59 00:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=59&t=25)、[顶视图定位 P59 04:29](https://www.bilibili.com/video/BV1P3E96gE9A/?p=59&t=269)

## 01 P59–60 火花 · 马尾、长辫和额侧短辫

**先看素材起点。** 01 P59 的重点是马尾。[主束顶视定位 P59 05:00](https://www.bilibili.com/video/BV1P3E96gE9A/?p=59&t=300)，[附束改扁截面 P59 12:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=59&t=757)，[发尖与手对照 P59 27:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=59&t=1625)。正面亮面太窄、侧面太宽，先看截面和朝向。只有某一处轮廓不够，再增大那一段的控制点半径。

01 P60 开头还在接发束。到[取用现成辫子 P60 26:37](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=1597)，画面换成一条已有编织结构的直辫。这里演示的是让它绕头和改变走向。要复用这段做法，准备一条有使用权的直辫网格，或用自己做的重复编织段。

1. **单独放一根中轴。** [新建路径 P60 27:13](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=1633)后从扎点绕到马尾后侧。用[检查耳后间隙 P60 30:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=1812)和[侧看弧线 P60 35:01](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2101)确定它从哪边绕出来。先看主束、手臂和辫子三者的前后顺序。给直辫的厚度留空隙。
2. **把直辫交给路径。** 选直辫，加“曲线”修改器，目标设为刚才的路径。[选择路径目标 P60 38:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2290)后对照[辫子移到曲线 P60 39:43](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2383)和[曲线变形轴 P60 40:38](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2438)。课中用沿 Z 轴摆放的直条，在自己的文件里取直条的局部长轴。沿这根轴小幅移动，看辫子是否沿路径前进，再校准起点和长度。若甩到远处，先检查两对象的原点、轴向和相对位置。
3. **分开修朝向和厚度。** [关变形试旋转 P60 41:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2500)时，直辫恢复到便于调整的姿态。[开回修改器 P60 42:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2535)后侧看绕行。[侧看过扁 P60 44:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2697)时，UP 再关视口变形，调直条的横向尺寸，再[看加宽结果 P60 45:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2710)。路线对、厚度错时改源网格。只有局部翻面时查路径倾斜和拐点。
4. **辫尾和短辫分开控制。** [固定长辫 P60 46:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2780)后[沿用下段路径 P60 46:41](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=2801)，可以接出发尾。要保留长辫可改，先复制路径并让副本独立，再剪去副本上方的点。[额侧短辫路径 P60 1:01:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=3670)和[贴额看轮廓 P60 1:13:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=60&t=4395)展示了更短的弧线。缩到脸部构图，检查花纹的方向和短辫两端有没有浮起。

## 哪些地方要接成一片

先判断是否需要连续表面。发片有意分层、需要摆动、造型还要频繁修改时，保留分件。发根应该连续、互插产生黑缝、描边乱入或要跨束画一条连续高光时，处理交界。把对象合并为一个对象只改变组织方式。

1. 留下可编辑原件。在副本上把路径转网格，隔离相邻两束。沿视线确认外层、内层和分叉终点。**半径缩小到几乎为零仍可能是一圈点**。打开线框、透视选择检查末端，只有设计为单尖的末圈才局部合并。[尖端重合点 06:00](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=360)
2. 让要接的两片有少许重叠余量。沿交界在前后两侧分别切出边界，先隐藏拟删的内面，退出局部视图检查是否会漏光。确认后只删夹在内部的面。[刘海交界 P44 04:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=44&t=260)、[检查内部重叠 09:59](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=599)
3. 边界点数不合时，在低曲率区溶并多余点，或在缺少转折的一侧补一段。沿脊线对应，逐对合并、补面或桥接。保留尖端之间的负形。切勿对邻近的整头发大范围按距离焊接。[对点与溶并 P44 09:44](https://www.bilibili.com/video/BV1P3E96gE9A/?p=44&t=584)、[侧发查漏 P45 09:07](https://www.bilibili.com/video/BV1P3E96gE9A/?p=45&t=547)
4. 转到背面与仰角查破洞，打开面朝向查反面，再回到带描边的目标镜头。看断线是几何、法线、材质还是描边壳造成。若只是独立发尖上的黑线，先调描边权重。发量变薄或剪影塌陷时退回到接缝前，恢复主脊和分叉底部。

## 快速诊断

| 现象 | 最小验证 | 调整 |
| --- | --- | --- |
| 戴头盔感 | 暂停碎发，比较发际线、后脑外扩、耳侧缺口 | 先错开大束及负形，再还原少量短束 |
| 正面准、斜视穿脸 | 看侧面根部和中段有没有贴成直板 | 保住正面 X/Z，改深度与扭转，复查转头 |
| 发片像面条 | 看截面和投影宽度是否全程相同 | 改成扁截面，控制肩部宽、尖端窄。减少平行等宽束 |
| 接缝暗线 | 暂停描边，检查内面和法线，再看贴图 | 按原因局部修复，避免把所有独立层焊在一起 |
| 发光带碎成小点 | 单独显示高光遮罩，看 UV 和分区 | 在一组大束上定连续光带，按遮挡断开，详见[手绘贴图](../../paint/SKILL.md)与[卡通着色](../../shading/SKILL.md) |

操作细节可查 [Blender 曲线几何](https://docs.blender.org/manual/en/latest/modeling/curves/properties/geometry.html) 和 [实体化](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html)。

## 26 曲线发束 · 从一根路径到两条尖

本课前段可以练曲线，中段可以练两束接合。把两次练习分开存，便于定位面条感或接缝问题第一次出现在哪一步。

| 原片入口 | 画面变化 | 跟练要点 |
| --- | --- | --- |
| [原画上标组 01:20](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=80)、[截面控制点 02:40](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=160)、[收平截面 03:05](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=185)、[复制母束 04:00](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=240) | 在参考上用多条弧线划分大束。顶视处理小截面，旁边的长体跟着改变，随后出现并排副本。 | 先用直线试截面。把一面压浅，另一面留弧，给路径和截面分别命名。要彻底保留第一版，副本也要引用独立截面。 |
| [首束贴图形 05:50](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=350)、[放大发梢 06:15](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=375)、[根部与隆起 07:35](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=455)、[看尖端叠压 09:00](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=540) | 一束发根靠近分缝，弧线先抬高再落下。尖端放大到能看清轮廓，回正面比较两根的错位。 | 用少量控制点先放根、峰、尾，改变局部半径。临时隐藏邻束，核对单束的连续性后再合看。 |
| [侧看发束倾角 11:40](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=700)、[贴合侧面 14:20](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=860)、[回正面看宽度 16:36](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=996)、[侧面确认鬓发 20:41](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1241) | 转离正面后，扁截面的朝向会显出来。切回正面调整宽度，再回去看尖端在耳部前后的位置。 | 正面太细而侧面过宽，优先用倾斜把宽面转回来。两个角度都细才增加半径。只改中点扭转会使两端过渡很急，必要时让邻点一起过渡。 |
| [取出相邻束 22:01](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1321)、[沿交界选面 23:21](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1401)、[删内部小面 24:16](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1456)、[成对接点 25:11](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1511) | 出现可以单独选择的面。隐藏或显示相邻部分，交界处留一条窄缺口，再逐段合点。 | 转网格后先做最靠近发根的几对。每接一小段就转背面，检查相邻两排的里外关系和边数。 |
| [根部转面 26:06](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1566)、[看背面开口 26:56](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1616)、[回头部检查 28:46](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1726)、[决定分叉起点 29:11](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1751) | 上段连成同一块，下面仍有长短两尖。回到头部检查一次后又隔离，补另一处分叉。 | 若尖端间的负形从目标视角看不到，先移动两尖的弯折点。接线止于应该共用的高度。 |
| [切去重合狭面 29:41](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1781)、[单看细束 31:01](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1861)、[对齐纵线 32:21](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=1941)、[分叉底部 34:12](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2052)、[微调发尖 35:57](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2157) | 先隔离一小束，清理后接回主束。切换前后看分叉处，长向边保留连续弧度。 | 用面朝向和透视复查。发现细窄暗三角时先查有没有两层共面，再查分叉附近的法线和点位。 |

同一节后段还示范了装饰件。[从耳形取一条窄面 37:17](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2237)、[弧线与耳片 39:32](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2372)、[枝条末端 42:42](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2562)、[叶片起棱 44:02](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2642)可用来练细线转成有宽度的分支。[额饰中轴 46:17](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2777)和[侧看宝石厚度 49:02](https://www.bilibili.com/video/BV1TbxF6yE4S/?p=1&t=2942)适合检查饰件有没有贴住发束。

## 27 塔菲 · 看成品拆法，再跟着做简模

- **在成品上看走线**。[标出宽发片 02:40](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=160)、[缺口选边 02:55](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=175)、[开口里的面 03:25](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=205)、[清理缺口 03:40](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=220)、[切回实色 04:15](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=255)。对照切口前后的边界。用自己的方片试一次，末端切成 V 口时，让两侧的收束线能延伸到上方。
- **厚度和分块**。[平面演示实体化 04:30](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=270)换到单独的面片，[侧发分叉标线 05:20](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=320)、[选关联看独立束 07:10](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=430)、[长发脊线示意 07:40](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=460)回到成品。独立头发的前后层次可以从选区和侧影辨认，演示用的画线在退出标记后不会变成网格。
- **两个简模练接缝**。[柱体去盖加环 08:30](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=510)、[调成鼓面 09:00](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=540)、[复制后相交 09:20](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=560)、[贴着交线切 09:50](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=590)、[从内部选面 10:20](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=620)、[两边对点 10:55](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=655)、[退远看接合 11:25](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=685)。练习时将两个开口朝同一侧，留出能观察内壁的视角。先切出要共用的边，去掉相互包住的内面，再对点合并。以接缝中每条边都由两面共享、原有开口仍在为通过条件。
- **一根细发**。[横纵分辨率 12:45](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=765)、[两端收细 13:20](https://www.bilibili.com/video/BV1oLp76vEsb/?p=1&t=800)。圆形倒角很适合先试柔细的小束。用线框比较横向一圈与沿长度的段数，再改控制点半径。

## 四阶段发束练习

打开 [strands.blend](../assets/strands.blend)，另存一份来练。用 Blender 5.3 做的原创练习件，曲线、用色、控制点数和角度都按这次练习另设。正面看到的是四个阶段，第二束下方的小轮廓是截面。可以直接从大纲视图按名字选对象。

1. **看中轴**。选 `01 · 圆管`，进编辑模式，取消全选后只移中间一点。切正面和侧面，看哪一段轮廓随它改变。撤销。对比 `02`，两条路径的中轴相同，差别来自截面和控制点半径。
2. **改共享截面**。在物体模式换选 `P · 共享截面`，正视进入编辑模式，全选，`S X 0.85`。看 `02`、`03A`、`03B` 一起变窄，`01` 和 `04` 保持原状。撤销。只想改一束，先复制截面，再把该束曲线数据中的倒角物体改指副本。
3. **改局部粗细**。换选 `02 · 压扁收尖`，编辑模式取消全选，只选最下面的发尖控制点。用 `Alt+S` 拖动，或在侧栏的项目里将半径从 0.019 改成 0.25，放大确认末梢变钝。撤销，再试倒数第二点，尖头还在，变化延伸到了上游。
4. **把宽面转给镜头**。换选 `03A · 倾斜`，只选第四个控制点，`Ctrl+T` 输入 `15` 并确认。正侧各看一次宽度，再隐藏、显示橙色 `03B` 比较前后遮挡。若局部突然收窄，先退回原角度，再让相邻两点分摊扭转。侧面能看到两束之间的间隔。
5. **检查转网格后的尖端**。`04` 是改动前的 `03A` 单独转网格的结果。编辑模式改为选点，取消全选，通过顶点组 `Tip · 单尖` 选择末端，只有一个点。另复制一根 `03A` 自己转换对照，查看未合并的末端小环。练习文件还对转换时端盖生成的重合边界做了清理。两束接成一体又是下一项练习，参照前面的 26 和 27 两课。

若要重新生成，下载 [build_strands.py](../scripts/build_strands.py)，在脚本所在目录开启独立后台 Blender，给出未占用的文件名。渲染可选，输出图中隐藏了辅助截面和线框。

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python build_strands.py -- strands-new.blend --render strands-new.png
```

## 01 P31 菲比 · 从一整块后发分出发尖

帽子下面的长发，大部分体积连成一块。和前面的火花长辫分开看。这里先控制整个发壳的形状，再在边缘做出各自朝向不同的发尖。

1. **把头包进去。** [对照头宽 P31 00:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=20)，[切半镜像 P31 02:56](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=176)。细分方块得到简化弧面，正面对眉眼，侧面对后脑。[脸侧边界 P31 12:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=732)时已经能从仰角看额前空隙。不要把后脑拉长来补前面刘海的长度。
2. **留出脸旁的负形。** [前发分尖 P31 19:04](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=1144)、[侧看额前空隙 P31 27:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=1655)、[颊边短发 P31 37:54](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=2274)、[合脸看宽度 P31 45:13](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=2713)。在眼角和下巴旁做出两个不同位置的缺口。侧视看有没有切进脸，正视看两边重量是否相称。
3. **整体下拉。** [检查顶部间隙 P31 53:04](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=3184)、[帽檐下的发量 P31 1:02:13](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=3733)、[后发下拉 P31 1:07:32](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=4052)。从上半部逐圈向下延伸，到肩背附近调宽度和离体距离。[细分前留副本 P31 1:14:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=4455)时，体积已基本成立。切发尖前先把背部重叠解决掉。
4. **只切必要的长度。** [背稿分组 P31 1:21:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=4895)、[下缘切出缺口 P31 1:25:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=5110)、[看一排长短尖 P31 1:28:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=5320)、[从侧面看收腰 P31 1:33:30](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=5610)。先做中间最长的一组，再安排两旁。缺口可上浅下深，不用把每条分缝一路切回头顶。
5. **让发梢有前后。** [外壳纵向起伏 P31 1:40:26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=6026)、[从底面查内卷 P31 1:53:59](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=6839)、[顶区相邻脊线 P31 2:05:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=7557)、[局部环线 P31 2:14:14](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=8054)、[最后看头顶 P31 2:15:38](https://www.bilibili.com/video/BV1P3E96gE9A/?p=31&t=8138)。底面能看出尖端有没有全部压在同一平面。若还像梳齿，先改内卷深度、分组宽度和根部终点，保住整体圆弧。
