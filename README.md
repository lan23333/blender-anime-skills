# Blender 二次元实操

一个中文 Codex 插件。安装一次，就能按操作检索 Blender 教程，也能直接调用八个专项技能来制作模型、绘制贴图或排查问题。

[下载插件 ZIP](https://github.com/lan23333/blender-anime-skills/releases/latest/download/blender-anime-plugin.zip) · [下载离线目录](https://github.com/lan23333/blender-anime-skills/releases/latest/download/blender-anime-catalog.html) · [课程总表](plugins/blender-anime/skills/guide/references/course-map.md) · [火花直播操作表](plugins/blender-anime/skills/wardrobe/references/live.md)

<a id="install"></a>
## 安装到 Codex

在终端运行以下两条命令。第一条添加这个仓库提供的插件源，第二条安装插件。

```sh
codex plugin marketplace add lan23333/blender-anime-skills
codex plugin add blender-anime@lan23333-blender
```

打开新的 Codex 会话，试着输入下面这句话。

```text
$blender-anime:guide 找到火花直播里做裙褶的片段，分别说明哪一步删除了面，哪一步溶解了边。
```

也可以下载插件 ZIP，完整解压到固定目录，保留 `.agents` 等隐藏文件夹。在解压后包含 `plugin.json` 的目录里运行以下命令。两种安装方式任选一种。

```sh
codex plugin marketplace add .
codex plugin add blender-anime@lan23333-blender
```

插件装在 Codex 里。要编辑 `.blend` 文件还需在本机安装 Blender。单独浏览目录时，直接用浏览器打开下载的 HTML 即可。检索、三维预览和示例下载都能离线使用，点击原片链接时才需要访问 B 站。

![离线目录中查询火花裙褶，三维预览显示褶谷与下摆线框](plugins/blender-anime/assets/catalog.png)

## 按任务选技能

| 调用 | 适用任务 |
| --- | --- |
| [`$blender-anime:guide`](plugins/blender-anime/skills/guide/SKILL.md) | 查原片、找时间点、安排跨专题制作顺序 |
| [`$blender-anime:basics`](plugins/blender-anime/skills/basics/SKILL.md) | 视图、网格、修改器和小道具 |
| [`$blender-anime:character`](plugins/blender-anime/skills/character/SKILL.md) | 头身、眼眶、眉睫和表情片 |
| [`$blender-anime:hair`](plugins/blender-anime/skills/hair/SKILL.md) | 发束截面、曲线倾斜、发辫和接缝 |
| [`$blender-anime:wardrobe`](plugins/blender-anime/skills/wardrobe/SKILL.md) | 肩袖、衣壳、裙褶、腰结与鞋靴 |
| [`$blender-anime:uv`](plugins/blender-anime/skills/uv/SKILL.md) | 切缝、展开、检查镜像重叠和拉伸 |
| [`$blender-anime:paint`](plugins/blender-anime/skills/paint/SKILL.md) | 眼睛、发丝、衣纹、底色和材质分区 |
| [`$blender-anime:shading`](plugins/blender-anime/skills/shading/SKILL.md) | 三档明暗、脸影、金属和描边 |
| [`$blender-anime:motion`](plugins/blender-anime/skills/motion/SKILL.md) | 骨架、权重、摆动循环和输出 |

### 可以这样问

- `$blender-anime:hair 检查这份模型的刘海。正面看很厚，侧面又像圆管，应该先改截面还是倾斜？`
- `$blender-anime:uv 我画了布偶的左脸，右脸也变黑了。帮我区分笔刷对称、镜像和 UV 重叠。`
- `$blender-anime:wardrobe 结合 06 1:17:28 解释怎样清理下摆，标出操作前后要看的位置。`

离线目录可搜索 `火花裙褶`、`01 P70` 或含 `p` 和 `t` 参数的 B 站原片链接。打开课例，点击「复制本课调用」即可带上专项名、课号和时间。练习按需选用。

## 示例与依赖

- [发束文件](plugins/blender-anime/skills/hair/assets/strands.blend)展示四个阶段。[裙褶文件](plugins/blender-anime/skills/wardrobe/assets/pleats.blend)可以切换 `Lean` 和 `Lift` 形态键。
- [卡通材质库](plugins/blender-anime/skills/shading/assets/anime-toon.blend)通过 Blender 的「文件 → 追加 → Material」选取 `AN_Study_Toon`。用法见[节点说明](plugins/blender-anime/skills/shading/references/node-library.md)。
- 本地检索脚本使用 Python 3.10+ 标准库。模型生成脚本和 UV 检查脚本在 Blender 中运行。只有独立的 `face_field.py` 需要额外安装 NumPy、Pillow 和 SciPy。
- 本版在 Windows、Codex CLI 0.177.4 和 Blender 5.3 上验证。插件没有后台服务、安装钩子或外部账号配置。

## 来源与覆盖范围

本项目独立整理自 [blender_- 的公开投稿](https://space.bilibili.com/543372456/video)，包括[火花直播分享课](https://www.bilibili.com/video/BV1rBWk6SEBx/)。感谢原作者的公开教学。本项目与原作者、Blender 和 OpenAI 无官方合作关系。

截至 2026-12-15，目录收录 30 条投稿、397 个分 P，按重收录关系整理为 206 组，提供 3,177 个可回看的原片位置。每个分 P 都分段抽看了实际画面，关键操作另有加密回看。总片长约 303 小时，含重复收录，未逐秒通看。原片观察、应用建议和自制练习分别列出。视频、字幕、原作者课件与第三方插件均未打包。

插件结构与安装方式可参阅 [OpenAI 插件打包指南](https://developers.openai.com/plugins/build/plugins)。
