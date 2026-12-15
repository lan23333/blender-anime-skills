# 火花直播操作表，从肩袖到裙褶与腰饰

[原片 2:06:47](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1)。画面从已有角色素体和发型开始，演示上衣、短裙、腰结和局部图案。这里按实际屏幕变化分段。命令用 Blender 常规键位复现，面数与坐标按自己的衣料调整。没有底模时先用椭圆柱作躯干占位，保留替换空间。

## 前半段，先让最少的线把衣服撑起来

| 从这里看 | 观察操作 | 复现时检查 |
| --- | --- | --- |
| [肩臂选区 07:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=440) | 从肩部跨到上臂，回原图对领口开度，再补选肩前的面 | 领口有没有挖得过大，带没带到头发或身体内面 |
| [肩袖外扩 10:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=620) | 一侧衣片已经镜像出去，镜头从正面转到上方、背面，局部调离体距离 | 侧看关节顶点和腋下。外扩整个身体很容易保留多余起伏 |
| [对齐分段 16:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=1000) | 打开穿透，先让两边的高度和分段能对上，再接中间的横向面带 | 接线之前数两端的点，先处理一对边，不够再细分 |
| [补面和连点 18:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=1110) | 遮住身体看新接的网格，接着演示开口和已有面上的连接区别 | `F` 可从选中点、边建立边或面。已有面上要连出实际切线可试 `J` 连接顶点路径，检查是否穿过多余面 |
| [侧面推外形 20:50](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=1250) | 正面已经接成网格，侧面仍埋入身体，选一小组面向外推，再调下部弧形 | 轮廓跟不上时才加线。先查胸下是否仍跟着躯干向内凹 |
| [下缘对齐 24:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=1460) | 选下边界，沿高度轴拉平后向下延伸，举原画核对束腰高度 | Z 轴朝上时用 `S Z 0`。镜像中线要另外校准，`S X 0` 只保证所选点的 X 一致 |
| [修斜接线 27:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=1630) | 放大前中线，切开局部再简化多余连接，切回整件看平滑 | 中心一条线是否有重叠点或异常暗痕 |
| [肩颈绕查 30:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=1830) | 镜头转到后肩，沿领口与肩峰改弧，转回正面校对领宽 | 后片也要有留量，避免前面合适而背面拉成直线 |
| [腋下看空隙 36:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2180) | 从下方看前后片包住上臂的位置，再调腰侧的下缘 | 检查布料与身体之间有没有可以看穿的孔 |
| [下摆收腰 40:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2420) | 先把底部拉窄，再在上方加宽，让衣料堆在紧口上 | 看侧面的折返，再看远处是否只剩一圈硬管 |
| [袖口放量 43:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=2620) | 前臂末端从等粗筒变成收紧的袖口，回到立绘核对肩到手腕的粗细 | 肘弯与手腕要留活动余量，褶皱不必均匀排满 |
| [修线间距 54:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3280) | 先把裙子粗搭好，又回上衣调整相邻的长短段 | 这段提到“流连接”。没有相同扩展时用环切、边滑移和手调弧度 |

## 中段，读懂裙褶的剖面

1. [从腰向下放大 52:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3140)。复制腰部走向，分离、镜像、沿下缘挤出，先盖住髋部。[上衣与裙腰交界 57:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3460)切到侧视确认两层谁在外面。[绕看下摆 1:03:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=3790)从侧后和下方确认前后高度与轮廓。
2. [判断哪些褶要建 1:11:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4290)。先对照参考图，辨认轮廓变化。这个案例在中下段安排几何，腰部不必沿每道褶一直切到顶。[红线示意下摆转折 1:12:16](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4336)里，UP 临时在截图上画出夸张的连续凹凸，再往上画放射线。这是对比另一种大折摆的示意，回到当前模型仍然只在下半截加线。[绕裙分段 1:13:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4400)从一个方向逐段补线。碰到现有边距合适就借用，过宽就另切，把视角旋到侧面再判断一节的宽度。
3. [挑出上窄下宽的面带 1:15:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4510)。换到面选择，逐条检查窄面。每条之间留连续的外表面。[沿法向压入 1:16:12](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4572)用 `Alt+E` 中沿法向挤出向内压，[仰视谷底 1:16:22](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4582)时看每个凹槽保留的深度。[溶边后撤销 1:16:52](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4612)能看到 `Ctrl+X` 紧接 `Ctrl+Z`，这次没有保留。[清理裙底封口 1:16:56](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4616)时换到面选择，绕裙加选每个凹槽下面的小面。[删除底部小面 1:17:26](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4646)后槽口通到下缘，外侧的宽面和谷底竖条仍在。
4. [选择同一侧折边 1:17:52](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4672)。以每一褶的局部右侧为准，绕裙保持同一个方向。切换视角后以相邻两道褶为参照，屏幕右侧会随视角变化。[回退多选的边 1:18:26](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4706)，重新核对整圈高亮。[溶解多余折边 1:18:32](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4712)时才用 `Ctrl+X`，观察两侧的面如何并起来。先对一褶试溶解边，确认外侧宽面连续且谷底还在，再批量做。不同网格不要机械照抄选边数，溶解与删除面产生的结果不同。
5. [检查折线着色 1:19:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4780)。沿不同褶追加选择竖边，[绕看青色边标记 1:20:14](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4814)，在编辑与物体模式间切换核对明暗。边的着色与几何起伏分别调。
6. [选内侧下摆点 1:21:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4880)沿一圈选谷底内点，检查没有多选外侧。[双击 G 沿边上提 1:21:44](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4904)连续按两次 `G`，沿原来通向腰部的边滑移少量。对比褶口的高低，不要把下摆整圈升高。[收束上端布线 1:22:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4940)在褶顶连点。[圈出下缘转折 1:22:50](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4970)时，UP 在平滑轮廓上标出折进去的那一小截。[数褶顶的五条边 1:23:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=4990)时，留意近似四边形的下面多了一个接点。复现时在点选择下沿边界数一遍，确认补线后转折没被拉平，再检查细分时有无夹痕。

如果是叠裙，接着看[服装指南](wardrobe.md)里的安魂曲案例，观察挂件挡住的褶如何提前收掉。要查看单独的示范网格，可以打开[三阶段裙壳](pleats.md)。

## 后段，先做腰结，再决定哪些花纹值得用网格

- [腰前定结心 1:25:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5120)先定带子下垂的方向，[从上方校带宽 1:29:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5350)对照腰弧调整一侧。[压出中间束结 1:32:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5530)单独处理包住中部的短环。调好镜像基准后，[两瓣分开旋转 1:38:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=5920)让一边向下、另一边向外。[建立垂带 1:43:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=6210)从主瓣下方另做细长片，侧面和前面都要看。
- [领口加翻边 1:49:50](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=6590)选一圈领边，先做翻起的量，再从侧下方查夹缝。[上衣与裙子分色 1:54:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=6870)切到着色窗口，以红、深色和腰结区分层次。先看大色块，避免替换了共用材质。
- [取局部贴花面 1:58:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7110)只截取要印花的前片，[展开局部衣片 2:00:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7220)让局部面有自己的 UV。[从黑底到透明花纹 2:01:20](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7280)看黑底、半透明过渡到露出红衣的效果，再用 UV 平移和缩放调花纹。
- [裙边改用材质分区 2:03:30](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7410)遇到前后结构不同，临时改用裙摆的窄面带。[给窄带指定浅色 2:04:10](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7450)给这一圈指定新材质，[转视角看成品 2:05:40](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=7540)退回全身检查。这个方法适合简单色条。连续花纹、烘焙或贴图交付还需正式展开。
