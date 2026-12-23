# 课程画面摘记与回看

依据[次次先生的公开课程](https://www.bilibili.com/video/BV17fBFB4EFX/)分段抽取画面核对，记录的是取样时刻，可能落在步骤中途。链接用分集和秒数定位，播放器如未跳转可按显示时间拖动。用本机语音识别辅助定位讲解，以下概括可见的白板、节点、实例与预览，没有逐字转录。每节的迁移练习由本技能设计。

## P1 前言

- [04:28](https://www.bilibili.com/video/BV17fBFB4EFX/?p=1&t=268) 白板将概念、学习动机、学习方法和实际应用连成循环。
- [05:52](https://www.bilibili.com/video/BV17fBFB4EFX/?p=1&t=352) 材质图按框拆成较小的功能组，预览只看局部输出。

**迁移练习**　先命名视觉结果，再隔离负责它的节点组。

## P2 拆分学习

- [11:14](https://www.bilibili.com/video/BV17fBFB4EFX/?p=2&t=674) 头发高光下分出 KK 和 Matcap，AO、固有阴影与 Rim 另列。
- [12:31](https://www.bilibili.com/video/BV17fBFB4EFX/?p=2&t=751) 面部另列眉毛透视，衣服分出褶皱、金属、AO 与动态高光。

**迁移练习**　转灯和转镜头分开拍，辨别固定在贴图上的暗纹和会移动的光。

## P3 逆推贴图功能

- [15:45](https://www.bilibili.com/video/BV17fBFB4EFX/?p=3&t=945) 换入衣服数据图，在角色背面看灰阶纹路。
- [17:16](https://www.bilibili.com/video/BV17fBFB4EFX/?p=3&t=1036) 测试材质实例提供纹理参数和静态分量遮罩，单选 R 后在模型上看到头发区黑白分布。
- [23:24](https://www.bilibili.com/video/BV17fBFB4EFX/?p=3&t=1404) 白板将 LightMap 和参考截图联系起来。

**迁移练习**　把同一遮罩投到实际网格，再与参考图上的接缝、褶皱或反光位置对照，避免仅凭贴图颜色命名通道。

## P4 皮肤材质

- [33:40](https://www.bilibili.com/video/BV17fBFB4EFX/?p=4&t=2020) 皮肤实例同时有底色、相机方向与光照相关参数，右侧在实际腿部检查裙下投影和曝光。
- [40:11](https://www.bilibili.com/video/BV17fBFB4EFX/?p=4&t=2411) Rim 的遮罩调整函数分别暴露平滑度和偏移量，颜色另设参数。
- [47:35](https://www.bilibili.com/video/BV17fBFB4EFX/?p=4&t=2855) 相机向量与顶点世界法线点乘，反相再调遮罩。先混合边缘颜色，随后再用反相遮罩混合 AO 色。

**迁移练习**　先只看 1−dot(N,V) 的灰阶范围。隔离边缘颜色与 AO 的混合顺序，防止裙边暗处被亮边整片抬高。这里的角度遮罩与 P15 的等距效果分开检查。

## P5 衣服知识点拆分

- [11:32](https://www.bilibili.com/video/BV17fBFB4EFX/?p=5&t=692) 白板针对示例衣料将 _D 的 RGB 归为底色、A 归为 AO；_P 的 R、B、A 分别标注金属度、细节阴影或 AO、光泽度。此帧未给 G 下结论。
- [13:35](https://www.bilibili.com/video/BV17fBFB4EFX/?p=5&t=815) 参考图上圈出袖口、胸前和裙摆的局部变化。
- [17:01](https://www.bilibili.com/video/BV17fBFB4EFX/?p=5&t=1021) 整理后将褶皱关联到法线 RG 和 _P.B，将 KK 与 Matcap 分到两种不同风格的动态高光。

**迁移练习**　用平法线和纯白 AO 分别替换，判断褶皱靠方向变化还是固定明暗。把示例的通道约定当成待验证的猜测。

## P6 衣服基础材质

- [03:13](https://www.bilibili.com/video/BV17fBFB4EFX/?p=6&t=193) 衣服材质图中，金属区域遮罩有独立的平滑控制。
- [15:53](https://www.bilibili.com/video/BV17fBFB4EFX/?p=6&t=953) 采样法线的 R、G 分量，Append 合成二维向量送入 DeriveNormalZ，并单独预览。
- [19:19](https://www.bilibili.com/video/BV17fBFB4EFX/?p=6&t=1159) 材质实例和角色躯干并排，检查肩带、胸前褶皱与腰带。

**迁移练习**　先确认采样器是否把法线解码到有符号范围。若原始线性 RG 为 0–1，先映射到 −1 至 1 再重建 Z。若 Normal 采样已经得到完整单位向量，直接使用。

## P7 衣服质感

- [16:42](https://www.bilibili.com/video/BV17fBFB4EFX/?p=7&t=1002) 底色与阴影色送入颜色混合函数，遮罩在进入前反相。
- [27:09](https://www.bilibili.com/video/BV17fBFB4EFX/?p=7&t=1629) GGXSpecular 接收法线、经过空间变换的光向量和由光泽度反相得到的粗糙度，结果乘 AO 遮罩。
- [34:37](https://www.bilibili.com/video/BV17fBFB4EFX/?p=7&t=2077) 相机位置减世界位置并归一化，配合上方向和叉积构建基向量。
- [38:52](https://www.bilibili.com/video/BV17fBFB4EFX/?p=7&t=2332) MatcapUV 用于采样，贴图颜色再乘色彩参数和两个遮罩的乘积。

**迁移练习**　将 GGX 与 Matcap 分别单独输出。转灯看第一路、转视角看第二路，最后检查 AO 是否误伤金属亮面。不要把 P5 的白板候选算法全当成这节的最终接线。

## P8 面部基础颜色

- [18:30](https://www.bilibili.com/video/BV17fBFB4EFX/?p=8&t=1110) 鼻侧出现局部亮斑，实例中 AO 色、高光色等参数分开。
- [19:45](https://www.bilibili.com/video/BV17fBFB4EFX/?p=8&t=1185) 鼻部高光支路用 UV 的 U 分量限制区域，另建相机向量与顶点法线的点积遮罩。
- [23:35](https://www.bilibili.com/video/BV17fBFB4EFX/?p=8&t=1415) Matcap 的 UV 经乘法和加法调整后进入贴图。
- [25:10](https://www.bilibili.com/video/BV17fBFB4EFX/?p=8&t=1510) 顶点色 R 反相进入唇部遮罩调整函数。
- [27:36](https://www.bilibili.com/video/BV17fBFB4EFX/?p=8&t=1656) 实例中调整 Matcap 和唇部遮罩，角色下唇只保留小亮点。

**迁移练习**　给鼻和唇分别调面积与视角衰减。顶点色 R 全白时，反相后权重为零，应先查顶点色导入和 LOD，不要靠增加亮度补救。

## P9 头发基础

- [05:48](https://www.bilibili.com/video/BV17fBFB4EFX/?p=9&t=348) 参考图与白板并排，头发高光拆出 KK 和 Matcap 两路。
- [25:11](https://www.bilibili.com/video/BV17fBFB4EFX/?p=9&t=1511) 顶点世界法线与变换到世界空间的另一组法线分别归一化，插值后送入点积和遮罩调整。
- [33:55](https://www.bilibili.com/video/BV17fBFB4EFX/?p=9&t=2035) Matcap 坐标支路有独立法线混合参数，叉积得到的两个轴分别和混合法线点乘，再合成二维坐标。
- [36:58](https://www.bilibili.com/video/BV17fBFB4EFX/?p=9&t=2218) Matcap 颜色经过分区和高光遮罩相乘，另见高光遮罩的幂次调整。

**迁移练习**　分别输出基础明暗和 Matcap 所用的法线。插值权重试 0 和 1，找出是哪组法线让整片亮带变碎。

## P10 头发细化

- [08:09](https://www.bilibili.com/video/BV17fBFB4EFX/?p=10&t=489) 自定义点光蓝图在构造脚本里取 Actor 位置，拆出 XYZ 组为线性颜色 RGB，写入材质参数集合。
- [16:17](https://www.bilibili.com/video/BV17fBFB4EFX/?p=10&t=977) 白板画出以点光位置为中心的作用半径。
- [16:35](https://www.bilibili.com/video/BV17fBFB4EFX/?p=10&t=995) 头发材质的 SphereMask 输出乘 AO，之后用平滑度和偏移量调整。

**迁移练习**　用可移动定位物检查亮区是否跟随，先看球形遮罩灰阶，再叠加颜色。构造脚本只覆盖构造时的更新，游戏中移动还需更新参数。

## P11 头发高光

- [11:15](https://www.bilibili.com/video/BV17fBFB4EFX/?p=11&t=675) 预览球显示折线状亮带。变换后的向量与归一化相机向量点乘，随后可见平方和反相处理。
- [20:46](https://www.bilibili.com/video/BV17fBFB4EFX/?p=11&t=1246) 相机与顶点法线点积后进入遮罩调整，另一支出现位移贴图 T_Shift。
- [21:41](https://www.bilibili.com/video/BV17fBFB4EFX/?p=11&t=1301) 实例把 KK 强度形状、相机偏移、边缘过渡与 Matcap 参数分组，角色发束上可看到断续白带。
- [32:06](https://www.bilibili.com/video/BV17fBFB4EFX/?p=11&t=1926) 曲线编辑器和角色并排，发束亮带已带紫色倾向。

**迁移练习**　先关 Matcap，用灰阶看 KK 的位置、宽度、分束和边缘过渡。再开 Matcap 补整体光泽，最后调颜色曲线。

## P12 眼睛透视

- [04:23](https://www.bilibili.com/video/BV17fBFB4EFX/?p=12&t=263) EyeMask 纹理对象送进 ParallaxOcclusionMapping，高度比例先除以 100，最小与最大步数单独设置。
- [05:59](https://www.bilibili.com/video/BV17fBFB4EFX/?p=12&t=359) 画面出现两组视差函数，绿色向量选择高度通道。
- [07:08](https://www.bilibili.com/video/BV17fBFB4EFX/?p=12&t=428) 视差 UV 用于采样，纹理输出乘高光颜色参数。

**迁移练习**　先让高度为零，再渐增绝对值并转镜头。检查凹凸方向和眼睑边界，降低步数后实测近景台阶与 GPU 成本。本节的透视是眼球内部视差。

## P13 眉毛细化

- [06:45](https://www.bilibili.com/video/BV17fBFB4EFX/?p=13&t=405) 眉毛材质里相机位置减去绝对世界位置。
- [08:36](https://www.bilibili.com/video/BV17fBFB4EFX/?p=13&t=516) 材质已改半透明，位移方向经归一化和乘法，另为透明度添加 Depth Fade。
- [08:52](https://www.bilibili.com/video/BV17fBFB4EFX/?p=13&t=532) 实例里在侧前方近景调整 Offset。
- [09:48](https://www.bilibili.com/video/BV17fBFB4EFX/?p=13&t=588) 白板以多条视线和轮廓交点示意相交区域。

**迁移练习**　先让眉片沿视线轻微靠近相机，再用深度淡化柔化交界。分别检查眉头、眉尾和侧脸，不能用全局关闭深度测试解决遮挡。

## P14 刘海阴影

- [08:44](https://www.bilibili.com/video/BV17fBFB4EFX/?p=14&t=524) 画面中作者展示自己的知乎说明，重点是转动后阴影仍留在脸和头发范围，阴影颜色跟随背后的表面。
- [14:46](https://www.bilibili.com/video/BV17fBFB4EFX/?p=14&t=886) 细节面板显示表面域、半透明、无光照、双面。BackHSV 参与场景颜色处理。
- [15:04](https://www.bilibili.com/video/BV17fBFB4EFX/?p=14&t=904) 刘海影材质中，屏幕 UV 同时送往 Scene Color 与 Scene Depth。上支 RGB 转 HSV 后做乘法再转回，下支将深度除以参数、饱和并反相，连到不透明度。
- [15:33](https://www.bilibili.com/video/BV17fBFB4EFX/?p=14&t=933) 此时上支在转回 RGB 后又乘 Color_RGB，便于将背景调整和额外染色分开。
- [16:58](https://www.bilibili.com/video/BV17fBFB4EFX/?p=14&t=1018) 实例调色时刘海下方出现醒目的红色窄区。

**迁移练习**　先用高对比色定位覆盖，再恢复阴影色。下支是距离衰减，不能据此推断投影形状来源。

## P15 等距边缘高光

- [18:09](https://www.bilibili.com/video/BV17fBFB4EFX/?p=15&t=1089) 屏幕坐标和偏移向量相加，再取 Scene Depth。画面可见多组不同位置的深度采样。
- [32:12](https://www.bilibili.com/video/BV17fBFB4EFX/?p=15&t=1932) 后处理图读取 SceneTexture 的自定义模板，取 R 后送入 If。
- [32:43](https://www.bilibili.com/video/BV17fBFB4EFX/?p=15&t=1963) 角色组件的自定义深度已启用，示例模板值为 1。
- [33:29](https://www.bilibili.com/video/BV17fBFB4EFX/?p=15&t=2009) 收尾图把邻域深度变化与距离控制拆成两组，便于分开观察。

**迁移练习**　先输出灰阶梯度，再加距离淡出，最后套模板。多个角色共用模板时先核查编号归属，近景明显而远景消失时先关距离项。

## P16 描边

- [05:51](https://www.bilibili.com/video/BV17fBFB4EFX/?p=16&t=351) 顶点世界法线乘 Scale，接世界位置偏移。
- [09:27](https://www.bilibili.com/video/BV17fBFB4EFX/?p=16&t=567) 立方体测试显示边界黑线，用于观察硬边处轮廓。
- [14:18](https://www.bilibili.com/video/BV17fBFB4EFX/?p=16&t=858) 描边材质使用双面、遮罩和无光照，遮罩支路可见反相节点。
- [15:32](https://www.bilibili.com/video/BV17fBFB4EFX/?p=16&t=932) 角色描边网格的槽位中，描边实例和排除用材质分开分配。

**迁移练习**　先检查外壳面向，再检查角点法线分裂。眼眶、眉片和透明层按槽排除，仍有内线时检查局部线宽遮罩。
