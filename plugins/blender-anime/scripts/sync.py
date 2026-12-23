"""Update only this installation from a published GitHub release. Python 3.11+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import tomllib
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").resolve()
MARKET = "lan23333-blender"
REPO = "lan23333/blender-anime-skills"
PLUGIN = "blender-anime@" + MARKET
STATE = HOME / "blender-anime-update.json"


def version(tag):
    if not re.fullmatch(r"v?\d+\.\d+\.\d+", tag):
        raise ValueError("Expected a stable version")
    return tuple(map(int, tag.removeprefix("v").split(".")))


def cli():
    binary = shutil.which("codex")
    if binary:
        return binary
    if os.name == "nt":
        base = Path(os.environ["APPDATA"]) / "orca/agent-runtimes/codex"
        return max(base.glob("*/bin/codex.exe"), key=lambda p: version(p.parents[1].name))
    raise RuntimeError("Codex CLI not found")


def run(*args):
    return subprocess.check_output([cli(), "plugin", *args], cwd=HOME,
                                   encoding="utf8", timeout=120, stderr=subprocess.PIPE)


def fingerprint(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def check():
    current = json.loads((ROOT / "plugin.json").read_bytes())["version"]
    cfg = tomllib.loads((HOME / "config.toml").read_text("utf-8-sig"))
    src = cfg.get("marketplaces", {}).get(MARKET, {})
    cache = HOME / "plugins/cache" / MARKET / "blender-anime"
    if (ROOT != (cache / current).resolve() or src.get("source_type") != "git"
            or src.get("source", "").removesuffix(".git") != "https://github.com/" + REPO
            or not cfg.get("plugins", {}).get(PLUGIN, {}).get("enabled")):
        return "Manual installation or inactive plugin, skipping"
    with urllib.request.urlopen("https://api.github.com/repos/" + REPO + "/releases/latest", timeout=15) as f:
        tag = json.load(f)["tag_name"]
    if version(tag) <= version(current):
        return "Current " + current
    run("marketplace", "upgrade", MARKET)
    rows = json.loads(run("list", "-m", MARKET, "--json"))["installed"]
    row, = [item for item in rows if item["pluginId"] == PLUGIN]
    source = Path(row["source"]["path"]).resolve()
    if not source.is_relative_to(HOME) or not row["enabled"]:
        raise RuntimeError("Unexpected marketplace source")
    # Refuse a newer unreleased main or a mismatched tag.
    base = "https://api.github.com/repos/" + REPO + "/commits/" + tag
    with urllib.request.urlopen(base, timeout=15) as f:
        commit = json.load(f)["sha"]
    import io
    import zipfile
    with urllib.request.urlopen("https://codeload.github.com/" + REPO + "/zip/" + commit, timeout=45) as f:
        archive = zipfile.ZipFile(io.BytesIO(f.read()))
    prefix = archive.namelist()[0] + "plugins/blender-anime/"
    expected = {k[len(prefix):]: hashlib.sha256(archive.read(k)).hexdigest()
                for k in archive.namelist() if k.startswith(prefix) and not k.endswith("/")}
    if fingerprint(source) != expected or json.loads((source / "plugin.json").read_bytes())["version"] != tag[1:]:
        raise RuntimeError("Marketplace and release differ. Retry after publication.")
    run("add", PLUGIN)
    if fingerprint(cache / tag[1:]) != expected:
        raise RuntimeError("Installed file check failed")
    return "Updated to " + tag


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group(required=True)
    for name in ("session", "status", "check", "background"):
        flags.add_argument("--" + name, action="store_true")
    args = parser.parse_args()
    status = json.loads(STATE.read_bytes()) if STATE.exists() else {}
    if args.status:
        print(json.dumps(status, ensure_ascii=False))
        return
    if args.session:
        if time.time() - status.get("at", 0) < (86400 if status.get("ok") else 3600):
            return
        options = ({"creationflags": subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP}
                   if os.name == "nt" else {"start_new_session": True})
        subprocess.Popen([sys.executable, "-I", "-B", "-X", "utf8", str(Path(__file__).resolve()), "--background"],
                         cwd=HOME, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, **options)
        return
    lock = STATE.with_suffix(".lock")
    if lock.exists() and time.time() - lock.stat().st_mtime > 900:
        lock.unlink(missing_ok=True)
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        return
    try:
        try:
            result = {"ok": True, "message": check()}
        except Exception as exc:
            result = {"ok": False, "message": str(exc)}
        result["at"] = time.time()
        pending = STATE.with_suffix(".next")
        pending.write_text(json.dumps(result), encoding="utf8")
        pending.replace(STATE)
        print(result["message"])
        return int(not result["ok"])
    finally:
        lock.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
