# 自带节点库与脸部阈值图

供缺少课程预设时练习或移植。库由随附脚本独立生成，仅使用 Blender 原生节点。手动方向便于逐项定位问题。没有内置人物、课件、外部图片、脚本驱动或投影计算。材质最后通过强度 1 的自发光显示计算出的颜色。在需要全局照明时检查自发光对场景的影响。

## 先在一颗球上试

1. 新建测试场景，添加平滑的球。文件 → 追加（Append） → [anime-toon.blend](../assets/anime-toon.blend) → Material → `AN_Study_Toon`。把它指定给球，切到材质预览或渲染视图。它是数据块库，直接双击不会得到带模型的场景。
2. 在着色器中把 `AN_Bands` 的 `To Light (World)` 从 `(1,-0.3,0.5)` 改到 `(-1,-0.3,0.5)`。亮侧应跟着换边。它接受世界空间的**指向光源**的向量，内部归一化，避免零向量。移动场景灯不会自动改变这个输入。
3. 把 `AN_Masks` 的 `Rim Gain` 临时设为 0。用 `Split` 移动明暗交界，用 `Mid Width` 调中间色带宽度，用 `Feather` 调两条边的过渡。三个 Tint 都乘到 Base 上。切平光比较底图时，直接把 Base 的来源临时接到自发光颜色。
4. 先用常量测通道。把 `ILM (Data)` 设为纯红应切到金属，纯绿应压暗，纯蓝需把 `Accent Gain` 调到约 0.3 才出现亮斑。确认后再接 Non-Color 的 ILM 图。只想用一个通道时把其他两个填黑。`Metal`、`Fixed`、`Accent Mask` 三个输出可临时直连自发光看灰度。
5. 把图像纹理的底色接到 `AN_Bands → Base`。需要自己的金属图时，把 `AN_ViewMetal → MatCap UV` 接到金属图的矢量，图像颜色接 `AN_Masks → Metal Result`，替代默认的程序化反射带。`Rim Power` 越大，亮边越窄。边缘光与黑色轮廓线分开调。

默认接线如下。

```text
AN_Bands.Color ─────────→ AN_Masks.Shaded Base
AN_ViewMetal.Metal Result → AN_Masks.Metal Result
AN_Masks.Color ─────────→ Emission.Color → Material Output.Surface
```

复制材质后可分别改各个节点组的输入。进入组内编辑会影响所有共享这个组的材质，改内部逻辑前按需将组设为单用户。

## 生成可扫光的脸图

课程在 [分段画脸 P15 00:32](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=15&t=32) 和 [外部合成 P16 00:30](https://www.bilibili.com/video/BV1vxaV6yEQj/?p=16&t=30) 中演示了思路。这里的 [face_field.py](../scripts/face_field.py) 在相邻手绘边界之间按两侧距离插值，生成一张**阈值图**。它保留关键遮罩形状，灰度没有物理距离单位。若项目要求特定 SDF 编码、角度曲线或通道约定，按项目规范另做转换。

1. 最终脸 UV 上画黑底白影，假设光源先在正前方，向头部局部 +X 侧移，再走到后方。选几个中间角度，先标眉弓、鼻尖、唇下与下颌，再画整条交界。白色代表阴影。每一张都复制上一张向外扩，之前的白点必须保留。全亮和全暗已隐含在两端。
2. 导出 2 至 64 张同尺寸、不透明、8 位灰度或黑白 RGB 图。关掉 UV 辅助线与底色。脚本按传入顺序读取，以 128 为白区起点。课程示范可以从 6–8 张开始，先做两三张小图验证也可以。
3. 用带 Pillow、NumPy、SciPy 的 Python 3.10+ 运行。以下命令从技能根目录执行，图片路径换成项目实际文件。可在项目虚拟环境用 `python -m pip install Pillow numpy scipy` 补依赖，无需修改 Blender 内置 Python。

```sh
python scripts/face_field.py masks/01.png masks/02.png masks/03.png masks/04.png -o textures/face-field.png
```

4. 输出为 16 位灰度 PNG，已有文件不会覆盖。对 N 张图，第 i 张的测试条件是 `Field > 1 - i/(N+1)`，从 i=1 数起。四张对应 0.8、0.6、0.4、0.2。脚本若报白区缩小，按给出的左上原点像素坐标对照前后图。不宜强制取并集掩盖错位。阴影本来就要移入又移出的区域，拆成额外遮罩独立控制。

## 接入脸部材质

从同一个库的 **NodeTree** 目录追加 `AN_FaceUV` 和 `AN_FaceTint`，在脸的材质里用添加 → 群组放入两者。脸和身体的光向输入空间不同。

| 来源 | 接到 | 意图 |
| --- | --- | --- |
| UV Map 选脸部展开用的层 | AN_FaceUV 的 UV | 使脸图和绘制时坐标一致 |
| AN_FaceUV 的 Sample UV | 脸部阈值图的 Vector | 只对阈值图做左右翻转 |
| 阈值图的 Color，Non-Color | AN_FaceTint 的 Field | 保持数值关系 |
| AN_FaceUV 的 Cutoff | AN_FaceTint 的 Cutoff | 由光向控制明暗面积 |
| 用原 UV 采样的肤色 | AN_FaceTint 的 Base | 眉痣、腮红等留在原位 |
| AN_FaceTint 的 Color | Emission 颜色 → 材质输出 | 可先看 Shadow Mask 再接成品 |

- 坐标约定为头部朝 −Y、向上 +Z，横向为 X。正前光 `(0,-1,0)` 阈值为 1，正后光 `(0,1,0)` 为 0，左右侧光 `(±1,0,0)` 为 0.5。算法取归一化水平光向的 `(1-y)/2`。垂直光按正前光处理。它没有模拟上下方向的鼻影。
- 默认 +X 使用原图，−X 用 `2 × U Center − U`。U Center 是脸的对称轴在图内的 U 值。左右相反时试把 `Swap Sides` 从 0 改成 1，避免停在中间。若非对称 UV，先给脸另展对称层，或分左右两套图。检查采样是否跨出本岛。
- 手动验证时，先断开 Cutoff 输入并依次填入脚本输出的值，减小 Feather 检查关键形。接回以后只动光不动模型，再只转头。连续过渡会受图像过滤、Feather 和像素密度影响。只有脸变灰时优先查色彩空间及阴影极性。
- 动画需要实时跟随时，取世界光向在头部右、前、上三个正交单位轴上的投影，依次填入 `(右投影, -前投影, 上投影)`。独立头部对象轴向符合约定且无非均匀缩放时，可将同一世界方向经 Vector Transform 的 Vector 模式从 World 转 Object。头和身用同一蒙皮网格时应取头骨的实际姿态，不能靠网格对象旋转代替。

## 重建库

[build_materials.py](../scripts/build_materials.py) 在 Blender 后台创建数据块库。已在 Blender 5.3 的 EEVEE 和 Cycles 做过出图测试。其他版本先试追加和试渲染。旧版读不了新文件时，可在本机版本尝试重建并根据报错检查节点接口。

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/build_materials.py -- study-toon-local.blend
```

输出路径需空闲。交付工程需把实际使用的贴图打包或改成项目相对路径，重新开文件检查。更多原理和课例见[卡通着色](shading.md)。
