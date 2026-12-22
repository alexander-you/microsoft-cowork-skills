"""Tests for tools/build_skill.py and the committed skill ZIPs in dist/."""
import importlib.util
import os
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("build_skill", os.path.join(ROOT, "tools", "build_skill.py"))
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)


class CommittedPackages(unittest.TestCase):
    def test_every_skill_follows_the_rules_and_its_zip_is_current(self):
        for name in build.skill_names():
            with self.subTest(skill=name):
                entries, problems = build.collect(os.path.join(build.SKILLS_DIR, name))
                self.assertEqual(problems, [])
                zip_path = os.path.join(build.DIST_DIR, name + ".zip")
                self.assertEqual(build.read_zip(zip_path), entries,
                                 "dist is out of date; run python3 tools/build_skill.py")
                names = [arcname for arcname, _ in entries]
                for required in ("SKILL.md", "DISCLAIMER.md", "LICENSE.txt"):
                    self.assertIn(required, names)
                self.assertFalse(any(n.startswith(name + "/") for n in names), "no enclosing folder")
                self.assertEqual(build.to_zip(entries), build.to_zip(entries))


class RuleViolations(unittest.TestCase):
    def test_problems_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = os.path.join(tmp, "demo-skill")
            os.makedirs(os.path.join(skill, "__pycache__"))
            files = {
                "SKILL.md": "---\nname: Demo_Skill\ndescription: ''\n---\n\nRead `references/missing.md`.\n",
                "tool.exe": "binary",
                "DISCLAIMER.md": "copy",
                "__pycache__/x.pyc": "ignored",
                ".DS_Store": "ignored",
            }
            for path, text in files.items():
                with open(os.path.join(skill, path), "w", encoding="utf-8") as handle:
                    handle.write(text)
            entries, problems = build.collect(skill)
        report = "\n".join(problems)
        for expected in ("name 'Demo_Skill' must be", "must match the folder name", "description has 0",
                         "file type .exe", "DISCLAIMER.md is added from the repository root",
                         "mentions references/missing.md"):
            self.assertIn(expected, report)
        self.assertNotIn("__pycache__/x.pyc", [arcname for arcname, _ in entries])

    def test_front_matter_forms(self):
        text = '---\nname: demo\ndescription: >\n  First line\n  second line\nother: "a \\"b\\" ג"\n---\n'
        self.assertEqual(build.front_matter(text),
                         {"name": "demo", "description": "First line second line", "other": 'a "b" ג'})


if __name__ == "__main__":
    unittest.main()
