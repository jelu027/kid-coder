# Ruby

**Good for:** a friendly, readable first language; text programs and tools.
**Easiest level:** Starter.

## Installed?

`ruby --version`. Comes with macOS on older versions; install (parent, outside
kid mode): rubyinstaller.org on Windows, ruby-lang.org elsewhere.

## Run

```
ruby main.rb
```

Kid layout: Ctrl+Shift+B.

## Basics

```ruby
puts "Hello!"                     # show text
print "What's your name? "
name = gets.chomp                 # read a line (chomp removes the Enter)
score = 0
if score > 10
  puts "Great!"
else
  puts "Keep going!"
end
3.times do                        # repeat 3 times
  puts "Hooray!"
end
def greet(who)                    # a function
  "Hi #{who}"
end
```

Blocks end with `end`. `#{...}` puts a value inside text.

## Beginner errors in plain words

| Ruby says | Plain words |
|---|---|
| `undefined local variable or method 'x'` | Ruby doesn't know that name: typo or not made yet. |
| `syntax error, unexpected end-of-input, expecting 'end'` | An `end` is missing for an `if`, `do` or `def`. |
| `no implicit conversion of Integer into String` | Gluing text and a number: use `#{n}` or `n.to_s`. |
| `undefined method 'x' for nil` | Something was empty (nil) when you used it. |

## Good first projects

Magic 8-ball, times-table quiz, mad-libs story, calculator, a to-do list.

## Libraries

`gem install` is blocked in kid mode. The built-in library covers everything here.
