import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import build_zips  # noqa: E402


class BuildZipsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)

    def test_zip_holds_the_skill_folder(self):
        names = zipfile.ZipFile(build_zips.build("kid-coder", self.out)).namelist()
        self.assertIn("kid-coder/SKILL.md", names)
        self.assertIn("kid-coder/references/chat-apps.md", names)
        self.assertTrue(all(n.startswith("kid-coder/") for n in names))
        self.assertFalse(any("__pycache__" in n or "\\" in n for n in names))

    def test_every_skill_file_is_included(self):
        for skill in build_zips.CHAT_SKILLS:
            src = REPO / "skills" / skill
            expected = {f"{skill}/{p.relative_to(src).as_posix()}" for p in src.rglob("*")
                        if p.is_file() and "__pycache__" not in p.parts}
            self.assertEqual(set(zipfile.ZipFile(build_zips.build(skill, self.out)).namelist()), expected)

    def test_builds_are_identical(self):
        first = build_zips.build("kid-coder", self.out).read_bytes()
        self.assertEqual(build_zips.build("kid-coder", self.out).read_bytes(), first)

    def test_cli_writes_all_chat_skills(self):
        self.assertEqual(build_zips.main(["--out", str(self.out)]), 0)
        self.assertEqual(sorted(p.name for p in self.out.glob("*.zip")),
                         sorted(f"{s}.zip" for s in build_zips.CHAT_SKILLS))


if __name__ == "__main__":
    unittest.main()
