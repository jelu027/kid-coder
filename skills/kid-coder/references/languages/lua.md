# Lua

**Good for:** a small, simple language; the base of Roblox's Luau (Roblox
Studio itself isn't part of kid-coder). **Easiest level:** Starter.

## Installed?

`lua -v` (sometimes `lua5.4 -v`). Install (parent, outside kid mode): lua.org,
or a package manager.

## Run

```
lua main.lua
```

Kid layout: Ctrl+Shift+B.

## Basics

```lua
print("Hello!")                   -- show text
io.write("What's your name? ")
local name = io.read()            -- read a line
local score = 0
if score > 10 then
  print("Great!")
else
  print("Keep going!")
end
for i = 1, 3 do                   -- repeat 3 times (counts 1, 2, 3)
  print("Hooray!")
end
local function greet(who)         -- a function
  return "Hi " .. who             -- .. joins text
end
```

Blocks end with `end`. Lists (tables) start counting at **1**, not 0.

## Beginner errors in plain words

| Lua says | Plain words |
|---|---|
| `'end' expected` | An `if`, `for` or `function` is missing its `end`. |
| `attempt to call a nil value (global 'x')` | Lua doesn't know that function: typo or not made yet. |
| `attempt to concatenate a nil value` | Joining text with something empty. |
| `attempt to perform arithmetic on a string value` | Doing maths on text: use `tonumber(...)`. |

## Good first projects

Times-table quiz, number guessing, a story with choices, a dice simulator.
Skills carry straight over to Roblox scripting later.

## Libraries

`luarocks install` is blocked in kid mode. Plain Lua covers everything here.
