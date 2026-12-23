# 在 UE 编辑器中只读检查指定角色

用户已指定项目和骨骼网格时，把资产的虚拟路径传给 [inspect_character.py](../scripts/inspect_character.py)。脚本接受一个 /Game 路径。路径中可包含对象名，如 `/Game/Characters/SK_Hero.SK_Hero`。不要传目录、磁盘文件名或通配符。检查脚本不扫描 Content，不设置参数或保存资产。启动编辑器本身可能写入日志与缓存，严格只读项目优先使用现成隔离副本。

## 运行

需要项目可用的 Python Editor Script Plugin。若项目未启用，不要为检查擅自改设置。先确认目标资源存在。编辑器输出日志的控制台可用以下示例，脚本路径替换成实际位置。

```text
py "path/to/scripts/inspect_character.py" /Game/Characters/SK_Hero
```

也可以从 PowerShell 启动已配置的编辑器命令行。以下示例假设当前在技能目录，编辑器可执行文件已在 PATH，项目路径改为本地副本。

```powershell
$scriptFile = (Resolve-Path ./scripts/inspect_character.py).Path
$projectFile = (Resolve-Path ./YourGame.uproject).Path
UnrealEditor-Cmd.exe $projectFile -run=pythonscript "-script=`"$scriptFile`" /Game/Characters/SK_Hero" -unattended -nosplash -NullRHI -stdout
```

若想核对基础材质使用的纹理，且环境具备渲染能力，可把 `-NullRHI` 替换成 `-AllowCommandletRendering -RenderOffscreen`，其余参数相同。UE5.7 隔离工程测试中，前者的使用纹理列表为空，后者才返回贴图。此差异取决于材质、平台和着色器状态。

## 读结果

过滤日志中的 `UE5_ANIME `，其后每行是一个 JSON 对象。确认首条 mesh 目标正确且末条 end 存在。无结束标记时仅按部分结果处理，先查 Python 错误。

| 记录 | 能证明什么 |
|---|---|
| slot / overlay / material | 骨骼网格默认槽、叠加材质和直接材质父链。重复材质按虚拟路径去重。 |
| render | 基础材质的混合模式、着色模型和双面设置。实例的基础属性覆盖、Substrate 等可能改变最终表现。 |
| override | 当前实例直接保存的标量、向量、纹理覆盖。逐层比较同名参数时也检查 association 与 index。 |
| global_texture | 编辑器 API 按名称读取的全局纹理参数值，实例可继承自父级。 |
| base_used | 编辑器报告的基础材质使用纹理。当前质量等级、着色器可用性或无渲染模式会影响结果。父级用过的图不一定仍由实例使用。 |
| base_unconfirmed / package_refs | 使用纹理查询为空或失败时，只从该基础材质包的直接依赖中查常见纹理。最多看 64 个包，每包前 8 项，报告至多 32 张图。这些可能是未使用的引用。 |
| texture | 图的 sRGB 与压缩设置。hint 只提示复核采样和通道布局，命名无法证明贴图内容。 |
| unavailable / end | 不可用查询和截断提示。空值或空数组不等于确认未用贴图。 |

最多列 64 个槽、每条父链 12 层、每层每类 24 个覆盖和 24 个全局纹理参数、每个基础材质 32 张使用纹理。累计 220 条内容后只发结束标记。未覆盖静态开关、所有分层参数、蓝图运行时材质替换、动态实例和每帧实际采样。还需核对场景组件的槽覆盖、运行时绑定与目标 LOD。涉及隐私时仅回报相关条目，避免贴出整份编辑器日志。

## UE 5.7.4 的参数回读

检查其他脚本改过的实例时，注意本机 UE 5.7.4 的 MaterialEditingLibrary.cpp 中，标量、向量和纹理三种实例参数设置函数即便已执行赋值，也可能返回 false。用对应的 getter 核对实际值，必要时重开资产再查是否保存。该现象限于核对过的实现，其他版本以对应源码与实测为准。检查脚本本身只读。
