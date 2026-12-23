---
name: paint
description: "在 Blender、BodyPaint 3D 或分层绘图工具中制作、修改角色纹理和遮罩，处理固有色、虹膜、挑染、衣纹、接缝和 ILM 通道。适用于平光预览即可看到的问题。"
---

# 从模型上的落笔位置追到最终贴图

脸太尖、下巴偏长、嘴唇显厚或嘴角夹住时，按[下巴与嘴唇三视角对照](../turnaround/references/jaw-lips.md)分别检查形体、表情和着色。

先看材质节点引用的图、活动绘制槽、UV 名称、色彩空间和源图尺寸。保留原图和分层文件，确认其他材质是否共用同一图像。只改某个部件时让该材质指向独立副本。

## 确定修改对象

- **试色**。在副本上做一个可撤销的小点。两边同时变色先关笔刷对称，再查[UV 复用](../uv/SKILL.md)。平光正确、受光才异常时检查[材质](../shading/SKILL.md)。
- **眼睛和脸**。先铺眼白、虹膜、瞳孔，再压上眼睑阴影和提下方反光。缩远看瞳孔朝向，确认高光不会与材质重复。腮红等软色在完整脸上看两侧过渡。
- **头发和衣纹**。用大暗形区分束间层次，沿方向画断开的亮带。挑染在三维定边，在平铺图补足岛外扩边。衣纹先在模型定位置，再平面校间距，回三维查跨缝连续性。
- **遮罩或 ID 图**。先查下游节点实际读取的通道和极性，再逐通道绘制。底色按图像编码读取，数据贴图用 Non-Color。不要假定不同预设共用同一套 ILM 含义。

需要外部绘制时先让选中网格与线稿往返一次。留在 Blender 时可用 Texture Paint 和图像编辑器配合。导出时关闭线框与参考层，图像另存或打包。只保存工程未必保存了像素。

交付实际改过的贴图、工程和可用的源图层。重新载入，检查接缝、远景和未修改区域。笔刷与投射见[分部位画法](references/surface.md)。[课程参考](../guide/references/lookup.md)按需查看。

验收贴图时按[交付验收](../review/SKILL.md)回读交付文件，在目标光照与镜头下检查接缝和颜色。


## 专项工具

先核对当前工程和用户指定的交付目标。

按任务选择 [hand-painted-style](../../library/skills/hand-painted-style/GUIDE.md)、[texture-workflow](../../library/skills/texture-workflow/GUIDE.md)。以 Blender Anime 的角色规范和用户要求为准。外部文档中的 skills/ 路径相对于插件的 library/，SKILL.md 已改为 GUIDE.md。独立脚本路径相对于各自指南。用 python -B skills/blender-core/scripts/run_in_blender.py --list 查可用工具。
