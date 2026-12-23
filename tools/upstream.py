"""Integrate pinned upstream files. Never execute candidate code or accept upstream paths."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/blender-anime"
LOCK = PLUGIN / "sources.json"
UE = "lan23333/ue5-anime-skills"
SOURCES = {
    UE: [],
    "EL4CTEO/blender-skills": ("blender-core blender-hair-grooming blender-stylized-npr blender-asset-qa "
                               "blender-sculpting blender-retopology-uv blender-facial-shapekeys "
                               "blender-character-rigging").split(),
    "arjun988/blender-skills": "anime-style character-artist hand-painted-style texture-workflow lookdev references".split(),
    "majidmanzarpour/blender-game-skills": ["blender-image-to-3d"],
}


def download(url):
    with urllib.request.urlopen(url, timeout=45) as response:
        data = response.read(64 * 1024 * 1024 + 1)
    if len(data) > 64 * 1024 * 1024:
        raise ValueError("Oversize upstream")
    return data


def snapshot(repo, commit):
    if repo not in SOURCES or not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("Unknown source")
    data = download(f"https://codeload.github.com/{repo}/zip/{commit}")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        prefix = z.namelist()[0]
        if not prefix.endswith(commit + "/") or sum(i.file_size for i in z.infolist()) > 128 * 1024 * 1024:
            raise ValueError(repo)
        return {i.filename[len(prefix):]: z.read(i) for i in z.infolist()
                if i.filename.startswith(prefix) and not i.is_dir()}


def mapping(repo):
    if repo == UE:
        for file in (PLUGIN / "skills/ue5").rglob("*"):
            if file.is_file() and "__pycache__" not in file.parts:
                yield file, "plugins/ue5-anime/skills/guide/" + file.relative_to(PLUGIN / "skills/ue5").as_posix()
        yield PLUGIN / "ue5-catalog.html", "plugins/ue5-anime/catalog.html"
        return
    yield PLUGIN / "library" / (repo.split("/")[0] + "-LICENSE.txt"), "LICENSE"
    prefix = ".claude/skills/" if repo.startswith("arjun988/") else "skills/"
    for name in SOURCES[repo]:
        folder = PLUGIN / "library/skills" / name
        for file in folder.rglob("*"):
            if file.is_file() and "__pycache__" not in file.parts:
                yield file, prefix + name + "/" + file.relative_to(folder).as_posix().replace("GUIDE.md", "SKILL.md")


def adapt(repo, key, data):
    if repo == UE:
        data = (data.replace(b"$ue5-anime:guide", b"$blender-anime:ue5")
                .replace(b"skills/guide/", b"skills/ue5/").replace(b"name: guide\n", b"name: ue5\n"))
    if key.endswith("/run_in_blender.py"):
        data = data.replace(b"SKILL.md", b"GUIDE.md")
    data = data.replace(b"\r\n", b"\n")
    if key.endswith("/visual-match-checklist.md"):
        data = re.sub(rb"(?m)^([123]\.) $", rb"\1", data)
    return data


def compatible(path, old, new):
    # Permit an omitted final newline to be added in Markdown, never in scripts.
    if path.suffix == ".md" and not old.endswith(b"\n") and new == old + b"\n":
        return True
    # Only non-instructional front matter may change without a reviewer.
    if path.name != "GUIDE.md":
        return False
    def mask(data):
        header, sep, body = data.partition(b"\n---\n")
        if not sep or not header.startswith(b"---\n"):
            raise ValueError("Unexpected guide header")
        return re.sub(rb'(?m)^  version: "[0-9]+\.[0-9]+\.[0-9]+"$', b'  version: "VERSION"', header), body
    return mask(old) == mask(new)


def compare(repo, before, after):
    changes, conflicts = {}, []
    tracked = dict(mapping(repo))
    keys = set(tracked.values())
    prefixes = {k.split("skills/", 1)[0] + "skills/" + k.split("skills/", 1)[1].split("/")[0] + "/"
                for k in keys if "skills/" in k}
    for key in sorted(after.keys() - before.keys()):
        if key.startswith(tuple(prefixes)):
            conflicts.append("Added file requires mapping: " + key)
    for path, key in tracked.items():
        if key not in before or key not in after:
            conflicts.append("Path changed: " + key)
            continue
        old, new = adapt(repo, key, before[key]), adapt(repo, key, after[key])
        if old == new:
            continue
        local = path.read_bytes().replace(b"\r\n", b"\n")
        if local == new:
            continue
        if local != old:
            conflicts.append("Local edit preserved: " + key)
            continue
        if not compatible(path, old, new):
            conflicts.append("Review: " + key)
        changes[path] = new
    return changes, conflicts


def write_json(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def bump():
    manifests = [PLUGIN / "plugin.json", PLUGIN / ".codex-plugin/plugin.json"]
    for path in manifests:
        obj = json.loads(path.read_bytes())
        major, minor, patch = map(int, obj["version"].split("."))
        obj["version"] = f"{major}.{minor}.{patch + 1}"
        write_json(path, obj)
    return obj["version"]


def output(key, value):
    print(key, value)
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf8") as f:
            print(f"{key}={value}", file=f)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["inspect", "safe", "review"], default="inspect")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    lock = json.loads(LOCK.read_bytes())
    updates, review = {}, {}
    pinned = json.loads(os.environ.get("UPSTREAM_HEADS", "{}"))
    heads = {}
    for repo, modules in SOURCES.items():
        old = lock["repositories"][repo]
        head = pinned.get(repo) or json.loads(download("https://api.github.com/repos/" + repo + "/commits/HEAD"))["sha"]
        if not re.fullmatch("[0-9a-f]{40}", head):
            raise ValueError(repo)
        heads[repo] = head
        if args.verify:
            files = snapshot(repo, old)
            for path, key in mapping(repo):
                if adapt(repo, key, files[key]) != path.read_bytes().replace(b"\r\n", b"\n"):
                    raise ValueError("Local adaptation needs review: " + key)
        if old == head:
            continue
        changes, conflicts = compare(repo, snapshot(repo, old), snapshot(repo, head))
        if conflicts:
            review[repo] = {"from": old, "to": head, "reasons": conflicts}
        if args.mode == "inspect" or bool(conflicts) != (args.mode == "review"):
            continue
        if not changes and not conflicts:
            continue
        updates.update(changes)
        if all(msg.startswith("Review: ") for msg in conflicts):
            lock["repositories"][repo] = head
            for name in modules:
                lock["modules"][name] = head
    output("heads", json.dumps(heads, separators=(",", ":")))
    output("pending", str(bool(review)).lower())
    if args.mode == "review" and review:
        write_json(ROOT / "upstream-review.json", review)
        output("id", hashlib.sha256(json.dumps(review, sort_keys=True).encode()).hexdigest()[:16])
    if updates:
        for path, data in updates.items():
            path.write_bytes(data)
        write_json(LOCK, lock)
        if args.mode == "safe":
            output("version", bump())


if __name__ == "__main__":
    main()
