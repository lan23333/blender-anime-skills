"""Build a stand-alone Codex plugin ZIP and offline catalog with Python 3.10+."""
from pathlib import Path
import base64
import hashlib
import json
import re
import runpy
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "blender-anime"
DIST = ROOT / "dist"
MARKET = ".agents/plugins/marketplace.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_plugin(files):
    manifest = json.loads(files["plugin.json"])
    legacy = json.loads(files[".codex-plugin/plugin.json"])
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(legacy["name"] == manifest["name"] == PLUGIN.name, "Plugin name mismatch")
    require(legacy["version"] == manifest["version"], "Version mismatch")
    require(legacy["interface"] == interface, "Plugin interface mismatch")
    for asset in [interface["logo"], interface["composerIcon"], *interface["screenshots"]]:
        require(asset.removeprefix("./") in files, asset)
    catalog = files["catalog.html"].decode()
    topics, _ = json.JSONDecoder().raw_decode(catalog.partition("const topics=")[2])
    tasks, _ = json.JSONDecoder().raw_decode(catalog.partition("const tasks=")[2])
    titles, _ = json.JSONDecoder().raw_decode(catalog.partition("const jobTitles=")[2])
    engine = runpy.run_path(str(PLUGIN / "skills/guide/scripts/find_lesson.py"))
    require(set(topics) == set(tasks) == set(titles) == {"all", *engine["TOPICS"]}, "Task list mismatch")
    for key in ["guide", *engine["TOPICS"]]:
        prefix = f"skills/{key}/"
        require(f"\nname: {key}\n" in files[prefix + "SKILL.md"].decode(), key)
        invoke = "$blender-anime:" + key
        topic = "all" if key == "guide" else key
        ui = files[prefix + "agents/openai.yaml"].decode()
        prompt = json.loads(ui.split("default_prompt: ", 1)[1].splitlines()[0])
        require(topics[topic]["name"] == invoke, invoke)
        require(prompt == invoke + " " + topics[topic]["prompt"], f"Prompt drift in {key}")
        require(len(tasks[topic]) == 7 and len(titles[topic]) == 2, f"Task data missing in {key}")
        examples = {topics[topic]["prompt"], *tasks[topic][-2:]}
        require(len(examples) == 3 and all(examples), f"Duplicate or empty task in {key}")
    for name, data in files.items():
        if name.endswith(".md"):
            for link in re.findall(r"\]\(([^)]+)\)", data.decode()):
                if link.startswith(("https://", "#")):
                    continue
                path = (PLUGIN / name).parent / link
                require(path.resolve().relative_to(PLUGIN).as_posix() in files, f"{name} -> {link}")
        if name.endswith(".py"):
            compile(data, name, "exec")
    bundled, _ = json.JSONDecoder().raw_decode(catalog.partition("const exerciseFiles=")[2])
    require("scene_check.py" in bundled, "Missing scene inspection tool")
    for filename, contents in bundled.items():
        copies = [data for name, data in files.items() if name.endswith("/" + filename)]
        require(copies == [base64.b64decode(contents, validate=True)], filename)
    rows = engine["read_index"]()
    groups = engine["find"](rows, [], grouped=True)
    locations = {x["url"] for r in rows for x in r["samples"] + r["steps"]}
    require((len(rows), len(groups), len(locations)) == (397, 206, 3177), "Check course coverage")
    match = engine["find"](rows, ["06 1:17:28"])[0]
    require(match["matches"][0]["seconds"] == 4646, "Unexpected time match")
    print(f"Verified {len(rows)} parts, {len(groups)} groups, {len(locations)} timestamps.")


def main():
    files = {}
    for path in sorted(PLUGIN.rglob("*")):
        require(not path.is_symlink() and path.resolve().is_relative_to(PLUGIN), str(path))
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        require(path.suffix in {".json", ".html", ".md", ".yaml", ".py", ".blend", ".png", ".svg"}, str(path))
        files[path.relative_to(PLUGIN).as_posix()] = path.read_bytes()

    # In the archive, the plugin itself is at the root.
    market = json.loads((ROOT / MARKET).read_bytes())
    entry, = market["plugins"]
    require(entry["name"] == PLUGIN.name and (ROOT / entry["source"]["path"]).resolve() == PLUGIN, MARKET)
    entry["source"]["path"] = "./"
    files[MARKET] = (json.dumps(market, indent=2, ensure_ascii=False) + "\n").encode()
    files["README.md"] = (ROOT / "README.md").read_bytes().replace(b"](plugins/blender-anime/", b"](")
    check_plugin(files)
    DIST.mkdir(exist_ok=True)
    package = DIST / "blender-anime-plugin.zip"
    catalog = DIST / "blender-anime-catalog.html"
    catalog.write_bytes(files["catalog.html"])
    with zipfile.ZipFile(package, "w") as out:
        for name in sorted(files):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, files[name], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(package) as bundle:
        require(bundle.testzip() is None, "ZIP CRC mismatch")
        require({k: bundle.read(k) for k in bundle.namelist()} == files, "ZIP contents mismatch")
    checksums = "".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n"
                        for f in (package, catalog))
    (DIST / "SHA256SUMS.txt").write_text(checksums, encoding="ascii", newline="\n")
    print(checksums, end="")


if __name__ == "__main__":
    main()
