# 教程与证据范围

若要边看边做，先看下方讲义的眼尾与颌缘部分，再做[眼位冲突练习](practice.md)。拿到自己的图片后，按[参考图助手说明](setup.md)核对标尺，再用[逐区造型与诊断](face.md)复查斜脸。

## 读过的讲义与图文

- [ASW Academy · 动漫风格角色建模讲义](https://image.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling) 由本村・C・純也主讲。第 13–19 页介绍选取主姿势、粗模阶段借助临时骨骼旋转回配与检查肢长。第 29–35 页讨论斜脸颊弧，第 36–39 页讲口角后收与厚度，第 40–47 页比较眉眼体积与眼尾后包，第 48–55 页区分脸宽与后方颌缘。参考的是讲义页面文字，操作转译到 Blender。
- [キャド研 · Blender 角色建模](https://cad-kenkyujo.com/blender-character/) 的三面图准备和分部建模段落概述了躯干边环、臂根和腿根的连接。按现代 Blender 界面放图见[助手说明](setup.md)。[全身练习](body.md)里的支撑点、试动作与衣壳检查为应用建议。
- [キャド研 · Blender 角色脸部建模](https://cad-kenkyujo.com/blender-character-modeling/) 可对照面部中线、眼口周围的建面、调整深度与连接方式。
- [Yoshikawa Studio · 三视参考图配置](https://yoshikawastudio.com/blender-background-img/) 以 Blender 4.5 示范参考图的放置与显示。具体选项可查 Blender 官方手册的[图像空物体](https://docs.blender.org/manual/en/latest/modeling/empties.html?highlight=image+reference)与[相机投影](https://docs.blender.org/manual/en/latest/render/cameras.html?highlight=lens+type)。
- [dskjal · 眼睛建模](https://dskjal.com/blender/eye-modeling) 对比贴图、板片与球眼。板眼朝向和曲率的试调适合独立板片。带眼眶的模型先试讲义中的眼尾包裹，避免混用两种结构的处理方式。

### 眼面与眨眼的对照阅读

- 上述 ASW Academy 讲义第 43–47 页比较斜脸的远近眼宽度。整眼斜放可能在侧面多露鼻侧眼白，仰视显得眼尾下垂或失焦。讲义建议让眼尾后收，即使省略实体眼球也要表现睑弧。
- [Original Game · 目、眼球を作る](https://original-game.com/blender28-making-girl-2/) 示范向内挤出眼周、放入 UV 球、正面定位置和大小，再压浅前后厚度。见[图 118 的侧面厚度](https://original-game.com/wp-content/uploads/2019/06/blender118.jpg)与[图 119 的顶视线框](https://original-game.com/wp-content/uploads/2019/06/blender119.jpg)。这里只核对图文，未看内嵌视频。
- [中尾そら · 眼睛绑定](https://note.com/nakao_sora/n/n3d5c3f8eff5e) 的板状黑眼珠在侧移时穿到睫毛前。作者先调眼骨，再用驱动器按横移量后收，系数依模型而定。
- [作ってVRで動かすブログ · 第 86 篇](https://amaotolog.com/vr/117) 在半闭时发现局部过斜，回到闭眼形态调整顶点。

[侧看眼面歪斜](eyes.md)中的分层隔离、同一横向位置的竖截面对照和半程前后各八分之一的采样是本技能的综合练法。上述图文没有给出适用于所有角色的眼面倾角。

## 二手文字材料

[学习者对ふさこ「顔のモデリング（前編）」的复习笔记](https://vtuber-hudan.hatenablog.com/entry/Blender_FusakoIsMyGod_1)中，正面脸到后脑的段落提供了从眼口周边起面、连接鼻颊再补颅腔的思路。未观看这节原视频。上面的[半脸练习](face.md)结合其他资料重新编排，起步点数、回退办法与表情测试仅作练习建议。

## 四节视频的定位线索

仅依据公开播放器时间轴的缩略图预览记录，未连续观看全片、听取音频或读取字幕。时间约有一格误差，通常约 5 秒，第三节约 5–10 秒。只列画面能支持的观察，不从跳采间隔推断按键、参数、作者意图或完整工序。

| 原片与定位 | 可见内容 | 不能据此推断 |
| --- | --- | --- |
| blender_- [P40 约 02:40](https://www.bilibili.com/video/BV1P3E96gE9A/?p=40&t=160)、[约 14:25](https://www.bilibili.com/video/BV1P3E96gE9A/?p=40&t=865) | 灰头、正面透看设定，后段可见侧面鼻唇下巴及斜下视图 | 图像标尺、确切旋转角 |
| blender_- [P53 约 37:22](https://www.bilibili.com/video/BV1P3E96gE9A/?p=53&t=2242) | 薄圆片、正面眼区、仰视眼眶和侧面上睑 | 眼片曲率、眼白接法 |
| 啊杰啦 [头型与脸部布线约 06:25](https://www.bilibili.com/video/BV1tXwZe6EpB/?t=385) | 口周分区、侧唇、鼻下与颊部布线 | 镜头中的线环是否当场新建 |
| ふさこ / 3D自習室 [眼睛课原作](https://www.youtube.com/watch?v=wPhxYozU5LE) · [不要叫我顺顺发布的中文版本约 05:30](https://www.bilibili.com/video/BV1YV4y1u7qM/?t=330) | 中文版预览中能看到双球、侧面交叠和仰视眼睑 | 原作对应时间、球心半径与形变参数 |

锚点演算、截图回配例子、排查次序、肌肉走向练习、左右转头采样、LOD 和实机复测都是本技能的应用建议。01 P40 和 01 P53 已收录在原课程索引中。本页四段预览只补充定位线索，均不增加课程或时间点计数。插件只附文字说明和原页链接，不含这些教程的原图、视频、字幕或课件。
