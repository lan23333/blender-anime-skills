# 原课、案例和练习

只有需要出处、教学、回看或特定课中做法时才进入这里。制作任务已明确时，按相关专项修改工程。参考示例的形状、参数和文件名要按当前项目调整。

## 用动作定位原片

在 `skills/guide` 下用 Python 3.10+ 运行[本地检索](../scripts/find_lesson.py)。输入课号和时间，结果会区分请求位置与最近标注。命中多个版本时按用户给的 BV 和实际分 P 选取。`--group` 合并相近课次，`--json` 供脚本读取，明确要练习时加 `--practice`。

```sh
python scripts/find_lesson.py 火花 裙褶
python scripts/find_lesson.py 06 1:17:28
python scripts/find_lesson.py "01 P70" --limit 1
python scripts/find_lesson.py 头发像面条 --group
python scripts/find_lesson.py --topic hair 一体化 --limit 4
python scripts/find_lesson.py --course BV1vxaV6yEQj SDF
```

按需打开[离线目录](../../../catalog.html)或[课程关系表](course-map.md)。返回最相关的操作点，写清分集、时间、选区和画面变化。遇到没有录制的步骤、自定义快捷键或离请求时间很远的标注，要区分画面事实、等效操作和推测。用户要求确认某段画面时打开对应原片核对。

## 按专项查证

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
