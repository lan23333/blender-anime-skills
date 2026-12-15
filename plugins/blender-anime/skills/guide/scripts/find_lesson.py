"""Search the installed specialist lesson tables and their action links. Python 3.10+."""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
TOPICS = {"basics":"基础与小物","character":"角色与五官","hair":"发型建模","wardrobe":"服装与配饰",
          "uv":"UV 展开","paint":"手绘贴图","shading":"卡通渲染","motion":"绑定与动画"}
SYNONYMS = [
    ["花火","火花"], ["刘海","流海"], ["裙褶","百褶","褶谷","裙折","褶裙","褶子","裙摆褶","百褶裙","百折裙","裙子褶皱","裙子褶子","裙摆褶皱","单向褶","同向褶"],
    ["头发","发型"], ["马尾","双马尾","扎发"], ["麻花辫","发辫","编辫","辫子","编辫子","直辫","短辫"],
    ["衣服","服装","衣片","衣身","衣壳","做衣服"], ["裤子","短裤","裤口","裤腰"], ["修脸","捏脸","脸型","脸模调整","下巴","下颌"], ["发束一体化","头发一体化","发片一体化","发型一体化","一体化","合并发束"], ["描边太粗","眼周线太重","眼线太粗","眼周去重复线","减局部描边","眼周局部去线"], ["鞋子","靴子","鞋靴","鞋头","靴口"],
    ["脸部","头脸","面部","脸模"], ["眼眶","眼窝"], ["眼睛","双眼"],
    ["素体","裸模","底模"], ["镜像","对称"], ["棋盘格","格子"], ["切缝","标缝","缝合边"], ["展uv","展开","拆分摆放"],
    ["bp","bodypaint","bodypaint3d"], ["手绘","贴图绘制","绘制","上色"],
    ["sdf","脸影","阈值","脸部阴影"], ["描边","轮廓线","外轮廓"], ["matcap","金属"],
    ["ao","环境遮蔽","闭塞"], ["绑定","骨架","绑骨","骨骼"], ["关键帧","打帧","插帧"], ["摇摆","摆动","左右摆"],
    ["布偶","兔子","兔子布偶","玩偶","小兔子"],["结心","结芯"], ["蝴蝶结","领结","腰结","袖结"], ["眼眶选边","沿眼眶选边","眼眶选环线"],
    ["开孔","挖孔","打孔","切孔","布尔","差集"], ["相机","摄像机","摄影机"], ["转网格","转成网格","曲转网"], ["打灯","布光","灯光"],
    ["点心","猫猫糕"], ["立绘","原画","参考图"], ["渲染","着色"], ["出图","输出","分辨率","保存渲染","结果"], ["新手","入门","基础","零基础","不会建模","新手入门","零基础入门"]
]
# Route common symptoms to concrete operations visible in the lessons.
EXPAND = {"一边画两边都有":["布偶双颊同时出现黑块","布偶双颊出现对称笔迹","头发的不对称","镜像后重叠"],"两边一起变色":["布偶双颊同时出现黑块","布偶双颊出现对称笔迹","头发的不对称","镜像后重叠"],
          "画一边两边都有":["布偶双颊同时出现黑块","布偶双颊出现对称笔迹","头发的不对称","镜像后重叠"],"画一边另一边也变色":["布偶双颊同时出现黑块","布偶双颊出现对称笔迹","头发的不对称","镜像后重叠"],"布偶脸":["布偶双颊同时出现黑块","布偶黑白半脸"],
          "棋盘格太大":["提高格子密度","按uv接棋盘格"],"uv黏在一起":["发壳漏缝","定位异常的岛","重选接缝"],
          "开孔":["试单坑","成组差集","圆口差集","圆孔","孔边"],"麻花辫":["直辫","源辫","短辫","曲线变形轴","辫子移到曲线"],
          "白发画脏了":["正面看刘海灰度","鬓发的内侧窄影","缩远看发量"],"挑染画到另一边":["头发的不对称","红白交替","从侧面核对挑染"],
          "眼周线太重":["眼周去重复线","减局部描边","眼周描边","眼周局部去线","用uv限选眼白","眼眶选边"],"眼线太粗":["眼周去重复线","减局部描边","眼周局部去线","眼眶选边"],
          "头发像面条":["收平截面","压扁截面","截面扭转"],"发束翻转":["截面扭转","侧看发束倾角"],
          "发根黑缝":["根部对点补面","发根接缝","沿发束查夹缝"],"眼睛突出":["眼片前后关系","深度与角度","侧看眼片"],
          "袖子穿模":["腋下看空隙","袖口放量","袖子内侧"],"裙子像齿轮":["裙褶谷底内压","裙褶统一倒向","统一选侧"],
          "贴图串色":["棋盘格","局部松弛","核对UV层名"],"镜像画反":["镜像后重叠","头发的不对称"],
          "脸影反了":["反向采样","左右采样","灯光方向"],"循环卡顿":["首尾回收","修一帧之差","播放查硬点"],
          "自动权重不对":["判断自动结果","权重平滑过渡","权重投射范围"],"头发":["发束","刘海","发片","发辫","马尾","鬓发"],"发型":["发束","发片","刘海","发辫","马尾"],
          "uv":["拆分摆放","标缝","切缝","展开","棋盘格"],"动画":["绑定","摇摆","骨架","循环播放","关键帧","动作起点","音效"],
          "眼睛":["瞳孔","眼片","眼睑","眼白","眼眶","虹膜","睫毛"],"裙褶":["裙壳","压褶","折层","折叠","百折裙"],
          "权重":["权重绘制","渐变组","减权"],"渲染":["出图","视图变换","明暗","光照"],"鞋带":["系带","鞋舌"],
          "自动权重":["建立绑定","判断自动结果","权重投射范围","权重平滑过渡"],
          "头发高光":["亮条边界","高光着色","掠射衰减","发丝白条","白发高光形"],
          "发束一体化":["发根接缝","沿发束查夹缝","分开内外壁","对点与溶并"],
          "头发一体化":["发根接缝","沿发束查夹缝","分开内外壁","对点与溶并"],
          "挑染":["局部挑染","红白交替","红线定边"],"上色":["内层平铺底色","内侧窄影","平铺图","涂底色","固有色","铺色"],
          "刘海":["额前主束","眉上发尖","中央发片"],"零基础":["方块切换模式","缩放视图找目标","半透明与预览","视图叠加","轴向缩放"],
          "修脸":["下颌限制衰减","下巴侧线","鼻唇侧弧","颈侧","眼窝内收"]}
# A role followed immediately by an operation is a normal Chinese lookup.
SUBJECTS=("火花直播","火花","花火","菲比","安魂曲","管理员","doro","流萤","爻光","叶瞬光","爱莲","符玄",
          "鲸鱼娘","林珑","小猪妖","塔菲","可琳","猫猫糕","海藻偷偷","fm2")
PHRASES={"头发上色":["头发","上色"],"头发绘制":["头发","绘制"],"裙褶上色":["裙褶","上色"],
         "裙褶绘制":["裙褶","绘制"],"眼睛上色":["眼睛","上色"],"手绘眼睛":["手绘","眼睛"],
         "布偶上色":["布偶","上色"],"兔子布偶上色":["布偶","上色"],"布偶眼睛":["布偶","眼睛"],"白发挑染":["白发","挑染"],"头发建模":["发型建模"],"衣服建模":["服装与配饰"],
         "建模教程":[],"教程":[],"建模":[]}
def split_query(word):
    if word in SUBJECTS:return [word]
    for subject in SUBJECTS:
        if word.startswith(subject) and len(word)>len(subject):
            obj=word[len(subject):].removeprefix("的")
            for prefix in ("怎么制作","怎么建模","怎么做","如何做","如何制作","怎么画","如何画"):
                if obj.startswith(prefix):
                    obj=obj[len(prefix):]
                    break
            for suffix in ("怎么制作","怎么建模","怎么做","如何做","怎么画","教程"):
                if obj.endswith(suffix):
                    obj=obj[:-len(suffix)]
                    break
            return [subject]+(PHRASES.get(obj,[obj]) if obj else [])
    return PHRASES.get(word) or [word]
LINK = re.compile(r"\[([^\]]+)\]\((https://www.bilibili.com/video/(BV\w+)/\?p=(\d+)(?:&t=(\d+))?)\)")
LABEL = re.compile(r"\s+(?:P\d+\s+)?\d{1,3}:\d\d(?::\d\d)?$|\s+P\d+$")


def norm(s):
    return "".join(unicodedata.normalize("NFKC",s).lower().split())


def similar(term):
    return next((group for group in SYNONYMS if term in group), [term])+EXPAND.get(term,[])


def read_index(root=ROOT):
    lookup = {}
    guides = []
    exercises = {}
    methods = {}
    for topic in TOPICS:
        folder = root/topic/"references"
        table = folder/"lessons.md"
        if not table.is_file():
            continue
        for line in table.read_text(encoding="utf-8").splitlines():
            if not line.startswith("| ["):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) != 6:
                raise ValueError("Unexpected table entry: "+line)
            ref,title,duration,note,samples,group=cells
            key,url,bv,page,_ = LINK.fullmatch(ref).groups()
            course=int(key.split()[0])
            lookup[bv,int(page)] = dict(id=key,bv=bv,course=course,page=int(page),topic=topic,
                title=title,duration=duration,note=note,group=group if group!="—" else key,url=url,
                samples=[dict(time=m[0].rsplit(" ",1)[-1],label=m[0].rsplit(" ",1)[0],
                              seconds=int(m[4] or 0),url=m[1],featured=("**["+m[0]+"](" in samples))
                         for m in LINK.findall(samples)],steps=[])
        plan=folder/"methods.md"
        if plan.is_file():
            for line in plan.read_text(encoding="utf-8").splitlines():
                if not line.startswith("| ["):continue
                refs,steps,decision=[c.strip() for c in line.strip("|").split("|")]
                primary=LINK.findall(refs)[0][0]
                methods[primary]=dict(sequence=steps,decision=decision)
        practice=folder/"practice.md"
        if practice.is_file():
            for line in practice.read_text(encoding="utf-8").splitlines():
                if not line.startswith("| ["):continue
                refs,title,action,check=[c.strip() for c in line.strip("|").split("|")]
                primary=LINK.findall(refs)[0][0]
                exercises[primary]=dict(action=action,check=check)
        guides.extend(f for f in sorted(folder.glob("*.md")) if f.name not in ("lessons.md","practice.md"))
    for path in guides:
        heading=""
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                heading=line.lstrip("# ")
            for label,url,bv,p,t in LINK.findall(line):
                row=lookup.get((bv,int(p)))
                if row is None or not t:
                    continue
                if all(x["url"]!=url for x in row["steps"]):
                    row["steps"].append(dict(label=LABEL.sub("",label),heading=heading,
                                             seconds=int(t),url=url))
    for row in lookup.values():
        row["steps"].sort(key=lambda x:x["seconds"])
        row["method"]=methods.get(row["group"],{"sequence":"","decision":""})
        row["practice"]=exercises.get(row["group"],{"action":"","check":""})
    return sorted(lookup.values(),key=lambda r:(r["course"],r["page"]))


def to_seconds(text):
    total=0
    for n in text.split(":"):
        total=60*total+int(n)
    return total


def with_time(words):
    """Keep the requested seek position separate from the nearest observed action."""
    clean=[]
    seek=None
    for text in words:
        for item in text.split():
            word=norm(item)
            if re.fullmatch(r"(?:[0-9]{1,3}:[0-5][0-9]|[0-9]{1,2}:[0-5][0-9]:[0-5][0-9])",word):
                seek=to_seconds(word)
                continue
            if re.match(r"(?:https?://)?(?:(?:www\.|m\.)?bilibili\.com/video/bv[a-z0-9]{10}|bili2233\.cn/vovn96h)/?[?#]",word):
                ts=re.search(r"[?&#]t=([0-9]{1,8})(?:\.[0-9]+)?(?:[&#]|$)",word)
                if ts:
                    seek=int(ts[1])
                    if not re.search(r"[?&]p=[0-9]+(?:[&#]|$)",word):
                        clean.append("p1")
            clean.append(item)
    return terms_for(clean),seek


def terms_for(words):
    terms=[]
    if any(re.search(r"(?:^|//)bili2233\.cn/vovn96h(?:[/?#\s]|$)",t,re.I) for t in words):
        return ["bv1rbwk6sebx"]
    for text in words:
        for item in text.split():
            word=norm(item)
            link=re.fullmatch(r"(?:https?://)?(?:www\.|m\.)?bilibili\.com/video/(bv[a-z0-9]{10})/?(?:[?#].*)?",word)
            if link:
                terms.append(link[1])
                page=re.search(r"[?&]p=(\d+)(?:[&#]|$)",word)
                if page:terms.append("p"+page[1])
                continue
            combined=re.fullmatch(r"(\d{1,2}|bv[a-z0-9]{10})p(\d{1,3})",word)
            if combined:
                terms.extend([combined[1],"p"+combined[2]])
            else:
                terms.extend(split_query(word))
    return terms


def match(row,terms):
    primary=norm(row["title"]+" "+row["id"])
    extra=norm(row["note"]+TOPICS[row["topic"]])
    how=norm(row["method"]["sequence"]+row["method"]["decision"])
    if not terms:return 0,row["steps"]
    subject=norm(row["title"].split(" · ")[0])
    steps=row["steps"]+row["samples"]
    labels=[norm(x["label"]) for x in steps]
    weights=[0]*len(labels)
    score=0
    for word in terms:
        if re.fullmatch(r"p\d{1,3}",word):
            if int(word[1:])!=row["page"]:return None
            score+=10
            continue
        if re.fullmatch(r"\d{1,2}",word):
            if int(word)!=row["course"]:return None
            score+=10
            continue
        variants=similar(word)
        part=0
        for j,label in enumerate(labels):
            strength=9 if word in label else 6 if any(v in label for v in variants) else 0
            if strength==0 and any(v in norm(steps[j].get("heading","")) for v in variants):
                strength=2
            part=max(part,strength)
            weights[j]+=strength
        if word in primary or word==norm(row["bv"]):part=max(part,10)
        elif word in extra:part=max(part,5)
        elif any(v in primary or v in extra for v in variants):part=max(part,3)
        if not part and any(v in how for v in variants):part=2
        if not part:return None
        score+=part+int(any(word in label for label in labels) and word in primary)
        if subject.startswith(word) and word in SUBJECTS:score+=1
    order=sorted(range(len(labels)),key=lambda j:-weights[j])
    chosen={}
    for j in order:
        if weights[j]:chosen.setdefault(steps[j]["url"],steps[j])
    return score,list(chosen.values())


def find(rows,words,topic=None,course=None,page=None,grouped=False):
    terms,seek=with_time(words)
    found=[]
    outside=[]
    for row in rows:
        if topic and topic!=row["topic"]:continue
        if page and page!=row["page"]:continue
        if course and str(course).lstrip("0")!=str(row["course"]) and norm(str(course))!=norm(row["bv"]):continue
        result=match(row,terms)
        if result is None:continue
        score,actions=result
        if seek is not None:
            if seek>=to_seconds(row["duration"]):
                outside.append(dict(row,score=score,matches=[],invalid_time=seek))
                continue
            pool=actions if terms and actions else row["steps"]+row["samples"]
            nearest=min(pool,key=lambda x:(abs(x["seconds"]-seek),x["seconds"]))
            seek_url=row["url"]+("&t="+str(seek) if seek else "")
            found.append(dict(row,score=score,matches=[nearest],seek=seek,seek_url=seek_url,
                              gap=abs(nearest["seconds"]-seek)))
        else:
            found.append(dict(row,score=score,matches=actions))
    if not found and len(outside)==1:found=outside
    found.sort(key=lambda r:(-r["score"],r.get("gap",0),-(len(r["matches"]) if terms else 0),r["course"],r["page"]))
    if not grouped:return found
    filtered={}
    for row in found:
        filtered.setdefault(row["group"],row)
    return list(filtered.values())


def clock(sec):
    return (f"{sec//3600}:" if sec>=3600 else "")+f"{sec//60%60:02}:{sec%60:02}"


def main():
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser=argparse.ArgumentParser(description="检索八个专题里实际观察过的操作和分 P。空格分开的词需同时命中。可输入 01 P5、06 1:17:28、BV 号或带 t 参数的 B 站视频网址。")
    parser.add_argument("keywords",nargs="*")
    parser.add_argument("--topic",help="专题英文键或中文名，例如 hair、发型建模")
    parser.add_argument("--course",help="目录序号 1 至 30，或 BV 号")
    parser.add_argument("--page",type=int,help="B 站分 P，正整数")
    parser.add_argument("--limit",type=int,default=8,help="最多返回几条分 P，0 显示全部")
    parser.add_argument("--group",action="store_true",help="同题重收录只列最相关的一条")
    parser.add_argument("--practice",action="store_true",help="额外展示改编练习与自检")
    parser.add_argument("--json",action="store_true",help="输出 UTF-8 JSON")
    args=parser.parse_args()
    if args.limit<0 or (args.page is not None and args.page<1):
        parser.error("需要非负 limit 与正 page")
    if args.topic:
        topic=norm(args.topic).lstrip("$").removeprefix("blender-anime:").removeprefix("blender-anime-")
        keys=[k for k,v in TOPICS.items() if topic==k or topic in norm(v)]
        if len(keys)!=1:parser.error("请选择 "+" / ".join(TOPICS))
        args.topic=keys[0]
    rows=read_index()
    if not rows:parser.error("找不到专题表。请检查插件内 skills 目录是否包含完整的八个专题。")
    hits=find(rows,args.keywords,args.topic,args.course,args.page,args.group)
    display=hits[:args.limit or None]
    if args.json:
        if not args.practice:
            for item in display:item.pop("practice",None)
        print(json.dumps({"indexed":len(rows),"total":len(hits),"results":display},ensure_ascii=False,indent=2))
        return
    print(f"已索引 {len(rows)} 个分 P，命中 {len(hits)} 条，显示 {len(display)} 条。")
    if not hits:print("尝试只搜一个部位或动作，例如 刘海、褶谷、描边。用 --help 查看筛选条件。")
    for row in display:
        print(f"\n{row['id']}  {row['title']}  {row['duration']}  $blender-anime:{row['topic']}")
        print(row["note"])
        print(row["url"])
        if "invalid_time" in row:
            print(f"  输入的 {clock(row['invalid_time'])} 已超出本集播放范围，请核对分 P 和时间。")
            continue
        if "seek" in row:
            print(f"  输入位置  {clock(row['seek'])}  {row['seek_url']}")
            hit=row["matches"][0]
            print(f"  最近标注  {clock(hit['seconds'])}  {hit['label']}  {hit['url']}")
        if row["method"]["sequence"]:
            title="操作" if row["group"]==row["id"] else "同题操作（"+row["group"]+"）"
            print("  "+title+"  "+row["method"]["sequence"])
            print("  应用  "+row["method"]["decision"])
        if args.practice and row["practice"]["action"]:
            print("  跟练  "+row["practice"]["action"])
            print("  自检  "+row["practice"]["check"])
        if "seek" in row:continue
        steps=row["matches"] or (row["steps"] if len(display)==1 else [])
        if len(display)>1 or (args.keywords and row["matches"]):steps=steps[:3]
        for hit in steps:
            print(f"  {clock(hit['seconds'])}  {hit['label']}  {hit['url']}")
        shown={step["url"] for step in steps}
        for s in row["samples"]:
            if len(display)>1 and not s["featured"]:continue
            if s["url"] not in shown:print(f"  {s['time']}  {s['label']}  {s['url']}")


if __name__=="__main__":
    main()
