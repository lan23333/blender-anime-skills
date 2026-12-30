"""Build a new, self-contained offline HTML comparison of scene_check.py previews."""
import argparse
import base64
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import sys
import zlib


VIEWS = {"front": "正面", "side": "侧面", "back": "背面", "quarter": "四分之三",
         "top": "顶视", "bottom": "底视"}
CLAY = {"soft": "柔光", "left": "左侧光", "right": "右侧光", "high": "顶光"}


def png(path):
    """Check the PNG envelope and chunk checksums. Browser handles pixel decoding."""
    raw = path.read_bytes()
    bad = ValueError(f"Invalid or incomplete PNG: {path.name}")
    if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
        raise bad
    pos, size, pixels = 8, None, False
    chunks = [raw[:8]]
    while pos + 12 <= len(raw):
        length, kind = struct.unpack_from(">I4s", raw, pos)
        end = pos + 8 + length
        if end + 4 > len(raw) or zlib.crc32(raw[pos+4:end]) != int.from_bytes(raw[end:end+4], "big"):
            raise bad
        if kind == b"IHDR":
            if size or length != 13:
                raise bad
            size = struct.unpack_from(">II", raw, pos + 8)
            if not all(size):
                raise bad
        elif not size or kind == b"acTL":
            raise bad
        elif kind == b"IDAT" and length:
            pixels = True
        # Drop optional text / EXIF metadata which may include workstation paths.
        if kind not in (b"tEXt", b"zTXt", b"iTXt", b"eXIf"):
            chunks.append(raw[pos:end+4])
        pos = end + 4
        if kind == b"IEND":
            if length or pos != len(raw) or not pixels:
                raise bad
            return dict(name=path.name, size=size, sha256=hashlib.sha256(raw).hexdigest(),
                        data=base64.b64encode(b"".join(chunks)).decode("ascii"))
    raise bad


def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def report(path, views):
    raw = path.read_bytes()
    doc = json.loads(raw)
    frame, fr = doc["frame"], doc["framing"]
    center, scale, size = fr["center"], fr["ortho_scale"], fr["size"]
    inside = fr["bounds_inside"]
    if not (type(frame) is int and isinstance(center, list) and len(center) == 3
            and all(map(number, center)) and number(scale) and scale > 0
            and type(size) is int and size > 0 and isinstance(inside, dict)):
        raise ValueError(f"Invalid scene_check frame or framing in {path.name}")
    for view in views:
        if type(inside.get(view)) is not bool:
            raise ValueError(f"Missing or invalid bounds_inside for {view} in {path.name}")
    result = dict(name=path.name, sha256=hashlib.sha256(raw).hexdigest(), frame=frame,
                  front_axis=fr.get("front_axis", "-Y"), clay=None,
                  center=center, ortho_scale=scale, size=size, bounds_inside={v: inside[v] for v in views})
    if "artifacts" in doc:
        artifacts = doc["artifacts"]
        source = artifacts["source_sha256"]
        if "clay" in artifacts:
            clay = artifacts["clay"]
            if not isinstance(clay, dict) or set(clay.get("camera_azimuth_elevation_diameter_deg", {})) != set(CLAY):
                raise ValueError(f"Incomplete clay lighting setup in {path.name}")
            result["clay"] = clay
            result["bounds_inside"] = {stem: inside[stem.split("-")[0]] for stem in lighting_labels(views)}
        previews = {v: artifacts["previews_sha256"][v] for v in result["bounds_inside"]}
        if not all(re.fullmatch("[0-9a-f]{64}", digest) for digest in (source, *previews.values())):
            raise ValueError(f"Invalid artifact SHA-256 in {path.name}")
        result.update(source_sha256=source, previews_sha256=previews)
    return result


def lighting_labels(views):
    return {(v if light == "soft" else f"{v}-{light}"): f"{VIEWS[v]} · {title}"
            for v in views for light, title in CLAY.items()}


def build(opt):
    folders = opt.before, opt.after
    available = [{v for v in VIEWS if (folder / (v + ".png")).is_file()} for folder in folders]
    views = list(dict.fromkeys(opt.views or [v for v in VIEWS if all(v in s for s in available)]))
    if not views:
        raise ValueError("No common standard PNG views.")
    notes = []
    for label, found in zip(("旧版", "新版"), available):
        missing = [VIEWS[v] for v in VIEWS if v not in found and (v in views or v in available[0] | available[1])]
        if set(views) - found:
            raise ValueError(f"{label}缺少 {'、'.join(missing)} PNG")
        if missing and not opt.views:
            notes.append(f"{label}缺少{'、'.join(missing)}，已跳过。")
    omitted = [VIEWS[v] for v in ("front", "side", "back") if v not in views]
    if omitted:
        notes.append(f"本页未比较{'、'.join(omitted)}。")

    if bool(opt.before_report) != bool(opt.after_report):
        raise ValueError("Supply both --before-report and --after-report.")
    reports = []
    if opt.before_report:
        reports = [report(p, views) for p in (opt.before_report, opt.after_report)]
        for label, record in zip(("旧版", "新版"), reports):
            if "source_sha256" not in record:
                notes.append(f"{label}报告无摘要，无法确认图片批次与源工程。")
        for key in ("center", "ortho_scale", "size", "frame", "front_axis", "clay"):
            if reports[0][key] != reports[1][key]:
                raise ValueError(f"Different {key}. Match camera, frame, resolution and lighting on both versions.")
    else:
        notes.append("无报告，仅核对图片尺寸。机位、帧与画幅覆盖待确认。")

    labels = {v: VIEWS[v] for v in views}
    if reports and reports[0]["clay"]:
        labels = lighting_labels(views)
    elif not reports and any((folder / f"{v}-left.png").exists() for v in views for folder in folders):
        notes.append("仅显示基础图。提供两份白模报告后可核对并展示四种光照。")
    images = {}
    for view in labels:
        pair = [png(folder / (view + ".png")) for folder in folders]
        width, height = pair[0]["size"]
        if pair[1]["size"] != (width, height):
            raise ValueError(f"PNG dimensions differ for {view}.")
        if reports and (width != reports[0]["size"] or height != reports[0]["size"]):
            raise ValueError(f"PNG dimensions disagree with report size for {view}.")
        for label, record, image in zip(("旧版", "新版"), reports, pair):
            if "previews_sha256" in record and record["previews_sha256"][view] != image["sha256"]:
                raise ValueError(f"PNG SHA-256 mismatch: {view} in {record['name']}")
            if view in VIEWS and not record["bounds_inside"][view]:
                notes.append(f"{VIEWS[view]}{label}包围盒超出画幅，请检查裁切。")
        images[view] = pair
    return dict(views=labels, images=images, reports=reports,
                reference=png(opt.reference) if opt.reference else None, notes=notes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("before", "after"):
        parser.add_argument("--" + name, type=Path, required=True, help="Directory of standard PNG views.")
        parser.add_argument("--" + name + "-report", type=Path, help="Paired scene_check JSON.")
    parser.add_argument("--views", nargs="+", choices=VIEWS, help="Default: all shared standard views.")
    parser.add_argument("--reference", type=Path, help="One reference PNG or multi-view sheet.")
    parser.add_argument("--out", type=Path, required=True, help="New .html file.")
    opt = parser.parse_args()
    if opt.out.suffix.lower() != ".html" or opt.out.exists() or opt.out.is_symlink():
        parser.error("Choose a new .html file.")
    try:
        data = build(opt)
        payload = json.dumps(data, allow_nan=False, separators=(",", ":")).replace("<", r"\u003c")
        opt.out.parent.mkdir(parents=True, exist_ok=True)
        with opt.out.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(HTML.replace("__PAYLOAD__", payload))
    except (OSError, ValueError, KeyError, TypeError, OverflowError, RecursionError) as error:
        parser.error(f"Check PNG / report / output: {error}")
    for note in data["notes"]:
        print(note, file=sys.stderr)
    print("Created offline comparison:", ", ".join(data["views"]))


HTML = r"""<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>角色叠图 · Blender Anime</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#dfe4ec;color:#202b49;font:14px/1.6 system-ui,"Microsoft YaHei",sans-serif;--blue:#355abe}
header,nav,.row{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
header{padding:12px 24px;background:#293456;color:white;justify-content:space-between}
h1,h2,p{margin:0}
h1{font-size:18px;font-weight:600;display:flex;gap:14px;align-items:center}
h1:before{content:"";width:16px;height:20px;box-shadow:-5px 4px #95b9ff;border:2px solid white;transform:skew(-10deg)}
h2{font-size:15px;margin-bottom:12px}
main{display:grid;grid-template-columns:minmax(0,1fr) 330px;min-height:calc(100dvh - 56px)}
article{padding:16px 20px;display:flex;flex-direction:column;align-items:center;gap:14px;min-width:0}
aside{background:#fafbff;min-width:0}
section,details{padding:20px 24px;border-bottom:1px solid #dfe4ec}
button,input{font:inherit;accent-color:var(--blue);cursor:pointer}
button{border:1px solid #bbc5db;color:inherit;background:white;border-radius:6px;padding:5px 12px}
button:hover{border-color:var(--blue);color:var(--blue)}
button[aria-pressed=true],#save{color:white;background:var(--blue);border-color:var(--blue)}
button:focus-visible,input:focus-visible,canvas:focus-visible{outline:3px solid #f59d38}
.row{justify-content:space-between}
nav{justify-content:center;gap:5px}
#stage{display:grid;place-items:center;flex:1;width:100%;min-width:0;position:relative}
canvas{display:block;width:min(100%,calc(76dvh * var(--ratio,1)));box-shadow:0 4px 20px #25336420;
 background:repeating-conic-gradient(#eff1f6 0 25%,white 0 50%) 0 0/24px 24px}
canvas.adjust{touch-action:none;cursor:grab}
canvas.adjust:active{cursor:grabbing}
#preview.inspect{cursor:crosshair;touch-action:none}
#lens{position:absolute;border-radius:50%;pointer-events:none;outline:3px solid var(--blue);
 box-shadow:0 0 0 5px white,0 6px 22px #202b4955}
#lens[hidden]{display:none}
input[type=range]{width:100%;display:block;margin:12px 0 16px}
output{font-variant-numeric:tabular-nums;color:#284fae}
p,small{font-size:13px;color:#515f77}
#notes{color:#85400a;background:#fff1da;padding:10px 14px;border-left:3px solid #dc9035}
#notes:empty{display:none}
#position{display:block;margin:12px 0}
summary{cursor:pointer;font-weight:600}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:12px/1.6 monospace}
#save{width:100%;margin-top:14px}
@media(max-width:760px){
 main{display:block}article{padding:12px;gap:10px}header{padding:10px 16px}
 canvas{width:min(100%,calc(54dvh * var(--ratio,1)))}section,details{padding:14px 18px}
}
</style>
<header><h1>角色叠图</h1><span id="status"></span></header>
<main>
<article>
<nav aria-label="预览视角" id="views"></nav>
<div id="stage">
<canvas id="preview" tabindex="0" aria-label="角色叠图预览"></canvas>
<canvas id="lens" width="420" height="420" hidden aria-hidden="true"></canvas>
</div>
<p id="notes" role="alert"></p>
</article>
<aside>
<section>
<h2 class="row">版本混合 <output id="weights"></output></h2>
<div class="row"><button id="old">旧版</button><button id="half">各半</button><button id="new">新版</button></div>
<input type="range" id="mix" aria-label="新版占比" value="50">
<label class="row">模型不透明度 <output id="alpha"></output>
<input type="range" id="opacity" value="100"></label>
<p>两版共用画幅。请逐项核对轮廓、遮挡和结构。</p>
<label><input type="checkbox" id="inspect"> 3× 放大镜 <small>查看局部，锁定原画</small></label>
</section>
<section id="calibration" hidden>
<h2 class="row">原画校准 <label><input type="checkbox" id="show" checked> 显示原画</label></h2>
<p>拖动原画，滚轮缩放。聚焦画面后用方向键微调，按住 Shift 加快。</p>
<label class="row">等比缩放 <output id="zoomValue"></output>
<input id="zoom" type="range" min="-4" max="6" step="0.001" value="0"></label>
<output id="position"></output>
<div class="row"><button id="solo">仅看原画</button><button id="reset">还原此视角</button></div>
<button id="save">另存已校准的 HTML</button>
<small>各视角独立记录。关闭前另存以保留校准。</small>
</section>
<details><summary>机位与源文件 · SHA-256</summary>
<pre id="info"></pre>
<p>摘要对应原始文件。源工程摘要取自报告，未重新读取工程。</p>
</details>
</aside>
</main>
<script type="application/json" id="data">__PAYLOAD__</script>
<script type="application/json" id="alignment">{}</script>
<script>
"use strict";
const $ = id => document.getElementById(id);
const model = JSON.parse($("data").textContent);
const offsets = JSON.parse($("alignment").textContent);
const ref = model.reference;
const canvas = $("preview"), ctx = canvas.getContext("2d");
const layers = document.createElement("canvas"), ink = layers.getContext("2d");
const mix = $("mix"), opacity = $("opacity"), zoom = $("zoom");
const first = Object.keys(model.views)[0];
let view = first, current, drag, ready = false, lastOpacity = 100;
const lens = $("lens"), inspect = $("inspect");
function hideLens() { lens.hidden=true; }
inspect.onchange = () => {
  hideLens();
  drag=null;
  canvas.classList.toggle("inspect",inspect.checked);
};
function magnifier(e) {
  if (!ready || !inspect.checked) return;
  const box=canvas.getBoundingClientRect(), stage=$("stage").getBoundingClientRect();
  const d=Math.min(210,box.width*0.6,box.height*0.6);
  const x=e.clientX-box.left, y=e.clientY-box.top;
  const k=canvas.width/box.width, side=d*k/3;
  const clamp=(p,limit)=>Math.min(limit-d,Math.max(0,p-d/2));
  lens.style.width=d+"px";
  lens.style.left=(box.left-stage.left+clamp(x,box.width))+"px";
  lens.style.top=(box.top-stage.top+clamp(y,box.height))+"px";
  const glass=lens.getContext("2d");
  glass.clearRect(0,0,lens.width,lens.height);
  glass.drawImage(canvas,x*k-side/2,y*k-side/2,side,side,0,0,lens.width,lens.height);
  lens.hidden=false;
}
canvas.addEventListener("pointermove",magnifier);
canvas.addEventListener("pointerdown",magnifier);
canvas.addEventListener("pointerleave",hideLens);
window.addEventListener("resize",hideLens);
function load(file) {
  const image = new Image();
  image.src = "data:image/png;base64," + file.data;
  return image;
}
const sheet = ref && load(ref);
const pairs = Object.fromEntries(Object.entries(model.images).map(([v, images]) => [v, images.map(load)]));
function identity() { return {x:0, y:0, scale:1}; }
function draw() {
  hideLens();
  if (!ready) return;
  const {width:w,height:h} = canvas;
  const t = mix.valueAsNumber, a = opacity.valueAsNumber;
  if (a) lastOpacity=a;
  $("weights").value = (100-t)+"% / "+t+"%";
  $("alpha").value = a+"%";
  ctx.clearRect(0,0,w,h);
  if (ref) {
    const {x,y,scale} = current;
    zoom.value = Math.log2(scale);
    $("zoomValue").value = (100*scale).toFixed(1)+"%";
    $("position").value = "X "+x.toFixed(2)+" px　Y "+y.toFixed(2)+" px";
    canvas.classList.toggle("adjust", $("show").checked);
    if ($("show").checked) {
      const k = Math.min(w/sheet.width,h/sheet.height)*scale;
      const sw = sheet.width*k, sh = sheet.height*k;
      ctx.drawImage(sheet,(w-sw)/2+x,(h-sh)/2+y,sw,sh);
    }
  }
  // Weighted premultiplied colors avoid darkening identical transparent edges.
  ink.clearRect(0,0,w,h);
  ink.globalCompositeOperation = "lighter";
  ink.globalAlpha = (100-t)/100;
  ink.drawImage(pairs[view][0],0,0);
  ink.globalAlpha = t/100;
  ink.drawImage(pairs[view][1],0,0);
  ctx.globalAlpha = a/100;
  ctx.drawImage(layers,0,0);
  ctx.globalAlpha = 1;
}
function select(v) {
  view = v;
  current = offsets[v] ??= identity();
  const [w,h] = model.images[v][0].size;
  canvas.width = layers.width = w;
  canvas.height = layers.height = h;
  canvas.style.setProperty("--ratio",w/h);
  for (const b of $("views").children) b.setAttribute("aria-pressed",b.value===v);
  const r = model.reports[0];
  $("status").textContent = w+" × "+h+" px　"+(r ? "报告机位一致 · 帧 "+r.frame : "机位未核对");
  let info = r ? "中心 "+r.center.join(", ")+"\n正交范围 "+r.ortho_scale+"\n帧 "+r.frame+"\n" : "";
  function describe(label,file) {
    info += "\n"+label+"　"+file.name+(file.size instanceof Array ? "　"+file.size.join(" × ") : "")+"\n"+file.sha256+"\n";
  }
  if (ref) describe("原画",ref);
  model.images[v].forEach((file,i) => {
    const label = i ? "新版" : "旧版";
    describe(label,file);
    if (r) {
      describe(label+"报告",model.reports[i]);
      if (model.reports[i].source_sha256) {
        info += "PNG 摘要与报告一致\n源工程 SHA-256\n"+model.reports[i].source_sha256+"\n";
      }
      info += model.reports[i].bounds_inside[v] ? "包围盒在画幅内\n" : "包围盒超出画幅\n";
    }
  });
  $("info").textContent = info;
  draw();
}
for (const [v,title] of Object.entries(model.views)) {
  const b = document.createElement("button");
  b.textContent = title;
  b.value = v;
  b.onclick = () => select(v);
  $("views").append(b);
}
$("notes").textContent = model.notes.join(" ");
for (const [id,value] of [["old",0],["half",50],["new",100]]) {
  $(id).onclick = () => {
    mix.value=value;
    if (!opacity.valueAsNumber) opacity.value=lastOpacity;
    draw();
  };
}
mix.oninput = opacity.oninput = draw;
if (ref) {
  $("calibration").hidden = false;
  $("show").onchange = draw;
  $("solo").onclick = () => { $("show").checked=true; opacity.value=0; draw(); };
  $("reset").onclick = () => { current=offsets[view]=identity(); $("show").checked=true; draw(); };
  function point(e) {
    const box = canvas.getBoundingClientRect();
    return [(e.clientX-box.left-box.width/2)*canvas.width/box.width,
            (e.clientY-box.top-box.height/2)*canvas.height/box.height];
  }
  function magnify(next,x=0,y=0) {
    $("show").checked=true;
    next = Math.min(64,Math.max(1/16,next));
    const k = next/current.scale;
    current.x = x+(current.x-x)*k;
    current.y = y+(current.y-y)*k;
    current.scale = next;
    draw();
  }
  zoom.oninput = () => magnify(2**zoom.valueAsNumber);
  canvas.addEventListener("wheel", e => {
    if (inspect.checked || !$("show").checked || e.ctrlKey) return;
    e.preventDefault();
    magnify(current.scale*2**(-Math.sign(e.deltaY)/10),...point(e));
  },{passive:false});
  canvas.onpointerdown = e => {
    if (inspect.checked || !$("show").checked || !e.isPrimary || e.button!==0) return;
    canvas.setPointerCapture(e.pointerId);
    const [x,y] = point(e);
    drag = {id:e.pointerId,x:x-current.x,y:y-current.y};
  };
  canvas.onlostpointercapture = () => { drag=null; };
  canvas.onpointermove = e => {
    if (drag?.id!==e.pointerId) return;
    const [x,y] = point(e);
    current.x=x-drag.x;
    current.y=y-drag.y;
    draw();
  };
  canvas.onkeydown = e => {
    const move = {ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];
    if (inspect.checked || !move || !$("show").checked) return;
    e.preventDefault();
    current.x+=move[0]*(e.shiftKey?10:1);
    current.y+=move[1]*(e.shiftKey?10:1);
    draw();
  };
  $("save").onclick = () => {
    $("alignment").textContent = JSON.stringify(offsets);
    const copy = document.documentElement.cloneNode(true);
    copy.querySelector("#views").replaceChildren();
    copy.querySelector("#lens").hidden=true;
    copy.querySelector("#preview").classList.remove("inspect");
    copy.querySelector("#info").textContent="";
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob(["<!doctype html>\n",copy.outerHTML],{type:"text/html"}));
    a.download = "review-aligned.html";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href),30000);
  };
}
select(first);
Promise.all([...Object.values(pairs).flat(),sheet].filter(Boolean).map(img=>img.decode())).then(()=>{
  ready=true;
  if (ref) opacity.value=60;
  draw();
}).catch(()=>{
  $("notes").textContent="PNG 解码失败，请重新导出预览或设定图。";
});
</script>
</html>"""


if __name__ == "__main__":
    main()
