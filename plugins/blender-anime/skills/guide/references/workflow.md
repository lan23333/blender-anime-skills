# 接手工程、修改副本和复验

**适用范围**　用户要求实际制作、修改或检查工程。只需要解释某个操作时直接回答。下列命令中的相对路径以 `skills/guide` 为起点，输入和输出可换成绝对路径。使用本机可用的 Blender 可执行文件，参数顺序保持不变。

## 先确认要改的版本

- 有可操作的 Blender 会话时检查当前文件和未保存改动。后台进程只能读磁盘版本，不能代表未保存的场景。若只允许检查，不写回工程。
- 有磁盘文件时先列当前场景的对象、父级、共享数据、形态键、修改器、活动 UV、渲染 UV、材质和图像状态。优先缩小到要改的对象和依赖它的部件。
- 新建时用空场景或单独后台进程。先按目标尺寸、主视角和交付用途建立尺度。保留参考图和需要继续调节的中间结构。

```sh
blender --background --factory-startup --disable-autoexec "source.blend" --python-exit-code 1 --python scripts/scene_check.py -- --out inventory.json
```

[scene_check.py](../scripts/scene_check.py) 只读源文件。没有 `--out` 时向终端打印 JSON。脚本只检查当前场景，网格计数基于原始数据。材质扫描包含组内和未连接的图像节点。`missing` 表示普通外部文件找不到，其他序列、UDIM、未保存图像等需单独确认。`data_shared` 只反映对象数据的使用者数。即使两条路径各有自己的数据，仍可能共用截面。检查 `profile_users`，它会列出文件中使用该截面的传统曲线。可见性还受集合、驱动、视图层和渲染环境影响。

## 模型验收固定机位拍白模

每次模型验收都加 `--clay`。在独立进程用 Cycles、中性哑光白材质和固定环境补光，按[白模采图与判读](../../review/references/overlay.md)逐机位看四种光照。省略此参数只出快速工作台预览，适合取景。采图命令从 guide 目录运行。

每个视角按同一画幅输出四张透明 PNG。以正面为例，`front.png` 是正面柔光，`front-left.png`、`front-right.png` 和 `front-high.png` 分别是画面左光、右光和顶光。报告内的 `artifacts.clay` 记录灯光相对相机的方位角、仰角和角直径（度）。保留报告给叠图工具核对。

按模型正面方向指定 `--front-axis=+X` 等，默认朝 −Y。需要特写时另拍一组，用 `--detail X Y Z SPAN` 指定世界坐标中心及正交画幅宽度，均以 Blender 单位计。复测只用 `--match` 复用基准取景和朝向。局部图预期会裁去外部轮廓，需另查全景。若关键细节被遮住，补对侧或改用手动正交机位拍同一套四光。

输入想同框的精确对象名，重复使用 `--object`。例如比较衣壳与身体要把两者一起列出。`--frame` 可用于复测指定姿势。每次使用新的报告文件和预览目录。下面用随附工程演示基准命令，实际修改时将路径与对象名换成用户资产。

```sh
blender --background --factory-startup --disable-autoexec "../wardrobe/assets/pleats.blend" --python-exit-code 1 --python scripts/scene_check.py -- --object "03 · 同向折叠与上提" --out before.json --preview-dir before --clay --views front side quarter back bottom
```

## 修改时留住原件

使用现有 Blender 工具或编写本次任务专用的 bpy 脚本，按对象名和类型限定目标。没有匹配项时检查场景，不回退到批量选择。对单件形变先查数据是否共享。要局部处理时按需复制网格、曲线、材质、节点组、动作或图像。确认关联库、形态键和骨架依赖后再改变拓扑。按对象数据直接操作时，注意局部坐标与世界坐标的差别。

保存新工程时选择未占用的输出路径。将相对路径映射到新位置，必要时同步保存或打包贴图。以下片段放在完成具体修改和检查之后，`target` 为任务指定的新文件路径。

```python
from pathlib import Path
import bpy

out = Path(target).resolve()
if out.suffix.lower() != ".blend" or out.exists():
    raise ValueError("Choose a new .blend path")
result = bpy.ops.wm.save_as_mainfile(filepath=str(out), relative_remap=True)
if "FINISHED" not in result or not out.is_file():
    raise RuntimeError("Could not save the edited scene")
```

## 重新打开副本

```sh
blender --background --factory-startup --disable-autoexec "edited.blend" --python-exit-code 1 --python scripts/scene_check.py -- --object "03 · 同向折叠与上提" --match before.json --out after.json --preview-dir after --clay --views front side quarter back bottom
```

- `--match` 复用基准中心和正交范围。两次用相同的对象、姿势、视角及分辨率。默认每张 640 像素，可用 `--size` 调整。`bounds_inside` 为 false 表示外包围盒超出画幅，检查实际轮廓，必要时另出自动取景图。
- 视角依据世界轴，front 从 −Y 看向原点方向，side 从 +X 看，另有 quarter、top、bottom、back。预览按当前视图层的求值结果生成临时网格，只支持有面的网格、传统曲线、文本和曲面，不还原实例、毛发系统或材质。仅点名的对象会入镜，包括显式点名的隐藏部件。
- 新版预览报告在 `artifacts.source_sha256` 记录磁盘工程摘要，在 `artifacts.previews_sha256` 按视角记录图片摘要。核对当前文件与报告是否匹配，外部依赖另查。用[离线叠图](../../review/references/overlay.md)对照定稿时，旧报告仍可用，但无法凭旧报告确认图片来源。
- 输出只是核查依据。打开图片实际看遮挡、轮廓和原故障，检查其他部件未意外变化。材质和透明度用目标引擎渲染，动作按目标帧率连续播放。依赖自定义驱动、外部资源或插件时，注明后台缺失条件对结果的影响。
