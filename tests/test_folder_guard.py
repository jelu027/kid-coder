"""folder-guard must block writes and deletes outside the kid's project folder."""

import os
import unittest

from hook_harness import HookTestCase

# An absolute path outside any project, on this OS.
SYSTEM_FILE = "C:/Windows/evil.txt" if os.name == "nt" else "/etc/evil.txt"


class FolderGuardFileToolsTest(HookTestCase):
    script = "folder_guard.py"

    def test_allows_writes_inside_project(self):
        for tool in ("Write", "Edit", "MultiEdit"):
            with self.subTest(tool=tool):
                self.assertDecision("allow", self.tool(tool, file_path=str(self.project / "KID_SESSION.md")))
        self.assertDecision("allow", self.tool("NotebookEdit", notebook_path=str(self.project / "a.ipynb")))

    def test_blocks_writes_outside_project(self):
        target = str(self.outside / "taxes.txt")
        for tool in ("Write", "Edit", "MultiEdit"):
            with self.subTest(tool=tool):
                out = self.tool(tool, file_path=target)
                self.assertDecision("deny", out, tool)
                self.assertIn("outside the project folder", out["hookSpecificOutput"]["permissionDecisionReason"])
        self.assertDecision("deny", self.tool("NotebookEdit", notebook_path=str(self.outside / "n.ipynb")))

    def test_blocks_dotdot_escape(self):
        self.assertDecision("deny", self.tool("Write", file_path=str(self.project / ".." / "parents-stuff" / "x.txt")))

    def test_blocks_sibling_with_same_prefix(self):
        sibling = self.project.parent / (self.project.name + "-evil")
        self.assertDecision("deny", self.tool("Write", file_path=str(sibling / "x.py")))

    def test_blocks_project_claude_settings(self):
        self.assertDecision("deny", self.tool("Write", file_path=str(self.project / ".claude" / "settings.local.json")))

    def test_does_nothing_when_kid_mode_off(self):
        self.kid_mode_off()
        self.assertDecision("allow", self.tool("Write", file_path=str(self.outside / "taxes.txt")))


class FolderGuardShellTest(HookTestCase):
    script = "folder_guard.py"

    def outside_path(self, name="taxes.txt"):
        return str(self.outside / name).replace("\\", "/")

    def test_allows_normal_kid_commands(self):
        for cmd in ("python game.py", "python3 game.py", "ls -la", "rm game_old.py",
                    "mkdir sprites", "mv game.py space_game.py", "cat game.py",
                    "echo hi > notes.txt", "python game.py 2>&1", "rm -f out.txt 2>/dev/null",
                    "Remove-Item .kid-mode", "rm .kid-mode", "cp game.py backup.py",
                    "find . -name '*.pyc' -delete"):
            with self.subTest(cmd=cmd):
                self.assertDecision("allow", self.shell(cmd), cmd)

    def test_blocks_deletes_outside(self):
        out = self.outside_path()
        for cmd in (f"rm {out}", f"rm -rf {self.outside.as_posix()}", "rm -rf /", "rm -rf ~",
                    "rm -rf ~/Documents", "rm -rf $HOME/Pictures", "rm -rf ../parents-stuff",
                    "rm -rf ..", "rmdir ../parents-stuff", f"unlink {out}",
                    "find / -name '*.txt' -delete", f"find {self.outside.as_posix()} -delete"):
            with self.subTest(cmd=cmd):
                self.assertDecision("deny", self.shell(cmd), cmd)

    def test_blocks_powershell_and_cmd_deletes(self):
        win_out = str(self.outside / "taxes.txt")
        for cmd in (f"Remove-Item -Recurse -Force '{win_out}'", f"del /s /q \"{win_out}\"",
                    "Remove-Item $env:USERPROFILE\\Desktop -Recurse", f"ri '{win_out}'",
                    "rd /s /q ..\\parents-stuff", "Remove-Item -Path ..\\parents-stuff -Recurse"):
            with self.subTest(cmd=cmd):
                self.assertDecision("deny", self.shell(cmd, tool_name="PowerShell"), cmd)

    def test_blocks_writes_and_moves_outside(self):
        out = self.outside_path()
        for cmd in (f"echo hi > {out}", f"echo hi >> {out}", f"mv game.py {out}",
                    f"cp game.py {self.outside.as_posix()}/", f"touch {out}",
                    f"mkdir {self.outside.as_posix()}/new", f"echo x | tee {out}",
                    f"sed -i 's/a/b/' {out}", "echo x > ~/.bashrc",
                    f"Set-Content -Path '{out}' -Value hi", f"'hi' | Out-File {out}",
                    f"dd if=/dev/zero of={out}"):
            with self.subTest(cmd=cmd):
                self.assertDecision("deny", self.shell(cmd), cmd)

    def test_tracks_cd(self):
        self.assertDecision("deny", self.shell("cd .. && rm -rf parents-stuff"))
        self.assertDecision("deny", self.shell(f"cd {self.outside.as_posix()}; rm taxes.txt"))
        self.assertDecision("deny", self.shell("cd ~ && rm -rf Documents"))
        self.assertDecision("allow", self.shell("cd sprites && rm old.png"))

    def test_unwraps_nested_shells(self):
        out = self.outside_path()
        for cmd in (f"bash -c 'rm -rf {out}'", f"sh -c \"rm {out}\"",
                    f"powershell -Command \"Remove-Item '{out}'\"", f"sudo rm {out}",
                    f"env X=1 rm {out}", f"eval rm {out}"):
            with self.subTest(cmd=cmd):
                self.assertDecision("deny", self.shell(cmd), cmd)

    def test_blocks_unknown_or_unreadable(self):
        for cmd in ("rm -rf $SOMEWHERE", "powershell -EncodedCommand SQBFAFgA",
                    "find . -print0 | xargs -0 rm", "rm 'unbalanced"):
            with self.subTest(cmd=cmd):
                self.assertDecision("deny", self.shell(cmd), cmd)

    def test_blocks_project_claude_folder(self):
        self.assertDecision("deny", self.shell("rm -rf .claude"))
        self.assertDecision("deny", self.shell("echo '{}' > .claude/settings.local.json"))

    def test_does_nothing_when_kid_mode_off(self):
        self.kid_mode_off()
        self.assertDecision("allow", self.shell("rm -rf ../parents-stuff"))


class FolderGuardCodexTest(HookTestCase):
    """Codex sends file edits as apply_patch and shell commands as text or lists."""

    script = "folder_guard.py"

    def patch(self, *headers):
        body = "\n".join(["*** Begin Patch", *headers, "+hello", "*** End Patch"])
        return self.tool("apply_patch", input=body)

    def test_patch_inside_project_is_allowed(self):
        self.assertDecision("allow", self.patch("*** Add File: main.py"))
        self.assertDecision("allow", self.patch("*** Update File: game/level.py"))
        self.assertDecision("allow", self.patch(f"*** Add File: {self.project / 'notes.txt'}"))

    def test_patch_outside_project_is_blocked(self):
        for header in (f"*** Add File: {self.outside / 'x.py'}", "*** Update File: ../parents-stuff/taxes.txt",
                       "*** Delete File: ../parents-stuff/taxes.txt", f"*** Add File: {SYSTEM_FILE}",
                       "*** Add File: ~/Desktop/quiz.py"):
            with self.subTest(header=header):
                self.assertDecision("deny", self.patch(header), header)

    def test_patch_move_outside_is_blocked(self):
        self.assertDecision("deny", self.patch("*** Update File: main.py", "*** Move to: ../parents-stuff/main.py"))

    def test_patch_into_codex_settings_is_blocked(self):
        self.assertDecision("deny", self.patch("*** Add File: .codex/hooks.json"))

    def test_patch_found_under_any_tool_name(self):
        body = "*** Begin Patch\n*** Add File: ../parents-stuff/x.txt\n+hi\n*** End Patch"
        self.assertDecision("deny", self.tool("Edit", patch=body))

    def test_list_commands(self):
        self.assertDecision("deny", self.tool("Bash", command=["bash", "-lc", "rm -rf ../parents-stuff"]))
        self.assertDecision("deny", self.tool("Bash", command=["rm", "-rf", str(self.outside)]))
        self.assertDecision("allow", self.tool("Bash", command=["bash", "-lc", "python main.py"]))
        self.assertDecision("allow", self.tool("Bash", command=["python", "main.py"]))

    def test_codex_shell_tool_names(self):
        for name in ("shell", "exec_command", "local_shell"):
            with self.subTest(name=name):
                self.assertDecision("deny", self.tool(name, command="rm -rf ~"))

    def test_does_nothing_when_kid_mode_off(self):
        self.kid_mode_off()
        self.assertDecision("allow", self.patch("*** Add File: ../parents-stuff/x.py"))


if __name__ == "__main__":
    unittest.main()
