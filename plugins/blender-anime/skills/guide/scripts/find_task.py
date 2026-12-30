"""Find short, source-backed Blender task instructions offline. Python 3.10+."""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[2]

# Match symptoms to fragments of the actual instructions, never to fixed line numbers.
# Each anchor selects one paragraph, in diagnostic order. # selects a section.
NECK_ROUTES = [
    (r"(转头|扭头|低头|抬头|张口|抬肩|形态键|导出|换lod).*(脖子|颈部|颈缝|颈圈|领口).*(裂|缝|错位|断|穿|扯|变形)|"
     r"(脖子|颈部|颈缝|头身接缝).*(转头|扭头|张口|抬肩|形态键|导出|换lod)|转头.*(脖子|颈部)?裂缝",
     "neck:静置合拢", "neck:导出后重开实际交付物"),
    (r"(喉咙|喉部|脖子|颈部|颈圈).*(线痕|一道线|一道印|横线|黑线|白线|黑缝|色差|痕迹|阴影|有条线|有道线)|"
     r"下巴下.*(黑线|斜线|痕迹)", "neck:固定机位、姿势和曝光", "neck:在领口开口内"),
    (r"(脖子|颈部|颈根|颈围|颈侧|颈线|喉部|后颈).*(弧线|曲线|顺滑|平滑|轮廓|内缩|内收|缩进|往里|外鼓|往外|凹|鼓|台阶|粗细|一个粗一个细|一个细一个粗|一粗一细|变细|截面)|"
     r"neckprofile", "neck:沿整段取截面", "neck:修整时固定", "neck:只读截面工具"),
    (r"(脖子|颈部|脖颈).*(太长|过长|显长|长了|太短|显短|太粗|太细|头小|领口|不自然)|"
     r"领口.*(太宽|过宽|贴颈|离脖子|不贴身)|头身比.*(颈部|脖子)",
     "neck:脖子显长时", "neck:锁定已确认的脸", "neck:先在无遮挡状态"),
    (r"接脖子|接颈|换头模|换头后|^换头$|^接头模$|把头接上|头模?.{0,5}接到.{0,4}(身体|身上|躯干)|头模?(和|跟|与|往)身体.*(接|缝|合)|"
     r"(头身|脖子|颈部|颈圈|颈根).*(接合|接上|接缝|缝合|拼接|断口|接不上|对接|断层|裂缝|裂开|焊接|接法|怎么接)|"
     r"(缝合|焊接|拼接|对接).{0,4}(头身|脖子|颈部)|neckseam",
     "neck:先找出真正的断口", "neck:有间隔时", "neck:两圈已重合"),
]

ROUTES = [
    *NECK_ROUTES,
    ("白[模膜].*(光|验收)|多光照|不同灯光.*验收|模型验收|验收模型", "review:每次验收模型都先做白模多光照", "review:每个机位拍四张", "review:同机位并排查看四图"),
    ("(导出|回读|重新导入).*(骨骼|骨架|动作|变形|错位|丢失|异常|不对|验收|回读)", "review:干净环境重新导入"),
    ("眨眼|半闭|闭眼|睑.*(夹|相交|交叉|穿插|重叠)", "turnaround:#眨眼半程", "turnaround:低成本试表情"),
    ("眼.*(回退|复测|回滚)", "turnaround:恢复约束和显示状态"),
    ("(眼线|描边).*歪|虹膜.*(偏移|错位)|眼睛.*贴图.*歪", "turnaround:直接画在脸上"),
    (r"^(?=.*侧面)(?=.*(?:刘海|前发|鬓发|鬓角|侧发|发束|头发))(?=.*眼)(?=.*(?:遮|挡|盖住|看不见|看不到))",
     "hair:#侧面发束挡眼", "hair:只调整挡眼处连续几圈截面"),
    ("(刘海|发际线|鬓角).*眼|眼.*(刘海|发际线|鬓角)", "turnaround:只在恢复发际线"),
    ("眼片.*(浮|飘)|板眼|眼.*侧.*消失", "turnaround:#板眼侧看", "turnaround:虹膜片横移"),
    ("偏视.*穿|虹膜.*睫毛", "turnaround:虹膜片横移"),
    ("(眼球|球眼).*(穿|露|转动)|仰视.*眼白", "turnaround:#球眼仰视"),
    ("远近眼|远眼.*宽|眼尾.*后包", "turnaround:顶看横向包脸"),
    ("眼.*(斜|歪|垂直|角度|倾角|后倒|前倒|后仰|后缩|前倾|后倾)|侧.*眼.*(不对|不合理|奇怪)",
     "turnaround:侧看上下深度", "turnaround:判断哪一端偏离", "turnaround:顶看横向包脸"),
    ("眼.*(排查|定位|视线|跑焦)", "turnaround:暂时关闭让眼睛注视"),
    ("转头.*(不像|走样|塌|变形)|正面像.*转|斜看脸扁",
     "turnaround:已有模型先关掉", "turnaround:斜看脸扁", "character:转一点就塌"),
    ("三视图|正侧.*冲突", "turnaround:明确最新定稿", "turnaround:正交范围"),
    ("脚.*滑|滑步|足底.*漂|(脚|鞋|足).*(着地|落地|接地|穿地|悬浮)", "review:稳定支撑", "review:有接地要求"),
    ("叠图|原画.*验收|对比.*剪影", "review:半透明叠图", "review:稳定锚点", "review:记录姿态"),
    ("脸影|sdf", "shading:头转动时脸影"),
    ("转灯|转光|受光.*异常|灯光.*错", "shading:转灯会移动", "shading:转光时亮面"),
    ("(发(?!现)|刘海|辫|鬓).*(面条|圆管|管子|翻面|扭转|圆柱)", "hair:发片像面条", "hair:圆管或翻面"),
    ("(转头|摆姿|动作|动画).*(发束|头发|刘海)|(头发|发束|刘海).*(转头|摆姿|动作|动画)", "motion:比较静置"),
    (r"^(?=.*(?:马尾|扎点|发根|刘海|发片|发束|挑染))(?=.*(?:露茬|发根截面|露出截面|方头|平切|分裂顶点))",
     "hair:#扎点露茬", "hair:重导后顶点数变化"),
    (r"^(?=.*(?:耳后|耳侧|马尾|发圈|头发|鬓发|发束|侧发|扎点|刘海))(?=.*(?:黑缝|黑线变粗|零切线|切线.*(?:归零|为零|零向量)))",
     "hair:#耳后黑缝", "hair:导入后再查实际顶点缓冲"),
    ("(耳后|耳侧|肩外|鬓发).*(接头|截平|平头|发束断|细弧|细发|提带|斑条)|(头发|发束|鬓发).*(挡耳|露耳|遮住耳朵)", "hair:#耳后接头", "hair:肩外轮廓"),
    ("(发梢|发尾|发丝|发束|头发|后发|刘海).*(折角|折线|棱角|减面|自交|lod|切档)|(减面|lod|切档).*(发梢|发尾|发束|头发|后发|刘海)", "hair:#发尾折角", "hair:整圈取样"),
    ("(发顶|发根|头顶|发旋|发缝).*(暗斑|黑斑|发黑|黑点|法线|漏底)|发尖.*零法线", "hair:#发根暗斑", "hair:平滑代理面", "hair:零法线"),
    ("刘海.*(厚|露额)", "hair:刘海厚或遮眼", "hair:主束形成大面"),
    ("(后发|头发|发束|长发|耳侧|鬓发).*后撩", "hair:耳侧向后撩", "hair:#后发悬空"),
    ("(后发|头发|发束|长发|鬓发).*(悬空|离背|飘起来|贴背|浮空)", "hair:整片后发悬空", "hair:#后发悬空"),
    ("发流(?!程)|发纹|发丝.*(方向|贴图|纹理|uv)|头发.*(uv|发丝纹理|亮带)|跨束高光", "hair:#发流 UV", "hair:沿发流叠加", "hair:控制跨束高光"),
    ("(头发|刘海|后发|发束|发片|假发|发型).*(塑料|一坨|成块|一块块|胶条|油亮|塑胶)", "hair:#先分清塑料感", "hair:黑剪影就像", "hair:纯底色已有"),
    ("(精细|细腻|精致|分层).*(头发|发束|发型|后发|长发|短发)|(头发|发束|发型|后发|长发|短发).*(精细|细腻|精致|分层)", "hair:#分层搭精细头发", "hair:内层托住形体", "hair:辅束拆开重复"),
    ("发根.*(黑|缝)", "hair:发根黑线"),
    ("刘海|发束建模|头发怎么做", "hair:建主束"),
    ("同一笔|画.*(两边|两侧|另一边)|两边.*变色", "uv:关闭笔刷对称", "paint:可撤销的小点"),
    ("展uv|开缝|标缝|uv.*(展开|拉伸|变形)|格子.*(拉长|变形|扭曲|拉伸)|棋盘格",
     "uv:新展开或拉伸", "uv:条带上有规律地拉长"),
    ("(肩甲|护肩|肩饰|肩带|配饰|饰件).*(偏|移|错位|漂|悬空|歪)",
     "wardrobe:标出接触点", "wardrobe:衣服的外包络", "motion:整体漂移"),
    ("裙.*穿|腿.*穿.*裙", "wardrobe:只在动作中穿体", "motion:比较静置", "wardrobe:髋部余量"),
    ("裙.*齿轮|百褶|裙褶", "wardrobe:裙摆像齿轮", "wardrobe:单向褶"),
    ("权重|动作.*拉扯", "motion:比较静置", "motion:修权重"),
    ("(手臂|胳膊|小臂|前臂|上臂|上肢).*截面", "character:截面脚本", "character:射程内无交点", "character:首个表面"),
    ("肩峰|三角肌|肩头.*(扁|塌|体积|不自然)", "character:三角肌包住", "character:肱骨内外上髁"),
    ("手腕|腕部|掌根|手甲.*(贴合|穿插)", "character:腕部从上方", "character:区分原因"),
    ("屈肘|肘部|肘尖|胳膊肘|肘关节|肘弯|肘.*(收窄|塌陷)", "character:肘内侧观察", "character:检查肘内侧环线", "character:区分原因"),
    ("前臂|小臂|旋前|旋后|肱桡肌", "character:肱桡肌从", "character:区分原因"),
    ("^(手臂|上臂|胳膊|上肢)$|(手臂|上臂|胳膊|上肢).*(造型|建模|肌肉|线条|轮廓|面条|软管|直管|圆柱|圆管|收窄|不自然|解剖|变形|太粗|太细)",
     "character:区分原因", "character:侧面分别画上臂", "character:肱桡肌从"),
    ("(口角|嘴).*?(夹|扯|穿|裂|歪|不对称|拉尖)", "turnaround:嘴角夹痕", "turnaround:先区分唇厚"),
    ("(唇|嘴).*(刻|沟|一条线|黑线|过渡)|唇线", "turnaround:侧看唇峰", "turnaround:先区分唇厚"),
    ("嘴唇|唇部|[嘴唇](太|偏|有点)?(厚|薄)|上唇|下唇|唇厚|嘴型|嘴形|嘴巴|口角|闭嘴|张嘴|唇缝|微笑.*嘴", "turnaround:先区分唇厚", "turnaround:嘴角夹痕", "turnaround:侧看唇峰"),
    ("下巴|下颌线|下颌.*(尖|长|窄)|颏底|脸.*(尖|太长)|尖下颌|尖脸", "turnaround:正面沿颊峰", "turnaround:侧面分开判断", "turnaround:用相对形态键"),
    ("循环.*(卡|跳|顿)|首尾.*帧", "motion:修循环"),
    ("绑骨检查|检查绑骨|检查骨架|骨轴|关节翻转|骨骼.*(检查|错位)|漏权|串权|权重.*(异常|检查|丢失)|检查.*权重", "corrections:查骨点与长度", "corrections:查权重"),
    ("gnmbody|gnm素体", "corrections:#GNM Body 四肢对照"),
    ("人体检查|检查人体|肌肉|骨点|素体对比|对比素体|全身比例", "corrections:#同一角色做三次对照", "corrections:#从骨点沿肌腹"),
    ("截面测量|截面积|截面采样", "corrections:径向首交点"),
    ("走跑|跑转走|滑步|滑脚|鞋底.*滑|二次抬脚|步相|外八|脚.*折返", "corrections:#收枪和走跑切换", "corrections:覆盖触发条件"),
    ("握枪|持枪|双持|握把|扳机|手甲|腰甲", "corrections:#双持自动炮示例", "corrections:#贴合与对称"),
    ("全流程|整套检查|复测清单", "corrections:#建立可重复的基准", "corrections:#动作回归矩阵"),
    ("绑骨|绑定骨|骨骼绑定", "motion:建绑定"),
    ("挑染|衣纹|头发.*(手绘|上色)", "paint:挑染在三维"),
    ("画眼|眼睛.*(上色|手绘)|虹膜.*画", "paint:先铺眼白"),
    ("侧面塌|侧脸塌", "character:锁定正面宽度"),
    ("头身比|素体|灰模起形", "character:从零做灰模"),
    ("打孔|开孔|挖孔|布尔差集", "basics:圆孔或凹槽"),
    ("阵列|环形重复", "basics:旋转重复"),
    ("镜像.*(缝|合并)", "basics:镜像中缝"),
    ("接手|已有工程|未保存", "guide:确认当前场景"),
    ("只有.*(设定|立绘|原画)", "guide:只有设定图"),
]


def normalize(value):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", value).casefold())


def passages():
    excluded = {"lessons.md", "course-map.md", "lookup.md", "sources.md"}
    for entry in sorted(ROOT.glob("*/SKILL.md")):
        for path in [entry, *sorted(entry.parent.glob("references/*.md"))]:
            if path.name in excluded:
                continue
            title, fenced = "", False
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            for number, line in enumerate(lines, 1):
                line = line.strip()
                if line.startswith("~~~") or line.startswith("```"):
                    fenced = not fenced
                if fenced:
                    continue
                if line.startswith("#"):
                    title = line.lstrip("# ")
                    continue
                if not title or "find_task.py" in line or "find_lesson.py" in line:
                    continue
                if line.startswith("|") and number < len(lines) and re.match(r"\s*\|\s*:?-+", lines[number]):
                    continue
                line = re.sub(r"\[[^]]*\]\(https?://[^)]+\)", "", line)
                line = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", line)
                line = re.sub(r"^(?:\d+\.|-)\s+", "", line.replace("**", ""))
                line = re.sub(r"[、 ·]{2,}", " ", line.strip("| 、·"))
                if len(line) < 16 or not re.search("[一-龥]", line):
                    continue
                if len(line) > 260:
                    line = line[:259].rsplit("。", 1)[0] + "…"
                yield dict(skill=entry.parent.name, path=path.relative_to(ROOT.parent).as_posix(),
                           line=number, title=title, excerpt=line)


def search(query, limit=3):
    key = normalize(query)
    neck_case = any(re.search(rule[0], key) for rule in NECK_ROUTES)
    for pattern, owner, file, title in [
        ('ue5|虚幻引擎|终末地', 'ue5', 'skills/ue5/SKILL.md', 'UE5 角色着色'),
        ('自动重拓扑|auto_retopo', 'uv', 'library/skills/blender-retopology-uv/GUIDE.md', '重拓扑与 UV'),
        ('网格质检|qa_check|资产质检', 'review', 'library/skills/blender-asset-qa/GUIDE.md', '自动检查网格'),
        ('形态键|shapekeys', 'motion', 'library/skills/blender-facial-shapekeys/GUIDE.md', '表情形态键'),
        ('参考图匹配|轮廓量化', 'turnaround', 'library/skills/references/reference-image-match.md', '参考图匹配'),
    ]:
        if not neck_case and re.search(pattern, query.lower()):
            return [dict(skill=owner,path=file,line=1,title=title,excerpt=title)]
    for pattern, alias in [
        ("眼皮", "眼睑"), ("眼珠", "眼球"), ("流海", "刘海"), ("靴子|鞋子", "鞋靴"),
        ("嘴角", "口角"), ("格纹|方格", "格子"), ("转动灯|旋转灯", "转灯"),
        ("歪掉|倾倒", "歪"), ("侧脸|侧视", "侧面"),
    ]:
        key = re.sub(pattern, alias, key)
    if len(key) < 2:
        return []
    anchors = [anchor for pattern, *targets in ROUTES if re.search(pattern, key)
               for anchor in targets]
    results = []
    seen = set()
    candidates = list(passages())
    for anchor in anchors:
        skill, phrase = anchor.split(":")
        for item in candidates:
            value = item["title"] if phrase.startswith("#") else item["excerpt"]
            if item["skill"] == skill and phrase.lstrip("#") in value and item["excerpt"] not in seen:
                results.append(item)
                seen.add(item["excerpt"])
                break
        if len(results) >= limit:
            break
    if results:
        return results

    # Literal lookup for terms outside the symptom map, e.g. node names or tool labels.
    term = re.sub(r"请问|如何|怎么办|怎么做|怎么|为什么|blender", "", key)
    if len(term) < 2:
        return []
    subjects = set(re.findall(
        r"倒角|法线|阵列|镜像|麻花辫|马尾|发根|发束|眼眶|眼窝|睫毛|下颌|鼻翼|口角|"
        r"眼睑|瞳孔|虹膜|眉毛|头身|颈肩|骨盆|头发|眼睛|袖口|腋下|鞋靴|鞋带|裙摆|"
        r"领口|肩带|蝴蝶结|贴花|挑染|贴图|描边|高光|遮罩|着色器|色阶|关键帧|"
        r"骨架|形态键|重心|根运动|正交|锚点", term))
    matches = []
    for item in candidates:
        body = normalize(item["excerpt"])
        title = normalize(item["title"])
        positions = [body.find(word) for word in subjects | {term} if word in body]
        if positions or term in title:
            rank = (term not in body and term not in title, -len(positions), min(positions, default=len(body)))
            matches.append((rank, item))
    return [item for _, item in sorted(matches, key=lambda pair: pair[0])[:limit]]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="按症状查本地教程操作与来源")
    parser.add_argument("query", nargs="+", help="任务或现象")
    parser.add_argument("--limit", type=int, default=3, help="最多显示几条，默认 3")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit 必须为正整数")
    query = " ".join(args.query)
    results = search(query, args.limit)
    if args.json:
        print(json.dumps(dict(query=query, results=results), ensure_ascii=False))
    elif not results:
        print("未命中本地操作。可缩短为部位或工具名，查原课请用 find_lesson.py。")
    else:
        for item in results:
            print("【{skill}】{title}  {path}:{line}\n{excerpt}".format(**item))


if __name__ == "__main__":
    main()
