# Rust

**Good for:** curious Builders who want a modern, careful language with very
helpful error messages. **Easiest level:** Builder.

## Installed?

`rustc --version`. Install (parent, outside kid mode): rustup.rs.

## Run

One file, no Cargo needed:

```
rustc main.rs -o main && ./main          (macOS / Linux)
rustc main.rs -o main.exe; .\main.exe    (Windows PowerShell)
```

Kid layout: Ctrl+Shift+B. Rust is compiled first, like C++.

## Basics

```rust
fn main() {
    println!("Hello!");                   // show text
    let mut score = 0;                    // mut = allowed to change
    score += 5;
    if score > 10 {
        println!("Great!");
    } else {
        println!("Keep going! Score: {}", score);
    }
    for i in 0..3 {                       // repeat 3 times
        println!("Hooray {}", i);
    }
}

fn add(a: i32, b: i32) -> i32 {           // a function
    a + b
}
```

Reading input needs a few lines; give them ready-made at first:

```rust
let mut answer = String::new();
std::io::stdin().read_line(&mut answer).unwrap();
let answer = answer.trim();
```

## Beginner errors in plain words

| Rust says | Plain words |
|---|---|
| `cannot assign twice to immutable variable` | Variables can't change unless you add `mut`. |
| `cannot find value 'x' in this scope` | Rust doesn't know that name: typo, or it lives inside other `{ }`. |
| `mismatched types: expected i32, found &str` | Text and numbers are different types. |
| `expected ';'` | A semicolon is missing. |

Rust's messages often include a "help:" line with the fix. Teach the kid to read
that line, then still type the fix themselves.

## Good first projects

Number guessing (a classic Rust first program), FizzBuzz, a temperature
converter, a text adventure with structs.

## Libraries

`cargo add` and `cargo install` are blocked in kid mode. Single-file programs
with the standard library cover everything here.
