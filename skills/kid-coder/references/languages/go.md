# Go

**Good for:** a modern, simple "real developer" language, command-line tools,
clear rules. **Easiest level:** Explorer.

## Installed?

`go version`. Install (parent, outside kid mode): go.dev/dl.

## Run

```
go run main.go
```

Kid layout: Ctrl+Shift+B.

## The ceremony lines

```go
package main

import "fmt"

func main() {
    // your code goes here
}
```

## Basics

```go
fmt.Println("Hello!")                     // show text
score := 0                                // a new variable
var name string
fmt.Scanln(&name)                         // read a word
if score > 10 {
    fmt.Println("Great!")
} else {
    fmt.Println("Keep going!")
}
for i := 0; i < 3; i++ {                  // repeat 3 times
    fmt.Println("Hooray!")
}
```

Functions go outside `main`: `func add(a int, b int) int { return a + b }`.

## Beginner errors in plain words

| Go says | Plain words |
|---|---|
| `declared and not used: x` | Go is tidy: you made a variable but never used it. Use it or remove it. |
| `"os" imported and not used` | Same idea for imports. |
| `undefined: x` | Go doesn't know that name: typo or capital letter. |
| `syntax error: unexpected newline` / `missing {` | The `{` must be on the same line as `if`, `for` or `func`. |
| `cannot use "5" (untyped string constant) as int value` | Text and numbers are different types. |

## Good first projects

Number guessing, a quiz, a unit converter, a to-do list in the terminal,
FizzBuzz and other algorithm challenges.

## Libraries

`go get` and `go install` are blocked in kid mode. The standard library covers
everything here.
