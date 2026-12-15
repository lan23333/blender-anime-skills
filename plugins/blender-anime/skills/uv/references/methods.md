# UV 展开 · 逐课操作和判断

用课号查找。中栏按画面和讲解还原操作先后，右栏给出迁移到新文件时的判断。课号是比照版本的原片，重收录版的时间可能不同。按分 P 回看原操作，见[本专题课例](lessons.md)。

## 01 系统课

| 课号与部位 | 课中操作顺序 | 用在新文件时 |
| --- | --- | --- |
| [01 P17](https://www.bilibili.com/video/BV1P3E96gE9A/?p=17) UV 起步 [棋盘格定位 04:45](https://www.bilibili.com/video/BV1P3E96gE9A/?p=17&t=285) · [补缝重展 05:48](https://www.bilibili.com/video/BV1P3E96gE9A/?p=17&t=348) | 用猴头说明表面展开到平面的关系。选面展开，看 UV 窗口里挤在一起的线，再给材质接棋盘格，从三维找到变形集中的地方。补标缝合边后全选重展，对比方格。 | 方格被拉成长条说明局部比例失真，同样方的格子忽大忽小则要检查密度。先解决失真，再统一各岛大小。 |
| [01 P26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=26) Doro 排 UV [核对UV层名 11:42](https://www.bilibili.com/video/BV1P3E96gE9A/?p=26&t=702) · [摆岛查朝向 26:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=26&t=1565) | 先把身体和小装饰分缝展开。脸与五官的 UV 层名不一致，回数据属性统一名称。分离前后发壳，顺发束内侧开缝，整组摆放后再把小件插入余隙，切回三维检查面朝向。 | 展开后有一部分找不到，先查活动层和材质读图层是否一致。层改名不会自动把两张布局变成同一张，需再核对坐标。 |
| [01 P34](https://www.bilibili.com/video/BV1P3E96gE9A/?p=34) 菲比 UV [头发岛间距 07:22](https://www.bilibili.com/video/BV1P3E96gE9A/?p=34&t=442) · [头部展开 38:08](https://www.bilibili.com/video/BV1P3E96gE9A/?p=34&t=2288) · [腋下缝线 45:04](https://www.bilibili.com/video/BV1P3E96gE9A/?p=34&t=2704) | 先隔离头发，按刘海、侧片和长后发的内外面拆开，缩放旋转后给岛间留出空隙。切换到头部，检查耳根和颌下的走线，处理单侧后再看镜像。帽饰和衣身接着拆，独看袖口与衣摆内侧。 | 头部复用前，先确定表情片和非对称标记是否要独立。衣缘的锐边可以拿来找候选缝，还要看它是否真的把筒壁摊开。 |
| [01 P46](https://www.bilibili.com/video/BV1P3E96gE9A/?p=46) 管理员 排 UV [帽壳棋盘格 05:00](https://www.bilibili.com/video/BV1P3E96gE9A/?p=46&t=300) · [颈带与链环 37:12](https://www.bilibili.com/video/BV1P3E96gE9A/?p=46&t=2232) · [整身密度 52:23](https://www.bilibili.com/video/BV1P3E96gE9A/?p=46&t=3143) | 给模型接上棋盘格，隔离头套、身体查曲率高的区域。逐束拆头发，狭长岛单独检查，再到头、项圈、链扣和脚。全身带格子合看，把脸和外壳先摆好，长条放在边角，最后补放小岛。 | 密度取舍先以脸和远处仍看得见的图案为准。小件可以少占面积，但脚趾之间、项圈内侧等细缝还要留出扩边。 |
| [01 P69](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69) 火花 UV 拆分 [发壳漏缝 11:14](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=674) · [局部松弛 19:26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=1166) · [长束与辫子 43:27](https://www.bilibili.com/video/BV1P3E96gE9A/?p=69&t=2607) | 隔离前后发壳，沿内侧和束间标缝。试展发现局部仍被一点牵住，回三维定位并改缝。上棋盘格后分批选岛、松弛，优先安排可见的大发片，再调背面小岛。继续分开帽顶与圈带、长耳正背、长束和细辫，最后回看肩颈和眼周，给脸部接上棋盘格。 | 先看需要单独挑染的区域，防止两侧共用一笔。长束变成细针时回模型查缝有没有到端点，再决定是否放松 UV。 |

## 29 猫猫糕

| 课号与部位 | 课中操作顺序 | 用在新文件时 |
| --- | --- | --- |
| [29 P5](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5) 猫猫糕 UV 拆分和排列 [长条展开 03:55](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=235) · [尾巴留纹理空间 20:20](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=1220) · [整理岛距 33:37](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=5&t=2017) | 先决定眼和手臂哪些可镜像复用，暂时只展一份。各部件分开标缝展开，长条校直，检查方格。将要画图案的尾部留大一些，再排进同一张图，最后恢复镜像和共用区域。 | 把需要独立的红叶和细纹先圈出来。共用 UV 会让同一笔出现在两侧，排岛前先核实哪一处需要独占，再平衡分辨率。 |
| [29 P6](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6) 猫猫糕 OBJ 到 BP [导出前检查 01:15](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=75) · [BP网格 02:30](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=150) · [颜色覆盖 05:35](https://www.bilibili.com/video/BV1RTeB6DEWL/?p=6&t=335) | 补全镜像，核对 UV，选中模型导出 OBJ。进入 BodyPaint 后导入，处理自动带来的材质，新建绘制贴图，把分层文件与模型放在一起。用单色回读确认哪些面接上了图。 | 导出的专用副本可以合并，保留可编辑源。缺色时先比导入前后的 UV、面数和材质分配，确认贴图链接再开画。 |

## 30 海藻偷偷

| 课号与部位 | 课中操作顺序 | 用在新文件时 |
| --- | --- | --- |
| [30 P3](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3) UV 和手绘 [单瓣切口 09:40](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=580) · [棋盘格 19:21](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=1161) · [眼片分配 40:33](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=2433) · [侧后渐变 1:11:09](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=4269) · [球体蓝边 1:27:20](https://www.bilibili.com/video/BV1QGkWz6Ewk/?p=3&t=5240) | 重复件先留一份拆分，单独看尖瓣、眼睛与肢体的棋盘格。整理布局时正面眼岛比背面留得大。进入绘图软件后分出脸和外壳，铺粉紫底与青蓝过渡，绕到侧后补色，最后点细碎亮斑。 | 均匀铺排之前先决定重点。查跳色要同时看相邻两瓣和单瓣前后，外缘透明的部分也要给底色留余量。 |
