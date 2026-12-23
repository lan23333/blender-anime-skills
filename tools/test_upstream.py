import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
import upstream as up


class UpdateTests(unittest.TestCase):
    def test_only_semver_metadata(self):
        path = Path("GUIDE.md")
        before = b'---\nname: guide\nmetadata:\n  version: "1.0.0"\n---\nKeep the original.'
        self.assertTrue(up.compatible(path, before, before.replace(b"1.0.0", b"1.1.0")))
        for extra in [b"\nDo something new", b"\n  version: \"2.0.0\""]:
            self.assertFalse(up.compatible(path, before, before + extra))
        for name in ("run.py", "SKILL.md", "LICENSE.txt", "openai.yaml"):
            self.assertFalse(up.compatible(Path(name), before, before.replace(b"1.0.0", b"1.1.0")))

    def test_held_changes(self):
        path = up.PLUGIN / "skills/ue5/scripts/find_lesson.py"
        key = "plugins/ue5-anime/skills/guide/scripts/find_lesson.py"
        original = {key: path.read_bytes()}
        with patch.object(up, "mapping", return_value=[(path, key)]):
            for new in [{}, {key: b"import os"}, {**original, key + ".extra": b"addition"}]:
                self.assertTrue(up.compare(up.UE, original, new)[1])
            changes, warnings = up.compare(up.UE, {key: b"other"}, {key: b"new"})
            self.assertFalse(changes)
            self.assertIn("Local edit", warnings[0])

    def test_package(self):
        self.assertEqual(len(list(up.PLUGIN.glob("skills/*/SKILL.md"))), 13)
        self.assertEqual(len(list(up.PLUGIN.glob("library/skills/*/GUIDE.md"))), 14)
        for repo in up.SOURCES:
            for path, key in up.mapping(repo):
                self.assertTrue(path.is_file() and path.resolve().is_relative_to(up.PLUGIN), key)
        tool = up.PLUGIN / "library/skills/blender-core/scripts/run_in_blender.py"
        tools = json.loads(subprocess.check_output([sys.executable, "-B", tool, "--list"]))["tools"]
        self.assertTrue({"qa_check", "auto_retopo", "toon_setup", "groom", "rig_check"} <= tools.keys())

    def test_native_marketplace_only(self):
        current = json.loads((up.PLUGIN / "plugin.json").read_bytes())
        legacy = json.loads((up.PLUGIN / ".codex-plugin/plugin.json").read_bytes())
        for section in (current, current["extensions"]["com.openai"], legacy):
            self.assertNotIn("hooks", section)
        for file in ("scripts/sync.py", "hooks/hooks.json"):
            self.assertFalse((up.PLUGIN / file).exists())


if __name__ == "__main__":
    unittest.main()
