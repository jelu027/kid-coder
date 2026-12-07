# C#

**Good for:** Unity games later, Windows apps, a clear "real" language.
**Easiest level:** Explorer (Starters with the starter project).

## Installed?

`dotnet --version` (the .NET SDK, version 6 or newer). Install (parent, outside
kid mode): dotnet.microsoft.com.

## Run

The starter project has `Program.cs` and a small `.csproj` file. From the project
folder:

```
dotnet run
```

Kid layout: Ctrl+Shift+B. The first run takes a little longer.

## Basics

Modern C# lets the code start straight away in `Program.cs` (no ceremony):

```csharp
Console.WriteLine("Hello!");              // show text
string name = Console.ReadLine();         // read a line
int score = 0;                            // a whole-number variable
if (score > 10)
{
    Console.WriteLine("Great!");
}
else
{
    Console.WriteLine("Keep going!");
}
for (int i = 0; i < 3; i++)               // repeat 3 times
{
    Console.WriteLine("Hooray!");
}
int Add(int a, int b) { return a + b; }   // a function
```

Text with values: `Console.WriteLine($"Score: {score}");`

## Beginner errors in plain words

| C# says | Plain words |
|---|---|
| `error CS1002: ; expected` | A line is missing its semicolon. |
| `error CS0103: The name 'x' does not exist in the current context` | C# doesn't know that name: typo, capital letter, or made inside another `{ }`. |
| `error CS0029: Cannot implicitly convert type 'string' to 'int'` | Text and numbers are different; use `int.Parse(...)`. |
| `error CS1513: } expected` | A closing bracket is missing. |
| `FormatException` when running | Expected a number but got letters. |

## Good first projects

Times-table quiz, number guessing, a pet simulator with a class, a to-do list.
Unity itself isn't part of kid-coder, but everything learned here carries over.

## Libraries

NuGet packages aren't installed in kid mode (`dotnet add package` is blocked).
The built-in library covers everything here.
