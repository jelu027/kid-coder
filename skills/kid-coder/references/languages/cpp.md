# C++

**Good for:** fast programs, Arduino and robots later, game engines later,
understanding how computers work. **Easiest level:** Builder (Explorers with
patience and a starter file).

## Installed?

`g++ --version` (or `clang++ --version` on macOS). Install (parent, outside kid
mode): on Windows MSYS2 or Visual Studio Build Tools; on macOS
`xcode-select --install`; on Linux the `g++` package.

## Run

C++ is **compiled** first, then run:

```
g++ main.cpp -o main && ./main          (macOS / Linux)
g++ main.cpp -o main.exe; .\main.exe    (Windows PowerShell)
```

Kid layout: Ctrl+Shift+B does both. Explain once: "The compiler turns your code
into a program the computer can run, a bit like baking dough into bread."

## The ceremony lines

Give these in the starter file:

```cpp
#include <iostream>
using namespace std;

int main() {
    // your code goes here
    return 0;
}
```

## Basics

```cpp
cout << "Hello!" << endl;                 // show text
int score = 0;                            // a whole number
string name;                              // text
cin >> name;                              // read a word
if (score > 10) {
    cout << "Great!" << endl;
} else {
    cout << "Keep going!" << endl;
}
for (int i = 0; i < 3; i++) {             // repeat 3 times
    cout << "Hooray!" << endl;
}
```

Functions go above `main`: `int add(int a, int b) { return a + b; }`.

## Beginner errors in plain words

| Compiler says | Plain words |
|---|---|
| `error: expected ';' before ...` | A semicolon is missing at the end of the line before. |
| `error: 'x' was not declared in this scope` | The compiler doesn't know that name: typo, or it was made inside other `{ }`. |
| `error: 'cout' was not declared` | Missing `#include <iostream>` or `using namespace std;`. |
| `expected '}' at end of input` | A closing bracket is missing. |
| Odd numbers like `-858993460` | A variable was used before it got a value. |

Compiler messages are long. Teach the kid to look at the **first** error and its
line number only.

## Good first projects

Number guessing, a times-table quiz, a temperature converter, a text adventure.
Arduino boards use C++, but uploading to hardware isn't part of kid-coder.

## Libraries

Not installed in kid mode. The standard library covers everything here.
