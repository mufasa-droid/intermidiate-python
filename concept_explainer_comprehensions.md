# Concept Explainer: Comprehensions

## The problem they solve

You often want to build a new collection by transforming or filtering an existing one. The "manual" way:

```python
squares = []
for x in numbers:
    squares.append(x ** 2)
```

A comprehension says the same thing in one line, and — once you're used to reading it — more clearly:

```python
squares = [x ** 2 for x in numbers]
```

## The template

Every comprehension follows the same shape:

```
[ EXPRESSION for ITEM in ITERABLE if CONDITION ]
```

Read it out loud as: **"give me EXPRESSION, for every ITEM in ITERABLE, if CONDITION holds."**

- `EXPRESSION` — what you want in the result (can be a transformation)
- `ITEM` — the loop variable
- `ITERABLE` — what you're looping over
- `if CONDITION` — optional filter; skip items that don't match

## The three flavors

| Type | Syntax | Result |
|---|---|---|
| List | `[x for x in items]` | a list |
| Set | `{x for x in items}` | a set (unique values) |
| Dict | `{k: v for k, v in items}` | a dict |

### List comprehension
```python
evens = [x for x in numbers if x % 2 == 0]
```

### Set comprehension
```python
unique_lengths = {len(word) for word in words}
```

### Dict comprehension
```python
name_lengths = {name: len(name) for name in names}
```

## Adding a condition

```python
# Only even numbers, squared
[x**2 for x in numbers if x % 2 == 0]
```

The `if` goes **after** the `for` — it filters which items get processed at all.

(There's also an if/else form that goes *before* the `for`, used for choosing between two expressions rather than filtering — e.g. `["even" if x % 2 == 0 else "odd" for x in numbers]`. This is a different pattern from filtering, so introduce it separately once the filtering form feels solid.)

## When NOT to use a comprehension

If you need to:
- Do something with side effects (printing, logging, appending to multiple places)
- Use multiple nested loops with complex logic
- Accumulate a running total with conditional logic

...a regular `for` loop is more readable. Comprehensions are for **building a new collection**, not for general-purpose looping. A good rule of thumb: if you can't read it back as a single sentence, rewrite it as a loop.

## Quick self-check

Try predicting the output before running these:

```python
a = [x for x in range(5)]
b = [x for x in range(5) if x > 2]
c = {x: x**2 for x in range(4)}
d = {x % 2 for x in range(6)}
```

<details>
<summary>Answers</summary>

```python
a = [0, 1, 2, 3, 4]
b = [3, 4]
c = {0: 0, 1: 1, 2: 4, 3: 9}
d = {0, 1}
```
</details>
