"""从本地课件检索 UE5 角色着色分集和附近的回看时间。Python 3.10+，无需联网。"""
import argparse
from pathlib import Path
import re
from urllib.parse import parse_qs, urlparse

REFS = Path(__file__).resolve().parents[1] / "references"
BASE = "https://www.bilibili.com/video/BV17fBFB4EFX/"

# 这些是检索别名和项目自拟的任务，不代表视频包含每个节点或结论。
TASKS = [
    ("起步 入门 基线 相机 FOV 曝光", "为我的原创角色列一份拍摄基准图的清单，说明应锁定哪些相机、灯光和后处理参数。"),
    ("拆解 分层 参考图 还原", "把参考图拆成底色、明暗、反射和线条四层，列出每层可单独验证的一项猜想。"),
    ("通道不明 打包贴图 贴图拆分 RGBA sRGB TextureSample StaticComponentMaskParameter", "先只读核对贴图导入设置，再设计逐通道灰阶和常量替换测试，标出仍无法确认的通道。"),
    ("皮肤发灰 皮肤发黑 亮边过曝 Fresnel VertexNormalWS PixelNormalWS DotProduct Lerp", "皮肤亮边冲淡了裙下阴影。请画出角度遮罩和 AO 的两种混合顺序，说明怎么用手臂做对照。"),
    ("材质分区 皮革 皮肤和黑衣一样亮 金属度 Metallic", "衣服和皮肤一样亮。先读材质槽和分区遮罩，说明怎么隔离布、皮革与金属。"),
    ("褶皱丢失 衣服发黑 法线贴图 NormalMap AppendVector", "衣服褶皱消失了。请检查法线 RG 的解码与 Z 分量重建，设计平法线和纯白 AO 两组对照。"),
    ("布料像塑料 金属发黑 反射 Roughness TransformVector", "布料像塑料。请分别检查粗糙度、GGX 和 Matcap，给出转灯与转镜头两种验证方法。"),
    ("脸部阴影反向 脸部光照 鼻影翻转 转头跳变 SDF VertexColor 腮红", "转头后鼻影翻转。请区分贴图、头部坐标与光向的问题，单独标明超出课程画面范围的方案。"),
    ("发根 发色 头发体积 头发扁平 法线混合 Normalize CrossProduct", "头发缺少整体明暗。请说明怎样分开查看基础法线和 Matcap 法线，并保留发根渐变。"),
    ("头发补光 点光源 MPC CollectionParameter AbsoluteWorldPosition", "头发局部补光不跟角色移动。请检查定位物、世界坐标和参数更新时间，说明多人同框怎样避免串色。"),
    ("高光碎 碎高光 高光破碎 高光太碎 头发高光碎 亮带断裂 发丝 发束 各向异性 Kajiya Kay Power", "头发高光散成碎点。请按发流、位移遮罩和视角逐项排查，给出连贯亮带的接线与转镜头验收方法。"),
    ("眼球 眼睛扁平 眼球视差 POM 虹膜凹陷", "虹膜侧看越过眼睑。请从高度为零开始，逐项检查视差方向、通道和边界。"),
    ("刘海遮眼 刘海遮眉 眉毛被挡 眉毛透发 眉睫 透眉 穿帮 WPO WorldPositionOffset CameraPositionWS", "刘海遮住眉眼。请区分眉片位移和局部透发，说明如何保留深度测试并检查侧脸穿帮。"),
    ("刘海遮眼 刘海投影 发影 额头过黑 阴影叠黑 SceneColor SceneDepth HSV", "刘海下的额头过黑。请区分阴影覆盖和距离淡出，列出检查双重压暗与半透明排序的步骤。"),
    ("边光忽宽忽窄 边光不等宽 边缘光 轮廓光 漏光 RimLight SceneTexture ScreenPosition CustomDepth", "边光忽宽忽窄。请画出深度邻域采样链，说明怎么在固定分辨率下量近远景的像素宽度。"),
    ("描边太粗 描边透墙 描边闪烁 描边抖动 远景闪烁 外轮廓 轮廓线闪烁 描边断裂 断线 外扩 眼眶一圈黑 眼眶发黑 眼睛一圈黑 眼睛有黑边 黑线 内线 Outline WPO WorldPositionOffset", "描边太粗且远景闪烁。请区分法线外扩与屏幕空间描边，说明如何验证线宽、闭合和前景遮挡。"),
]


def seconds(clock):
    minutes, secs = map(int, clock.split(":"))
    if secs >= 60:
        raise ValueError(f"无效时间 {clock}")
    return 60 * minutes + secs


def read_index():
    rows = []
    for line in (REFS / "course.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| [P"):
            _, part, title, duration, goal, _ = map(str.strip, line.split("|"))
            p = len(rows) + 1
            url = BASE + f"?p={p}"
            if part != f"[P{p}]({url})" or not title or not goal or not seconds(duration):
                raise ValueError(f"分集索引有误 {line}")
            keys, task = TASKS[p-1]
            rows.append(dict(p=p, url=url, title=title, duration=duration, goal=goal,
                             keys=keys, task=task, clips=[], practice=""))
    if len(rows) != len(TASKS):
        raise ValueError("课程表不完整")
    row = None
    for line in (REFS / "lessons.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## P"):
            _, part, title = line.split(maxsplit=2)
            row = rows[int(part[1:])-1]
            if title != row["title"] or row["clips"] or part != f"P{row['p']}":
                raise ValueError(f"分集标题有误 {line}")
        elif line.startswith("- ["):
            m = re.fullmatch(r"- \[(\d\d:\d\d)\]\(([^)]+)\)\s+(.+)", line)
            if row is None or not m:
                raise ValueError(line)
            clock, url, note = m.groups()
            t = seconds(clock)
            clips = row["clips"]
            if (url != row["url"] + f"&t={t}" or t >= seconds(row["duration"])
                    or (clips and t <= clips[-1]["t"])):
                raise ValueError(f"时间或链接有误 {line}")
            clips.append(dict(clock=clock, t=t, url=url, note=note))
        elif line.startswith("**迁移练习**"):
            row["practice"] = line.removeprefix("**迁移练习**").strip()
    for row in rows:
        if not row["practice"] or not row["clips"]:
            raise ValueError(f"P{row['p']} 缺少练习或时间点")
    return rows


def parse_query(query):
    query = query.strip()
    if "://" in query:
        url = urlparse(query)
        if (url.hostname not in ("www.bilibili.com", "m.bilibili.com", "bilibili.com")
                or url.path.rstrip("/") != urlparse(BASE).path.rstrip("/")):
            raise ValueError("请使用本课程的完整 B 站链接")
        params = parse_qs(url.query)
        if len(params.get("p", [])) > 1 or len(params.get("t", [])) > 1:
            raise ValueError("单个链接只能指定一集和一个时间")
        return {int(params.get("p", ["1"])[0])}, int(params.get("t", ["0"])[0]), []
    parts = set()
    t = None
    terms = []
    for token in query.lower().split():
        if re.fullmatch(r"p?\d+", token):
            parts.add(int(token.lstrip("p")))
        elif re.fullmatch(r"\d+:\d\d", token):
            if t is not None:
                raise ValueError("一次只能指定一个时间")
            t = seconds(token)
        else:
            terms.append(token)
    if t is not None and not parts:
        raise ValueError("请指定分集，例如 P14 15:04")
    if t is not None and len(parts) > 1:
        raise ValueError("带时间时只能指定一集，请分开查询")
    return parts, t, terms


def find(rows, query):
    parts, t, terms = parse_query(query)
    if any(not 1 <= p <= len(rows) for p in parts):
        raise ValueError("分集范围为 P1 至 P16")
    for row in rows:
        if parts and row["p"] not in parts:
            continue
        clips = row["clips"]
        fields = [row[k] for k in ("title", "keys", "task", "goal", "practice")]
        haystack = "".join(" ".join(fields + [c["note"] for c in clips]).lower().split())
        if not all(term in haystack for term in terms):
            continue
        if t is not None:
            if not 0 <= t <= seconds(row["duration"]):
                raise ValueError("时间超出本集时长")
            clips = [min(clips, key=lambda c: abs(c["t"]-t))]
        yield {**row, "clips": clips}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help='例：高光碎、SceneDepth、P15 P16、P14 15:04 或带时间的完整链接')
    args = parser.parse_args()
    try:
        matches = list(find(read_index(), " ".join(args.query)))
    except ValueError as error:
        parser.error(str(error))
    if not matches:
        parser.exit(1, "未找到匹配项。可用空格拆词（如 描边 闪烁），或尝试节点名和分集号。\n")
    for match in matches:
        print(f"P{match['p']} {match['title']}  {match['duration']}  {match['url']}")
        if args.query:
            for clip in match["clips"]:
                print(f"  {clip['clock']} {clip['note']} {clip['url']}")
            print("  迁移练习", match["practice"])
