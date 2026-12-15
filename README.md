# Blender 二次元实操

用中文让 Codex 在 Blender 里做模型、改工程、查问题。提供设定图或现有文件，说明要交付的结果。插件包含一个制作入口和八个独立专项，保留原有调用名。

[下载插件 ZIP](https://github.com/lan23333/blender-anime-skills/releases/latest/download/blender-anime-plugin.zip) · [下载离线目录](https://github.com/lan23333/blender-anime-skills/releases/latest/download/blender-anime-catalog.html) · [工程检查与同机位预览](plugins/blender-anime/skills/guide/references/workflow.md)

<a id="install"></a>
## 安装到 Codex

在终端运行以下两条命令。第一条添加这个仓库提供的插件源，第二条安装插件。

```sh
codex plugin marketplace add lan23333/blender-anime-skills
codex plugin add blender-anime@lan23333-blender
```

打开新的 Codex 会话，试着输入下面这句话。

```text
$blender-anime:guide 按我提供的设定图做一个角色灰模，先完成头身、主发束和衣壳，交付可编辑的 .blend 和正侧预览。
```

也可以下载插件 ZIP，完整解压到固定目录，保留 `.agents` 等隐藏文件夹。在解压后包含 `plugin.json` 的目录里运行以下命令。两种安装方式任选一种。

```sh
codex plugin marketplace add .
codex plugin add blender-anime@lan23333-blender
```

插件装在 Codex 里。要编辑 `.blend` 文件还需在本机安装 Blender。单独浏览目录时，直接用浏览器打开下载的 HTML 即可。检索、三维预览和示例下载都能离线使用，点击原片链接时才需要访问 B 站。

![离线任务目录，可选制作、修复或只检查，复制任务到 Codex](plugins/blender-anime/assets/catalog.png)

## 按任务选技能

| 调用 | 适用任务 |
| --- | --- |
| [`$blender-anime:guide`](plugins/blender-anime/skills/guide/SKILL.md) | 接手工程、制作完整角色、跨专项诊断与交付 |
| [`$blender-anime:basics`](plugins/blender-anime/skills/basics/SKILL.md) | 视图、网格、修改器和小道具 |
| [`$blender-anime:character`](plugins/blender-anime/skills/character/SKILL.md) | 头身、眼眶、眉睫和表情片 |
| [`$blender-anime:hair`](plugins/blender-anime/skills/hair/SKILL.md) | 发束截面、曲线倾斜、发辫和接缝 |
| [`$blender-anime:wardrobe`](plugins/blender-anime/skills/wardrobe/SKILL.md) | 肩袖、衣壳、裙褶、腰结与鞋靴 |
| [`$blender-anime:uv`](plugins/blender-anime/skills/uv/SKILL.md) | 切缝、展开、检查镜像重叠和拉伸 |
| [`$blender-anime:paint`](plugins/blender-anime/skills/paint/SKILL.md) | 眼睛、发丝、衣纹、底色和材质分区 |
| [`$blender-anime:shading`](plugins/blender-anime/skills/shading/SKILL.md) | 三档明暗、脸影、金属和描边 |
| [`$blender-anime:motion`](plugins/blender-anime/skills/motion/SKILL.md) | 骨架、权重、摆动循环和输出 |

### 先说要改什么，再说保留什么

- **制作**　`$blender-anime:wardrobe 在这份素体上做单向百褶裙。保留原身体和绑定，给我独立衣片、工程和底视图。`
- **修复**　`$blender-anime:hair 把主刘海压扁一些，其他共用截面的发束保持原样。保存副本并给出相同机位的前后对照。`
- **只检查**　`$blender-anime:uv 检查画一侧两侧都变色的原因，列出涉及的网格、UV 层和图像，先不要修改。`

在离线目录选择专项和任务类型，可以改写需求后复制到 Codex。目录本身不会运行 Blender，也不会上传模型。实际编辑需要本机可用的 Blender 及可访问的源文件。

### 对照修改前后

[scene_check.py](plugins/blender-anime/skills/guide/scripts/scene_check.py) 可在独立 Blender 后台进程里检查场景。它能列出共享发束截面、形态键、修改器、UV 和图像依赖。传入指定对象后，可按同一中心和比例输出正面、侧面、斜视等几何预览。用法见[工程检查](plugins/blender-anime/skills/guide/references/workflow.md)。

几何预览不包含原材质。检查颜色和光照要用目标引擎渲染，检查循环要连续播放。

## 示例与依赖

- [发束文件](plugins/blender-anime/skills/hair/assets/strands.blend)展示四个阶段。[裙褶文件](plugins/blender-anime/skills/wardrobe/assets/pleats.blend)可以切换 `Lean` 和 `Lift` 形态键。
- [卡通材质库](plugins/blender-anime/skills/shading/assets/anime-toon.blend)通过 Blender 的「文件 → 追加 → Material」选取 `AN_Study_Toon`。用法见[节点说明](plugins/blender-anime/skills/shading/references/node-library.md)。
- 本地检索脚本使用 Python 3.10+ 标准库。模型生成脚本和 UV 检查脚本在 Blender 中运行。只有独立的 `face_field.py` 需要额外安装 NumPy、Pillow 和 SciPy。
- 本版在 Windows、Codex CLI 0.177.4 和 Blender 5.3 上验证。插件没有后台服务、安装钩子或外部账号配置。

## 课程参考

查课时用 `$blender-anime:guide 找到火花直播里删除下摆小面和溶解同侧边的片段`。也可以在离线目录切到「课程参考」，搜索 `火花裙褶`、`01 P70` 或带时间的 B 站链接。课中操作、分 P 索引和练习按需查看。

[检索用法和分项索引](plugins/blender-anime/skills/guide/references/lookup.md) · [课程总表](plugins/blender-anime/skills/guide/references/course-map.md) · [火花直播操作表](plugins/blender-anime/skills/wardrobe/references/live.md)

### 来源与覆盖范围

本项目独立整理自 [blender_- 的公开投稿](https://space.bilibili.com/543372456/video)，包括[火花直播分享课](https://www.bilibili.com/video/BV1rBWk6SEBx/)。感谢原作者的公开教学。本项目与原作者、Blender 和 OpenAI 无官方合作关系。

截至 2026-12-15，目录收录 30 条投稿、397 个分 P，按重收录关系整理为 206 组，提供 3,177 个可回看的原片位置。每个分 P 都分段抽看了实际画面，关键操作另有加密回看。总片长约 303 小时，含重复收录，未逐秒通看。原片观察、应用建议和自制练习分别列出。视频、字幕、原作者课件与第三方插件均未打包。

插件结构与安装方式可参阅 [OpenAI 插件打包指南](https://developers.openai.com/plugins/build/plugins)。
