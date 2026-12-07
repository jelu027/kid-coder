# Kid layout (VS Code)

If the session runs in VS Code (or the kid will use it) and the project has no
`.vscode` folder yet, create these two files so the kid sees one calm screen and
runs their program with **Ctrl+Shift+B** (Cmd+Shift+B on a Mac).

## `.vscode/settings.json`

Big text, autosave, and no AI autocomplete, so in learn mode the kid really
types every line:

```json
{
  "editor.fontSize": 18,
  "terminal.integrated.fontSize": 16,
  "editor.minimap.enabled": false,
  "files.autoSave": "afterDelay",
  "editor.inlineSuggest.enabled": false,
  "editor.quickSuggestions": { "other": false, "comments": false, "strings": false },
  "github.copilot.enable": { "*": false },
  "files.exclude": { ".vscode": true, ".kid-mode": true }
}
```

## `.vscode/tasks.json`

One default build task that runs the main file. Use the run command for the
kid's language (see the kid-coder skill's languages guide), from the project folder:

```json
{
  "version": "2.0.0",
  "tasks": [{
    "label": "Run my program",
    "type": "shell",
    "command": "python main.py",
    "group": { "kind": "build", "isDefault": true },
    "presentation": { "reveal": "always", "focus": true, "clear": true },
    "problemMatcher": []
  }]
}
```

Examples for `command`: `python3 main.py` on macOS/Linux, `node main.js`,
`java Main.java`, `dotnet run`, `go run main.go`, `ruby main.rb`, `lua main.lua`.
For compiled C++ or Rust, build then run: `g++ main.cpp -o main && ./main`
(on Windows PowerShell: `g++ main.cpp -o main.exe; .\main.exe`). For a web page,
open it in the browser: `start index.html` (Windows), `open index.html` (macOS),
`xdg-open index.html` (Linux).

Tell the parent or kid once: when VS Code asks whether to trust the folder,
choose Yes, or the run key won't work.
