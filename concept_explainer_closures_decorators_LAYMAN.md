# Concept Explainer (Plain-Language Version): Closures & Decorators

## Step 1: A function is just a "thing" you can pass around

A **function** is a named block of instructions you can run whenever you want, just by writing its name followed by parentheses, like `shout("hello")`.

Here's something that surprises a lot of new programmers: in Python, a function isn't just something you *run* — it's also a *value*, the same way the number `5` or the word `"hello"` is a value. That means you can:

- store a function inside a variable (a labeled box that holds a value)
- hand a function to another function as input
- have a function build and hand back another function as its output

```python
def shout(text):
    return text.upper() + "!"   # .upper() converts letters to CAPITALS

my_func = shout   # no parentheses here — we're not running shout, just pointing at it
print(my_func("hello"))  # HELLO!
```

Keep this idea in your back pocket — everything below is built on top of it.

## Step 2: What's a "closure"? (A function with a memory)

Sometimes you write a function *inside* another function. When you do that, the inner function can "remember" values from the outer function, even after the outer function has already finished running. This remembering trick is called a **closure**.

```python
def make_multiplier(factor):
    def multiplier(x):
        return x * factor   # "factor" comes from the OUTER function, make_multiplier
    return multiplier        # we hand back the inner function itself (not its result)

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

Here's the surprising part: `make_multiplier(2)` runs, finishes, and is "done" — but the `multiplier` function it created still remembers that `factor` was `2`. It carries that number around with it like a backpack, permanently.

`double` and `triple` are two completely separate functions, each with their own private "backpack" — one remembers `2`, the other remembers `3`. Changing one doesn't affect the other.

## Step 3: What's a "decorator"?

A **decorator** takes this same "remembering" trick, but instead of remembering a plain value like a number, it remembers an *entire other function* — and its whole purpose is to add some extra behavior around that function, without having to rewrite the original function's code.

Here's the manual, step-by-step version, with every term explained:

```python
def shout(text):
    return text.upper() + "!"

def add_logging(func):
    # "func" here is just a placeholder name for "whatever function gets passed in"
    def wrapper(*args, **kwargs):
        # *args and **kwargs just mean "accept any number of inputs, of any kind,
        # and pass them all straight through" — this lets add_logging work on
        # ANY function, no matter how many arguments that function takes.
        print("About to call the function...")
        result = func(*args, **kwargs)   # actually run the original function
        print("Function finished.")
        return result                     # hand back whatever the original function returned

    return wrapper   # hand back this new, "wrapped" version of the function

shout = add_logging(shout)   # replace shout with the new, wrapped version
print(shout("hi"))
```

Python gives you a shortcut to avoid writing that last line (`shout = add_logging(shout)`) by hand. You just write `@add_logging` directly above the function you want to wrap:

```python
@add_logging
def shout(text):
    return text.upper() + "!"
```

This `@` line means **exactly the same thing** as `shout = add_logging(shout)`. It's just shorter to write. Nothing magical is happening — it's the same closure idea from Step 2, just applied to a whole function instead of a number.

## Why do we write `*args, **kwargs` inside the wrapper?

Because when you're writing a decorator, you don't know ahead of time what function someone is going to stick it onto, or how many pieces of information (called **arguments**) that function will need. Writing `*args, **kwargs` is Python's way of saying: "however many arguments get passed in here, just scoop them all up and pass them straight through, unchanged." That's what makes one decorator reusable on many different functions.

## The two most common mistakes

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)   # MISTAKE IF YOU FORGET: you must actually call func
                                          #   and save what it gives back
        return result                     # MISTAKE IF YOU FORGET: you must hand that
                                          #   result back out, or it just disappears
    return wrapper                        # MISTAKE IF YOU FORGET: you must hand back
                                          #   the new wrapper function itself
```

If you skip the middle `return`, the decorated function will quietly start giving back "nothing" (Python calls this `None`) instead of its real answer. This is one of the most common first bugs people run into with decorators — worth watching for.

## A small politeness: `functools.wraps`

```python
import functools   # functools is a built-in toolbox Python ships with

def my_decorator(func):
    @functools.wraps(func)   # keeps the original function's name and description intact
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

Without this line, if someone asks Python "what's the name of this function?", every single decorated function would unhelpfully answer "wrapper" instead of its real name. `functools.wraps(func)` fixes that, so debugging stays clear later.

## Try it yourself

If you stack two decorators like this:

```python
@logger
@timer
def do_something():
    pass
```

Which one's "before" message prints first?

<details>
<summary>Answer</summary>

The **outermost** one — `logger` — runs first, because it's the last one wrapped around everything else (think of it like wrapping a present: the last layer you add is the first one someone unwraps). So the order is:

1. `logger`'s "before" message
2. `timer` starts timing, runs `do_something`, then prints its result
3. Control passes back up to `logger`, which finishes
</details>
