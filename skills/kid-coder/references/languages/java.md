# Java

**Good for:** what many schools teach, Minecraft modding later, Android later,
solid programming habits. **Easiest level:** Explorer (Starters with a ready
starter file).

## Installed?

`java -version` and `javac -version` (a JDK, version 11 or newer). Install
(parent, outside kid mode): adoptium.net (Temurin JDK).

## Run

Single-file programs run directly (Java 11+):

```
java Main.java
```

Kid layout: Ctrl+Shift+B. The file name must match the class name (`Main`).

## The ceremony lines

Every program needs this frame. Give it in the starter file; explain later:

```java
public class Main {
    public static void main(String[] args) {
        // your code goes here
    }
}
```

"This is the front door of the program. Your code goes inside the inner { }."

## Basics

```java
System.out.println("Hello!");             // show text
int score = 0;                            // a whole-number variable
String name = "Maya";                     // a text variable
if (score > 10) {
    System.out.println("Great!");
} else {
    System.out.println("Keep going!");
}
for (int i = 0; i < 3; i++) {             // repeat 3 times
    System.out.println("Hooray!");
}
```

Input (Explorers): `java.util.Scanner in = new java.util.Scanner(System.in);`
then `String answer = in.nextLine();`.

Functions are `static` methods outside `main`:
`static int add(int a, int b) { return a + b; }`.

## Beginner errors in plain words

| Java says | Plain words |
|---|---|
| `error: ';' expected` | A line is missing its semicolon at the end. |
| `error: cannot find symbol` | Java doesn't know that name: typo or capital letter (Java cares). |
| `error: incompatible types: String cannot be converted to int` | Text and numbers are different types; convert with `Integer.parseInt(...)`. |
| `error: class X is public, should be declared in a file named X.java` | The file name and class name must match. |
| `reached end of file while parsing` | A `}` is missing. Count the brackets. |

## Good first projects

Times-table quiz, number guessing, a grade calculator, a text adventure, a
simple bank account class (Builders).

## Libraries

Java libraries (Maven, Gradle) aren't installed in kid mode. The built-in
library covers everything here.
