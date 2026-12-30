# Blender 二次元实操

1.8.0 整合了 [UE5 角色着色](plugins/blender-anime/skills/ue5/SKILL.md)、14 个 Blender 技能和参考图匹配资料。现有 14 个专项入口。外部工具按需调用，不重复注册。详见[来源锁定记录](plugins/blender-anime/sources.json)和 [UE5 离线目录](plugins/blender-anime/ue5-catalog.html)。

用中文让 Codex 在 Blender 里做模型、改工程、查问题。提供设定图或现有文件，说明要交付的结果。1.7.0 新增[人体与动作修正](plugins/blender-anime/skills/corrections/SKILL.md)，提供绑骨检查、四肢截面测量和[全流程复测清单](plugins/blender-anime/skills/corrections/references/pipeline.md)。

1.6.0 新增[下巴与嘴唇三视角对照](plugins/blender-anime/skills/turnaround/references/jaw-lips.md)和形态键对照渲染工具。可按“脸太尖”“嘴唇太厚”“笑起来嘴角夹住”定位。另有[肩到腕的造型与变形排查](plugins/blender-anime/skills/character/references/arm-anatomy.md)和只读截面工具。支持按症状查找操作段落，补充了侧视眼面歪斜、板眼偏视和球眼眨眼的排查步骤。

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

插件装在 Codex 里。要编辑 `.blend` 文件还需在本机安装 Blender。单独浏览目录时，直接用浏览器打开下载的 HTML 即可。检索、三维预览和示例下载都能离线使用，打开外部教程或原片链接时才需要联网。

![离线任务目录，可选制作、修复或只检查，复制任务到 Codex](plugins/blender-anime/assets/catalog.png)

## 更新与审查

从 1.8.1 起，Blender Anime 通过 Codex 原生插件市场更新，不再注册启动钩子。使用上面的 GitHub 安装方式时，Codex 应用服务器启动后会检查 Git 插件源，跟踪默认分支的提交。市场版本可能先于 GitHub Release 生效。ZIP 安装需要手动下载新版。

如需立即刷新，在终端运行以下命令，然后打开新会话。

```sh
codex plugin marketplace upgrade lan23333-blender
codex plugin list -m lan23333-blender --json
```

[GitHub Actions](https://github.com/lan23333/blender-anime-skills/actions/workflows/upstream.yml) 每天 UTC 11:23 及手动触发时检查 UE5 Anime、EL4CTEO/blender-skills、arjun988/blender-skills 和 majidmanzarpour/blender-game-skills。仅同步已选模块。兼容白名单包括指南版本号和补齐 Markdown 文件末尾换行。测试和打包通过后自动发布补丁版。同一来源同时存在其他改动时，整组进入审查。

脚本、操作指令、许可证、路径、资源或本地修改冲突进入 PR。审查者检查 upstream-review.json 和实际差异，处理映射并移除报告后再发布。工作流不自动批准 PR，也不在待审分支执行新脚本。上游授权文本见插件内 library 目录。Blender MCP 由用户单独安装。

## 只知道哪里看着不对

```text
$blender-anime:guide 眼睛看起来斜。先检查这份工程，告诉我在哪个角度能复现，先别改。
```

也可以让能读本地文件的 AI 打开 [guide](plugins/blender-anime/skills/guide/SKILL.md)。已知专项就直接读相关小节。只有症状时，可从插件根目录（源码仓库中的 `plugins/blender-anime/`）运行下面的命令。

```sh
python -B -X utf8 skills/guide/scripts/find_task.py "眼睛看起来斜" --limit 1 --json
```

按返回的路径和行号读[眼面排查](plugins/blender-anime/skills/turnaround/references/eyes.md)，结合工程区分视角变化、偏视和眨眼。省略选项可读最多三条文字摘录。查原片时间用 [find_lesson.py](plugins/blender-anime/skills/guide/scripts/find_lesson.py)，按定稿做只读验收用 [review](plugins/blender-anime/skills/review/SKILL.md)。

## 按任务选技能

| 调用 | 适用任务 |
| --- | --- |
| [`$blender-anime:guide`](plugins/blender-anime/skills/guide/SKILL.md) | 接手工程、制作完整角色、跨专项诊断与交付 |
| [`$blender-anime:corrections`](plugins/blender-anime/skills/corrections/SKILL.md) | 检查人体、肌肉与绑骨，复测穿甲、双持、跑跳和走跑转接 |
| [`$blender-anime:turnaround`](plugins/blender-anime/skills/turnaround/SKILL.md) | 按正侧背设定搭角色，校准脸型、五官深度和转头神态 |
| [`$blender-anime:review`](plugins/blender-anime/skills/review/SKILL.md) | 定稿叠图、导出回读、动作接地、实机验收与独立复评 |
| [`$blender-anime:basics`](plugins/blender-anime/skills/basics/SKILL.md) | 视图、网格、修改器和小道具 |
| [`$blender-anime:neck`](plugins/blender-anime/skills/neck/SKILL.md) | 接合头身、修顺颈部弧线，测量完整截面并复核喉部阴影和动作接缝 |
| [`$blender-anime:character`](plugins/blender-anime/skills/character/SKILL.md) | 头身、上肢解剖、眼眶、眉睫和表情片 |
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

### 按三视图建模与校脸

```text
$blender-anime:turnaround 正面和侧面都像，斜脸却显宽。按三视图检查眼角、口角和颌缘，在副本修形，保留正脸神态和侧面鼻唇深度。
```

从零建模时先[对齐正侧背与局部截图](plugins/blender-anime/skills/turnaround/references/alignment.md)。做全身时按[灰模与设定姿势](plugins/blender-anime/skills/turnaround/references/body.md)搭躯干、四肢和支撑点。做头部时按[脸部造型与诊断](plugins/blender-anime/skills/turnaround/references/face.md)检查颅腔、下颌和眉眼。可跟做[眼位冲突练习](plugins/blender-anime/skills/turnaround/references/practice.md)。

在离线目录选择「三视图校脸」，打开操作手册下载 [setup_views.py](plugins/blender-anime/skills/turnaround/scripts/setup_views.py)，按[放图说明](plugins/blender-anime/skills/turnaround/references/setup.md)填写自己的图像路径和锚点。用 Python 3.10+ 可先核对标尺与同名锚点。若提供模型的世界坐标点，助手还能按各图原始像素报告模型相对原画的偏差。确认参考后，再用 Blender 在新工程或副本中放图。脚本不自动生成脸部网格。

### 对照修改前后

[scene_check.py](plugins/blender-anime/skills/guide/scripts/scene_check.py) 可在独立 Blender 后台进程里检查场景。它能列出共享发束截面、形态键、修改器、UV 和图像依赖。传入指定对象后，可按同一中心和比例输出正面、侧面、斜视等几何预览。用法见[工程检查](plugins/blender-anime/skills/guide/references/workflow.md)。

几何预览不包含原材质。检查颜色和光照要用目标引擎渲染，检查循环要连续播放。

### 按定稿验收

```text
$blender-anime:review 只读验收这份角色工程与正式导出。按最新批准的设定核对正侧背，列出每处偏差的部位、视角、证据和未测项。
```

在离线目录的「制作任务」中选择「交付验收」，可复制任务或下载两个脚本。用 `scene_check.py` 固定前后两版机位，再用 [compare_views.py](plugins/blender-anime/skills/review/scripts/compare_views.py) 将透明 PNG 和可选设定图做成单个离线 HTML。手动对准锚点，切换两版并用 3× 放大镜查看局部。提供新版预览报告时，工具会核对所选 PNG 的 SHA-256。源工程摘要来自报告，需另与实际交付文件比对。见[叠图步骤](plugins/blender-anime/skills/review/references/overlay.md)和[复测报告模板](plugins/blender-anime/skills/review/references/report.md)。

动作、换装和游戏包只按交付范围实测。要求严格验收时，每轮修改后先自查，再由未参与制作的新代理独立复评，修复后重采证据。缺少授权、独立代理、引擎或设备时会标明验证缺口。需用户批准的节点依然保留。

## 示例与依赖

- [发束文件](plugins/blender-anime/skills/hair/assets/strands.blend)展示四个阶段。[裙褶文件](plugins/blender-anime/skills/wardrobe/assets/pleats.blend)可以切换 `Lean` 和 `Lift` 形态键。
- [卡通材质库](plugins/blender-anime/skills/shading/assets/anime-toon.blend)通过 Blender 的「文件 → 追加 → Material」选取 `AN_Study_Toon`。用法见[节点说明](plugins/blender-anime/skills/shading/references/node-library.md)。
- 本地检索和离线叠图脚本使用 Python 3.10+ 标准库。模型生成脚本和 UV 检查脚本在 Blender 中运行。只有独立的 `face_field.py` 需要额外安装 NumPy、Pillow 和 SciPy。
- 插件没有后台服务、安装钩子或外部账号配置。

## 课程参考

查课时用 `$blender-anime:guide 找到火花直播里删除下摆小面和溶解同侧边的片段`。也可以在离线目录切到「课程参考」，搜索 `火花裙褶`、`01 P70` 或带时间的 B 站链接。课中操作、分 P 索引和练习按需查看。

[检索用法和分项索引](plugins/blender-anime/skills/guide/references/lookup.md) · [课程总表](plugins/blender-anime/skills/guide/references/course-map.md) · [火花直播操作表](plugins/blender-anime/skills/wardrobe/references/live.md)

### 来源与覆盖范围

原课程索引独立整理自 [blender_- 的公开投稿](https://space.bilibili.com/543372456/video)，包括[火花直播分享课](https://www.bilibili.com/video/BV1rBWk6SEBx/)。感谢原作者的公开教学。本项目与原作者、Blender 和 OpenAI 无官方合作关系。

截至 2026-12-15，目录收录 30 条投稿、397 个分 P，按重收录关系整理为 206 组，提供 3,177 个可回看的原片位置。每个分 P 都分段抽看了实际画面，关键操作另有加密回看。总片长约 303 小时，含重复收录，未逐秒通看。原片观察、应用建议和自制练习分别列出。视频、字幕、原作者课件与第三方插件均未打包。

三视图技能另列[图文来源与视频定位](plugins/blender-anime/skills/turnaround/references/sources.md)。四节视频仅核对时间轴缩略图预览，定位约有一格误差，未通看全片、听取音频或读取字幕，不另计入上述课程统计。

插件结构与安装方式可参阅 [OpenAI 插件打包指南](https://developers.openai.com/plugins/build/plugins)。

## 从源码仓库打包

在仓库根目录用 Python 3.10+ 运行 `python tools/package.py`，校验技能入口、目录、文件链接和课程索引，在 `dist/` 生成插件 ZIP、独立 HTML 和 SHA256SUMS.txt。修改校脸对照、颈部截面、上肢截面、三视图放置、工程检查或叠图脚本后，用 `python tools/package.py --sync-tools` 同步离线目录中的脚本并重新打包。
