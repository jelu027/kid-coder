"""The skill validator must pass on the real skills and catch broken ones."""

import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate_skills  # noqa: E402


def make_skill(root, folder, frontmatter, body="# Body\n", extra=None):
    skill = root / "skills" / folder
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(f"---\n{frontmatter}\n---\n\n{body}", encoding="utf-8")
    for rel, text in (extra or {}).items():
        (skill / rel).parent.mkdir(parents=True, exist_ok=True)
        (skill / rel).write_text(text, encoding="utf-8")
    return skill


class ValidatorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self, *args, **kwargs):
        return validate_skills.validate_skill(make_skill(self.root, *args, **kwargs))

    def test_real_skills_are_valid(self):
        self.assertEqual(validate_skills.main(["x", str(REPO)]), 0)

    def test_good_skill(self):
        self.assertEqual(self.errors("good", "name: good\ndescription: Does a thing. Use when asked."), [])

    def test_name_must_match_folder(self):
        self.assertTrue(self.errors("folder", "name: other\ndescription: d"))

    def test_bad_names(self):
        for name in ("Bad-Name", "-lead", "trail-", "dou--ble", "a" * 65):
            with self.subTest(name=name):
                self.assertTrue(self.errors(name, f"name: {name}\ndescription: d"))

    def test_missing_and_extra_fields(self):
        self.assertTrue(self.errors("a", "name: a"))
        self.assertTrue(self.errors("b", "name: b\ndescription: d\nlicense: MIT"))

    def test_description_limits(self):
        self.assertTrue(self.errors("long", "name: long\ndescription: " + "x" * 201))
        self.assertEqual(self.errors("max", "name: max\ndescription: " + "x" * 200), [])
        self.assertTrue(self.errors("colon", "name: colon\ndescription: Use when: always"))
        self.assertEqual(self.errors("quoted", "name: quoted\ndescription: \"Use when: always\""), [])

    def test_broken_and_escaping_links(self):
        self.assertTrue(self.errors("broken", "name: broken\ndescription: d",
                                    body="[x](references/missing.md)\n"))
        self.assertTrue(self.errors("escape", "name: escape\ndescription: d",
                                    body="[x](../../README.md)\n"))

    def test_agent_specific_tool_names(self):
        self.assertTrue(self.errors("tools", "name: tools\ndescription: d",
                                    body="Use the Bash tool to run it.\n"))

    def test_line_limit(self):
        skill = make_skill(self.root, "kid-coder", "name: kid-coder\ndescription: d",
                           body="line\n" * 250)
        self.assertTrue(validate_skills.validate_skill(skill))


if __name__ == "__main__":
    unittest.main()
