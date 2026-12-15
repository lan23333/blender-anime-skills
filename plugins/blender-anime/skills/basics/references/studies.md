# 从常用动作到小物件

## 01 P2 界面 · 同一件东西在三个地方看

先在左上角认清[文件菜单与偏好设置 P2 00:16](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=16)。再看[顶部工作区的加号 P2 00:56](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=56)。工作区管各个窗口怎样排布。想回建模界面先切回布局，看清当前对象和模式再操作。

1. **中间的视口。** [移动和旋转工具 P2 01:31](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=91)会改变物体上显示的操作器。接着看[方块切换模式 P2 01:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=95)，整个方块高亮与点、边、面显示不同。找不到某个命令时，先确认光标在哪个窗口、左上角写着什么模式、当前选的是整件还是其中一些面。
2. **视口右侧的侧栏。** [位置、旋转与尺寸 P2 01:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=115)在视口内展开。默认键位在视口按 `N` 显隐侧栏，按 `T` 显隐左侧工具。如果整个侧栏都收起来了，先展开再找标签。
3. **右上大纲与下面的属性。** [从场景列表找到当前对象 P2 02:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=135)后，画面里方块旁又多了球体。看[球体的修改器与材质 P2 02:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=2&t=155)，分别确认列表高亮、模型描边和属性页标题指向同一物体。属性页若固定到了别的对象，先检查图钉状态。

## 操作时先看鼠标所在区域和当前模式

先看应用是不是已可用。已有 Blender 时直接在项目副本操作。首次安装参考[官方下载页](https://www.blender.org/download/)与[下载演示 00:20](https://www.bilibili.com/video/BV1Ybuq6nEom/?p=1&t=20)，不依赖课程群或第三方安装包。以下针对默认键位。快捷键不符时在对应编辑器用 `F3` 搜中英文操作名，数值以当前显示单位为准。

| 要做什么 | 在哪里操作 | 判断结果与纠错 |
| --- | --- | --- |
| 看清楚一个部件 | 3D 视图中键绕转，Shift+中键平移，滚轮缩放，小键盘句点聚焦，斜杠切局部视图。小键盘 1、3、7 看正、侧、顶，5 切透视和正交 | 无小键盘用视图菜单或右上坐标器。视角变了，物体变换值不应变化。[看视图 P3 00:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=3&t=35) |
| 只动一块网格 | 选物体，Tab 切编辑模式，主键盘 1/2/3 切点边面。Alt 点连续边，鼠标悬停 L 选相连区域，Alt+Z 切透视选择 | 漏到背面用侧视复查，选到不相干部件时先隔离。[局部选区 P7 08:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=7&t=520) |
| 移动、旋转、缩放 | G、R、S 后加 X、Y、Z 约束，Shift+Z 排除 Z 轴。输入数值回车。方向不对看变换方向和对象局部轴 | 先用低幅度确认方向，变形太多检查 O 衰减编辑与滚轮半径。磁铁开启时看吸附目标。[轴向缩放 P4 03:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=4&t=185)、[衰减控制 P8 03:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=8&t=190) |
| 控制绕谁变换 | 物体原点决定自身旋转与镜像等操作的基准。枢轴临时设成中点、各自原点或 3D 游标 | 多个花瓣要围绕同一个点旋转，就用同一中心。每个凸台各自收小才用各自原点。[偏移原点 P6 00:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=6&t=50)、[多件缩放 P12 03:45](https://www.bilibili.com/video/BV1P3E96gE9A/?p=12&t=225) |
| 复制、分开、连接 | 编辑模式 Shift+D 后右键可取消位移并保留新几何，P 按选中项分离。物体模式 Ctrl+J 合为同一对象 | 合对象后仍可能有多块独立网格。需要连续表面时，先比边环点数，再桥接、补面或局部 M 合并。[原位取衣片 08:41](https://www.bilibili.com/video/BV1rBWk6SEBx/?p=1&t=521) |
| 切面与增线 | E 延伸，I 内插，Ctrl+R 放环切，K 切轮廓并回车，Ctrl+B 倒角，G G 滑移 | 挤出后右键只取消位移，留在原处的重复面要立刻撤销处理。环切停住先看三角面、极点和断边。[挤出 P9 03:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=9&t=205)、[内插框 P10 05:35](https://www.bilibili.com/video/BV1P3E96gE9A/?p=10&t=335) |
| 平滑和保形 | 平滑着色控制光照插值，锐边影响着色连续性。细分会改变轮廓，倒角或支撑环可以控制边缘弧度 | 切无材质预览看剪影。加密后形状缩掉，先看支撑和开口。[锐边 P11 01:20](https://www.bilibili.com/video/BV1P3E96gE9A/?p=11&t=80)、[薄片厚度 P13 11:50](https://www.bilibili.com/video/BV1P3E96gE9A/?p=13&t=710) |

叠修改器前先想输出。镜像放在细分前通常便于合缝，实体化前后顺序会影响弧面厚度和开边。阵列的相对位移随包围盒变化，固定间距用恒定位移。曲线控制长条走势，晶格适合多处一起调大形。临时关闭一项，看它改变的究竟是哪一步。[阵列位移 P14 03:55](https://www.bilibili.com/video/BV1P3E96gE9A/?p=14&t=235)、[晶格 P15 01:15](https://www.bilibili.com/video/BV1P3E96gE9A/?p=15&t=75)、[曲线控制 P15 06:05](https://www.bilibili.com/video/BV1P3E96gE9A/?p=15&t=365)

## 按难点看课中做法

### 圆体、收口与材质

先在球体的上下两极各收一圈，压出顶部凹坑，侧视推果腹。梗从弯条起形。UP 从一个点挤出叶片轮廓，选边界用 `F` 补面，再用 `K` 切点、`J` 接线，补出可弯曲的横向分段。斜视看叶根有没有扎进梗旁，叶尖和叶根应能独立翘起。看[叶片取点 P19 10:45](https://www.bilibili.com/video/BV1P3E96gE9A/?p=19&t=645)、[叶形闭合补面 P19 11:07](https://www.bilibili.com/video/BV1P3E96gE9A/?p=19&t=667)、[切线连点 P19 11:26](https://www.bilibili.com/video/BV1P3E96gE9A/?p=19&t=686)、[叶片横向分段 P19 11:57](https://www.bilibili.com/video/BV1P3E96gE9A/?p=19&t=717)。课中把细分另设为 `W`，默认键位用右键菜单的“细分”或搜索 `Subdivide`。给果皮、梗和叶分色。用一张从地面弯到背景的面接住阴影，移灯观察亮斑。有三层轮廓和落影后才微调粗糙度。[苹果起形 P19 01:54](https://www.bilibili.com/video/BV1P3E96gE9A/?p=19&t=114)、[叶片 P36 11:10](https://www.bilibili.com/video/BV1C14c6yEoG/?p=36&t=670)、[弧形背景 P20 12:51](https://www.bilibili.com/video/BV1P3E96gE9A/?p=20&t=771)

举一反三，窄口、宽腹和矮底台都能从少数环控制。[礼帽收腰 P29 03:20](https://www.bilibili.com/video/BV1C14c6yEoG/?p=29&t=200)、[圆瓶短颈 P34 04:45](https://www.bilibili.com/video/BV1C14c6yEoG/?p=34&t=285)、[水池台阶 P35 04:30](https://www.bilibili.com/video/BV1C14c6yEoG/?p=35&t=270)。玻璃、液体或透明效果需要单独验证引擎、厚度和背面，仅靠透明度不能保证效果。

### 对称与重复

- **扇形花**。顶视用少量面做一片水滴花瓣。把游标放在花心，枢轴切到游标。复制一瓣，绕垂直于花面的轴转 `360/N` 度。比如五瓣花平放在 XY 面，每次只选最新一瓣，`Shift+D` 后右键取消位移，再 `R Z 72` 回车。每轮都要先复制再旋转，共做四轮。已经有第一瓣时只加 N−1 瓣，避免首尾叠面。把花移到帽子或吊坠上再调倾角。[从一瓣到整朵 P22 12:45](https://www.bilibili.com/video/BV1C14c6yEoG/?p=22&t=765)、[吊坠花饰 2:11:05](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=7865)
- **对称吊坠**。先定外轮廓，做半个心形后镜像，检查对称面焊点和缺口。再按轮廓内插金属边与内芯，给侧面厚度。内凹处挤压先减小内插量，补关键转折。最后放挂环和顶花，金属边在缩小预览下仍应有明暗。[心形轮廓 1:30:50](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5450)、[边框分色 2:31:11](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9071)、[面积灯 2:36:45](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9405)
- **分段圆环**。先完成一个节距，围绕圆心重复，检查第一段与最后一段间隙。耳机两端用同样思路确定连接角度。[齿轮 P23 04:45](https://www.bilibili.com/video/BV1C14c6yEoG/?p=23&t=285)、[头梁 P38 14:20](https://www.bilibili.com/video/BV1C14c6yEoG/?p=38&t=860)。直排重复结构则用屋瓦练阵列。[沿坡排瓦 P21 26:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=21&t=1570)

### 硬表面与图标

从厚薄关系开始。主壳用大块、按钮和面板用浅浮起或凹入的独立片。先从侧面看厚度，再看最终缩略尺寸。小图标保留一两处最关键的负形或颜色。硬边高光不匀时，查非均匀缩放、重叠面、法线与倒角重叠限制。[气泡尾尖 P43 06:35](https://www.bilibili.com/video/BV1C14c6yEoG/?p=43&t=395)、[相机镜头圈 P46 06:00](https://www.bilibili.com/video/BV1C14c6yEoG/?p=46&t=360)、[掌机圆角壳 P48 08:20](https://www.bilibili.com/video/BV1C14c6yEoG/?p=48&t=500)、[摇杆底座 P4 08:40](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=4&t=520)

## 22 P45 小蛋糕 · 两种随机控制

22 P45 先做奶油，再用几何节点放糖粒，最后在着色器里分别上色。两次随机解决不同的问题。

1. **让螺旋形成体积。** [找曲线扩展 P45 03:55](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=235)和[添加螺旋 P45 04:14](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=254)后，[调圈数和半径 P45 04:36](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=276)，把平面的三圈拉开高度。[增加倒角深度 P45 04:59](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=299)让一根线撑成管。调末端控制点半径，再[放回杯口 P45 05:12](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=312)看上下层是否留空。没有扩展时，用控制点手排向上收缩的路径也能做出这个形。
2. **先满铺再筛。** UP 另建承载几何节点的物体。把奶油拖进节点编辑器，在“物体信息”选相对空间，几何输出连到“在点上实例化”的点输入。[物体信息与实例化 P45 07:55](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=475)、[棱角球接到实例 P45 08:15](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=495)。刚接上时球太大会遮住奶油，先减半径。对象本身还在场景里，别重复输出一层奶油。
3. **把平滑、数量分开。** [试按角度平滑 P45 08:42](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=522)后，UP [替换平滑节点 P45 09:08](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=548)，在球体分支用“设置着色平滑”。[添加随机值 P45 09:25](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=565)，经黑白常值色带进入实例化的“选中项”。白区留下糖粒，黑区跳过。[随机筛选 P45 09:53](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=593)降低覆盖量，再[更换种子 P45 10:05](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=605)看分布。若每圈都太规整，先检查点来自哪里，控制点和表面采样点的密度可能不同。
4. **再变颜色。** 在球体几何分支[单设糖粒材质 P45 13:20](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=800)。切到着色器，用另一种[物体信息的随机输出 P45 14:12](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=852)接[常值色带 P45 14:30](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=870)，颜色接底色，[回看彩色糖粒 P45 15:05](https://www.bilibili.com/video/BV1C14c6yEoG/?p=45&t=905)。密度正确但全部同色，先看选中的材质、色带停靠点和实例是否仍保留。若打算提前实现实例，需要另存每份实例的随机属性，不能假定材质仍能读到相同的随机值。

## 一次出图检查

把目标物放进相机取景，确认活动相机、画幅、渲染尺寸和百分比。透视相机先定合适距离再改焦距调取景。正交相机调整正交比例来改变取景大小。试渲染后打开真正保存的图检查裁切、落地、最暗面读形和颜色。[相机取景 P18 03:10](https://www.bilibili.com/video/BV1P3E96gE9A/?p=18&t=190)、[两种视角演示 P25 04:00](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=25&t=240)、[查看结果 P26 05:15](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=26&t=315)。

## 23 爱心吊坠 · 把镜像、内插和旋转复制连起来

这节前半先用简单形体演示。[柱体线框 52:23](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=3143)、[柱体开口 55:13](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=3313)和[球面局部凸起 1:07:59](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=4079)适合先练选择与挤出。要直接做吊坠，从[对照小图拆件 1:22:09](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=4929)开始。下面把整节拆成可以单独验收的几步。

1. **两瓣先看外轮廓**。[单面起形 1:25:00](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5100)、[从中心分开 1:26:25](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5185)、[半片变整心 1:27:50](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5270)、[修左右鼓度 1:29:15](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5355)。先做一半，镜像合中线。用较少的点控制上端凹口、两侧最宽处和底部尖端。回顶视看对称与高度。
2. **分边框和内芯**。[内插后转侧视 1:32:05](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5525)、[检查轮廓与开口 1:33:30](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5610)、[中心抬高 1:36:20](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5780)。整片内插时确认中心没有多一道缝。转到掠视角，外框和内芯应有高低落差。凹口处若自交先减内插量。
3. **让正背面都能读出厚度**。[看侧壁 1:39:10](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=5950)、[内圈与放射面 1:43:21](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=6201)、[凹口汇合处 1:47:36](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=6456)、[转动检查侧影 1:54:41](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=6881)。放大看顶部凹角，再回侧面看隆起。硬质小件可保留切面感。高光碎裂时，先查内凹位置是否叠点或有一条极细长的面。
4. **空心花与实心叶分开做**。[环片 1:57:32](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=7052)、[环边加厚 2:01:47](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=7307)、[收成瓣尖 2:06:02](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=7562)、[校正内外壁 2:08:52](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=7732)、[四瓣合看 2:13:08](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=7988)。一瓣做完再复制。四瓣用 90°，以花心为枢轴，内侧孔洞要保留。另看[单片叶形 2:17:23](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=8243)与[叶片绕根旋转 2:18:48](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=8328)，这次转轴放在叶尖相接的位置。
5. **组合和分色**。[侧面装花 2:21:38](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=8498)、[边角小件 2:25:53](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=8753)、[外框选区 2:30:09](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9009)、[花框金属色 2:32:59](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9179)、[红色内芯 2:34:24](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9264)。先统一检查小件厚度和整体大小，按用途分材质。外框与花朵可共用金属，红芯另调。
6. **拿灯光查面**。[面积灯与物体距离 2:37:14](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9434)、[看最终高光 2:38:39](https://www.bilibili.com/video/BV1xB4y6uE9N/?p=1&t=9519)。检查者可先固定模型和视角，只移动灯。高光跟着移动说明需要调光或粗糙度，裂纹始终粘在固定位置则先查几何。

把练习迁移到圆章、叶片吊饰或原创徽记时，替换外轮廓，保留“外框与内芯分开、先试一瓣、最后检查小尺寸反光”这三项判断。
