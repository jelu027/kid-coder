"""install-guard must send every install to the parent ("ask"), and leave normal commands alone."""

import unittest

from hook_harness import HookTestCase


class InstallGuardTest(HookTestCase):
    script = "install_guard.py"

    INSTALLS = [
        "pip install pygame", "pip3 install requests", "python -m pip install pygame",
        "python3 -m pip install --user arcade", "py -m pip install pygame",
        "pipx install black", "conda install numpy", "uv pip install rich", "uvx cowsay",
        "npm install", "npm i phaser", "npm install -g typescript", "npx create-react-app x",
        "yarn add three", "yarn", "pnpm add vue", "bun add elysia",
        "brew install python-tk", "sudo apt install python3-tk", "apt-get install -y sl",
        "dnf install python3-tkinter", "pacman -S python", "snap install code",
        "winget install Python.Python.3.12", "choco install python", "scoop install git",
        "gem install colorize", "cargo install ripgrep", "go install example.com/x@latest",
        "code --install-extension ms-python.python", "Install-Module PSReadLine",
        "cd sprites && pip install pillow", "bash -c 'pip install pygame'",
    ]

    def test_installs_need_parent_ok(self):
        for cmd in self.INSTALLS:
            with self.subTest(cmd=cmd):
                out = self.shell(cmd)
                self.assertDecision("ask", out, cmd)
                self.assertIn("parent", out["hookSpecificOutput"]["permissionDecisionReason"])

    def test_powershell_tool_too(self):
        self.assertDecision("ask", self.shell("winget install Python.Python.3.12", tool_name="PowerShell"))

    def test_normal_commands_pass(self):
        for cmd in ("python game.py", "pip --version", "pip list", "pip show turtle",
                    "npm run start", "npm test", "python -m venv .venv", "ls", "git status",
                    "python scripts/setup_check.py", "echo pip install is a phrase"):
            with self.subTest(cmd=cmd):
                self.assertDecision("allow", self.shell(cmd), cmd)

    def test_ignores_non_shell_tools(self):
        self.assertDecision("allow", self.tool("Write", file_path=str(self.project / "x.py"), content="pip install x"))

    def test_does_nothing_when_kid_mode_off(self):
        self.kid_mode_off()
        self.assertDecision("allow", self.shell("pip install pygame"))


if __name__ == "__main__":
    unittest.main()
