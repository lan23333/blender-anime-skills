# 让 UV 适合接下来要画的东西

## 开缝前先确定哪些区域必须独立画

先列贴图用途、最终尺寸、目标软件、是否有独立烘焙通道、左右是否要画不同内容。原有成品贴图、形态键、骨架或库链接存在时，先复制工作对象和 UV 层，记录当前渲染用 UV。应用缩放和修改器的操作放到单独的交换副本验证。

| 需求 | 处理 | 复查 |
| --- | --- | --- |
| 两臂、双眼壳或袜子明确同纹 | 先展一侧，再镜像复用。课上点心的部分部件采用此法 | 左右纹理方向是否一致，画任一侧是否意外改另一侧。[判断可复用区 P5](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5)、[镜像后重叠 P5 34:19](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=2059) |
| 红挑染、脸侧标记、破损、单侧文字、手画遮蔽 | 保留独占空间，或给局部图案独立贴花层 | 用临时色点验证只改一边。[头发的不对称 P69 18:11](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1091)、[局部挑染 P73 3:17:06](https://www.bilibili.com/video/BV1P3E96gE9A/?p=73&t=11826) |
| 跨脸扫光 | 为阈值图准备可镜像的正面布局，标出 U 轴中心。有需要就另建脸部 UV 层 | 左右镜像后采到对应面颊，底色上的痣和腮红保持原位。[导出脸部线稿 P15 00:32](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=15&t=32) |
| 光照烘焙、唯一 AO 或特定引擎通道 | 按目标的独占要求另排，隔离刻意复用的岛 | 分别验证材质采样的 UV 名称和导出后的索引。不得把底色重叠方案直接套到每个通道 |

## 一次只解决一组岛

1. **检查网格**。确认活动 UV 层，线框下排查未接上的同位点、藏在内部的面、异常缩放与反面。开透视查看选择范围。对有镜像的对象，同时看基础网格与最终求值结果。不要为了展开抹掉正在使用的绑定和形态键。[本应相连的位置 P3 09:14](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=554)、[缩放检查 P3 20:02](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=1202)
2. **标缝**。编辑模式选边 → 右键标记缝合边。边线应把封闭体打开到能摊平。先在最少被看到的转折、分色线和遮挡处试，沿一圈追到终点。需要跨面连续画的区域尽量留在一起。标锐边和标缝独立处理。[转折处标缝 P5 02:08](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=128)、[试展时定位异常的岛 P69 10:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=620)
3. **试展开**。右侧只选这一组的面，`U` 展开，先试基于角度。左窗悬停按 `L` 检查哪些面连在同一岛。没有预期的联动时核对 UV 同步选择和选择模式。闭合条带要额外切一道横截面。对规则四边形带，先整一个基准面，试跟随活动四边形，避免硬拉弯曲区。[局部展开 P5 05:56](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=356)、[长条与圆面 P5 12:49](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=769)
4. **检查棋盘格**。临时把 UV Grid 或 Color Grid 经明确的 UV Map 接到测试材质，纹理宽高比与交付一致。看格子是否接近方形、是否忽大忽小、方向标记是否镜写。格子成菱形说明局部剪切，大方格多意味着分到的像素少。跨缝格线可跳位，应关注两边密度、纹样方向和真正画上去的图案。[检查与重展 P5 07:00](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=420)、[整头检查 P19 24:56](https://www.bilibili.com/video/BV1Dkja6SEdK/?p=19&t=1496)
5. **复查问题再摆放**。有岛长成针或连成团，先查未断开的边、断点、折叠面、未选面和固定点。平整区域可局部放松。规则带的两端若要拼图案，记下边界对应点，避免强制拉直后纹理被压扁。
6. **像素预算**。先平均孤岛缩放作相同密度的起点，再按镜头重新分配。脸和眼睛要能容下瞳孔和高光，白发分界要能留几像素。遮住的内壁或帽底可缩小，给故事性花纹留面积。在最终画布上按像素估算岛间距，例如 2048 图上的 16 像素约占 0.0078 UV。打包选项里边距定义因方法而异，按最终图量两岛的实际空隙，给两侧扩边与缩小过滤留空间。[区分正面和背面岛 P69 26:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1615)、[长岛排空位 P46 56:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=46&t=3365)

## 切在哪里

- **头脸**。尽量保住眉眼鼻口的连续区域。耳后、颌下、头发盖住的部分优先试缝。耳廓正背面可分开。[帽子上长耳的正背 P69 36:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2168)
- **头发**。先定内外面与刘海、后脑的接线，再看发尖是否挤成针。马尾长条按流向安排。白发大面上需要贯穿几束的亮带时，留可对齐的邻接边或直接跨缝投绘。[沿发束走线 P69 05:45](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=345)、[细辫检查 P81 42:00](https://www.bilibili.com/video/BV1DFuE6tEqU/?p=81&t=2520)
- **衣服**。试腋下、袖内侧、躯干侧缝和背后。袖口、腰带、袜边先当带状岛检查，花边首尾要接。多层裙内外层别互相盖住。[衣侧和袖筒 P34 45:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=34&t=2731)
- **道具**。杯口、帽檐、柱壳分成端盖与侧壁。将侧壁纵缝藏后方，有字的外侧要控制左右方向。[底座条带 P5 25:06](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=1506)

## 01 P69 火花 · 找到漏缝，决定哪些岛要独占

这里连续看三个判断。两块表面长得像，不代表它们应当缝在一起、展成同一形状或共用同一块像素。

| 原片入口 | 看 UP 怎样操作 | 在自己的工程里怎么判断 |
| --- | --- | --- |
| [只留头发 P69 00:18](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=18)、[发壳前后分开 P69 07:44](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=464)、[背面图案不对称 P69 08:02](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=482) | 隔离发壳，沿分束处和内外面交界标缝。转到后脑，整体看两侧。先考虑后续怎么画，再决定保留多少独立表面。 | 先列出挑染、发夹压影、刘海投影出现在哪一侧。几何可以对称，底色仍可能要独占。 |
| [从岛找到发根 P69 10:30](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=630)、[放大交会点 P69 11:14](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=674)、[缩到一张面 P69 11:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=700)、[重选接缝 P69 11:54](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=714)、[展开后再选 P69 12:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=732) | 左边一小片仍牵在大岛上。转动右边的头发，从整束缩到一张面，沿发根找到交会处。重选附近的边改缝，再展开，回 UV 窗口检查选择范围。 | 两岛只在尖端拖出一条细线时，先别把点拉开。在三维视图查最后一小段边是否漏标、缝是否走错分支。改一处就重展当前部件，防止破坏已排好的其他岛。 |
| [临时建材质 P69 14:43](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=883)、[按 UV 接棋盘格 P69 15:24](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=924)、[提高格子密度 P69 15:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=935)、[移动 UV 找内面 P69 15:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=955) | 在材质里把 UV 贴图节点的坐标送进棋盘格纹理，颜色接到输出。逐步加密到看得清发尖。回展开窗口选一片，轻移后绕到发束下面，判断对应的是内层还是外壁。 | 棋盘格的缩放只改观察密度。要知道哪片在动，可以在 UV 窗口 `G` 试移再右键取消。先确认看见的纹理确实用了当前 UV 层。 |
| [对照两瓣形状 P69 18:01](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1081)、[决定分开摆放 P69 18:11](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1091)、[选中间直边 P69 18:36](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1116)、[展开局部让它松弛 P69 19:26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1166) | 两片轮廓接近，UP 先比对两侧，再保留两块独立区域。把中间边线整理直，调整两边的网格，再选局部用展开命令放松。 | 画不同颜色时保留两片。需要直边也只把关键边拉直，出现窄瘪格就减小调整量。录像中可见 TexTools 面板，手工对齐一排 UV 时也能按方向用 `S X 0` 或 `S Y 0`。 |
| [取出几片小岛 P69 24:52](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1492)、[分出背面 P69 26:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1615)、[转动弯岛填空隙 P69 27:46](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1666)、[整头排完 P69 31:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1865) | 可见的大面先占位置。剩下弧形、带尖的小岛逐一旋转、缩放，嵌进大岛边的空隙。 | 先保住外壁的绘画面积。空隙里能放下弯片，还要看两侧扩边是否够用，避免缩图时串色。 |
| [帽上格子拉长 P69 34:32](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2072)、[拆长耳 P69 36:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2168)、[看圆面和带状岛 P69 39:33](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2373)、[绕看长束和细辫 P69 43:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2611)、[选遮挡侧的边 P69 45:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2710)、[对照辫节 P69 49:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2990) | 换帽子后，耳尖格子一度成了长条。沿部件结构分开前后片，再展开。长发和辫子单拿出来，转到被盖住的一侧找走缝位置。 | 看铺开的形状，也要看模型上的格子。条带上有规律地拉长，多半要查接缝、展开和比例。辫子只在某个拐点歪，优先查局部。 |
| [头颈交界 P69 51:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=3065)、[眼周轮廓 P69 53:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=3188)、[检查头部展开 P69 54:13](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=3253)、[脸上棋盘格 P69 55:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=3315) | 从头发切回头颈，眼周另选一圈，再用整张脸检查。课中演示到方法和局部结果。 | 要画一边深一边浅的脸时，两侧的同名部位都选一次，确认不会写进同一片区域。下面一集的布偶就出现了这个问题。 |

**一边下笔，两边都变色。** 对照[布偶双颊同时出现黑块 P70 53:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=3215)。先在临时层关掉笔刷对称和穿透，给单侧画一个点。如果另一边也变，再在 UV 编辑器分辨两边是否共用坐标，检查镜像修改器生成的另一侧与活动贴图使用的 UV。若两片本来就独立，先查材质和绘画设置。确实重叠且要画异色时，在工作副本把对应面分出独立空间，保留其余岛位置，换新布局另存纹理、迁移已有颜色，再做一次单侧试点。这里的排查和修法是应用建议。分色过程见[手绘贴图](../../paint/SKILL.md)。

## 查错与交接

可用随附的 [uv_report.py](../scripts/uv_report.py) 在文件副本上生成数值报告。脚本只读取网格，报告到终端或新文件。示例从 UV 技能根目录执行。

```sh
blender --background --factory-startup --disable-autoexec model.blend --python-exit-code 1 --python scripts/uv_report.py -- --size 2048 2048 --out report.json
```

用 `--object "Head"` 指定对象，可重复。`--uv "Face"` 明确指定 UV 层，省略时用当前活动层。`--evaluated` 另查修改器后的求值网格，其面号可能与编辑笼不同。面号从 0 起，`status` 为 `ok` 仅表示完成计算。`issues` 列零面积、超出单格、负绕序、拉伸与样例面号。`worst_faces` 优先列最严重的面。`anisotropy` 是面内两个主方向的伸缩比，1 最均匀，默认超过 2 提示，可用 `--ratio 1.5` 改阈值。`pixels_per_world_unit` 是每个 Blender 世界单位分到的像素数，按三角面统计最小、中位、最大值。未计入着色器中的坐标变换。缺层或找不到对象会注明状态。UDIM、镜像及刻意改变密度可能完全合理。UV 岛间重叠仍须在 Blender 中全选后用重叠选择和棋盘格复核。脚本不做自动焊接、重排或保存工程。

交给绘制软件时，隔离实际要画的对象，隐藏参考和备用件。检查导出的 UV 层、顶点与材质分配。按目标尺寸导出透明背景的 UV 布局与选中物体 OBJ，在空场景重新导入一次，试涂一个跨缝标记再撤销。OBJ 在这里用于绘制交换，原始骨架和修改器留在源工程。[UV 布局尺寸 P3 46:50](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=2810)、[导出选中对象 P70 00:01](https://www.bilibili.com/video/BV1P3E96gE9A/?p=70&t=1)、[交换文件 P6 00:55](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=55)

操作入口见 [Blender 接缝](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/unwrapping/seams.html) 和 [UV 编辑](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/editing.html)。
