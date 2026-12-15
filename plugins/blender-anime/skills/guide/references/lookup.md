# 按症状查操作，按课号找原片

以下命令在插件根目录（含 `plugin.json` 和 `skills/`）用 Python 3.10+ 运行。已知专项可直接打开对应小节。

## 从一句描述找到操作

```sh
python -B -X utf8 skills/guide/scripts/find_task.py "眼睛看起来斜"
python -B -X utf8 skills/guide/scripts/find_task.py "刘海像管子" --limit 1 --json
```

[操作检索](../scripts/find_task.py)默认给出最多 3 条。JSON 的 `query` 保留查询，`results` 每项含专项 `skill`、相对插件根目录的 `path`、从 1 开始的 `line`、标题 `title` 和摘录 `excerpt`。先读最相关段落，核对对象、视角和触发条件。结果为空时仍正常退出，可改用「部位 + 现象」或按[专项表](../SKILL.md)找。检索结果只能提示查哪里，诊断要有实际工程或画面证据。

- **三视图建模**　「眼睛看起来斜」先看[眼面、偏视和眨眼](../../turnaround/references/eyes.md)。正侧眼角高度冲突时查[对齐](../../turnaround/references/alignment.md)与[放图](../../turnaround/references/setup.md)。另见[脸部](../../turnaround/references/face.md)、[身体](../../turnaround/references/body.md)、[练习](../../turnaround/references/practice.md)和[出处](../../turnaround/references/sources.md)。
- **只读验收**　「按定稿检查导出后眼位，先别改」直接进 [review](../../review/SKILL.md)。用[叠图](../../review/references/overlay.md)定位偏差，按交付范围做[实机复测](../../review/references/runtime.md)，用[报告](../../review/references/report.md)列证据与未测项。

## 用动作定位原片

要查原课出处、回看或复现指定课中做法时，用[课程检索](../scripts/find_lesson.py)。输入课号和时间，结果会区分请求位置与最近标注。命中多个版本时按用户给的 BV 和实际分 P 选取。`--group` 合并相近课次，`--json` 供脚本读取，明确要练习时加 `--practice`。

```sh
python -B -X utf8 skills/guide/scripts/find_lesson.py 火花 裙褶
python -B -X utf8 skills/guide/scripts/find_lesson.py 06 1:17:28
python -B -X utf8 skills/guide/scripts/find_lesson.py "01 P70" --limit 1
python -B -X utf8 skills/guide/scripts/find_lesson.py 头发像面条 --group
python -B -X utf8 skills/guide/scripts/find_lesson.py --topic hair 一体化 --limit 4
python -B -X utf8 skills/guide/scripts/find_lesson.py --course BV1vxaV6yEQj SDF
```

按需打开[离线目录](../../../catalog.html)或[课程关系表](course-map.md)。返回最相关的操作点，写清分集、时间、选区和画面变化。遇到没有录制的步骤、自定义快捷键或离请求时间很远的标注，要区分画面事实、等效操作和推测。用户要求确认某段画面时打开对应原片核对。

## 八个原课专项的案例与练习

| 专项 | 案例与详解 | 课中顺序与迁移判断 | 逐 P 位置 | 可选练习 |
| --- | --- | --- | --- | --- |
| 基础与小物 | [道具](../../basics/references/studies.md) | [操作](../../basics/references/methods.md) | [回看](../../basics/references/lessons.md) | [自检](../../basics/references/practice.md) |
| 角色与五官 | [头脸](../../character/references/shape.md) | [操作](../../character/references/methods.md) | [回看](../../character/references/lessons.md) | [自检](../../character/references/practice.md) |
| 发型 | [发束](../../hair/references/hair.md) | [操作](../../hair/references/methods.md) | [回看](../../hair/references/lessons.md) | [自检](../../hair/references/practice.md) |
| 服装 | [火花直播](../../wardrobe/references/live.md) · [九节对照](../../wardrobe/references/tailoring.md) | [操作](../../wardrobe/references/methods.md) | [回看](../../wardrobe/references/lessons.md) | [自检](../../wardrobe/references/practice.md) |
| UV | [接缝](../../uv/references/uv.md) | [操作](../../uv/references/methods.md) | [回看](../../uv/references/lessons.md) | [自检](../../uv/references/practice.md) |
| 手绘 | [三节直播](../../paint/references/painting-cases.md) | [操作](../../paint/references/methods.md) | [回看](../../paint/references/lessons.md) | [自检](../../paint/references/practice.md) |
| 着色 | [渲染](../../shading/references/shading.md) | [操作](../../shading/references/methods.md) | [回看](../../shading/references/lessons.md) | [自检](../../shading/references/practice.md) |
| 绑定动画 | [循环](../../motion/references/motion.md) | [操作](../../motion/references/methods.md) | [回看](../../motion/references/lessons.md) | [自检](../../motion/references/practice.md) |

每个专项的 `methods.md` 将课中操作与应用建议分开。`lessons.md` 保留同题重收录的实际分 P。`practice.md` 是独立改编的练习。用户只要求教学时，按当前进度说明模式、选区、操作、预期变化和纠错方法。
