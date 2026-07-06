# Concept Explainer (Plain-Language Version): Comprehensions

## What problem are we even solving?

Imagine you have a list of numbers, and you want a new list where each number is squared (multiplied by itself). In plain code, you'd write a **loop** — a set of instructions that repeats itself once for every item in a list, like reading down a checklist one line at a time and doing the same action for each line.

Here's what that looks like:

```python
numbers = [1, 2, 3, 4]
squares = []                      # start with an empty box to collect results
for x in numbers:                 # for every number in our list, one at a time...
    squares.append(x ** 2)        # ...multiply it by itself, and add it to the box
```

`append` just means "add this item to the end of the list." `x ** 2` means "x multiplied by itself" (the `**` symbol means "raised to the power of," so `x ** 2` is "x squared").

This works fine. But Python gives us a shortcut for exactly this pattern — "make a new list by doing something to every item in an old list." That shortcut is called a **comprehension**. It's not a new idea, just a shorter way of writing the same loop:

```python
squares = [x ** 2 for x in numbers]
```

Read it out loud like a sentence: **"give me x squared, for every x in numbers."** That's genuinely all a comprehension is — a loop and an "add to the list" step, squeezed onto one line.

## The three "flavors" of comprehension

Python has three basic collection types you can build this way:

- A **list** — an ordered collection of items, where the same value can appear more than once. Written with square brackets `[ ]`.
- A **set** — a collection where every item is automatically forced to be unique (if you try to add the same value twice, it only keeps one copy). Written with curly brackets `{ }`.
- A **dictionary** (or "dict") — a collection of pairs, where each item has a "label" (called a **key**) and a "value" attached to that label. Think of it like a phonebook: the person's name is the key, their phone number is the value. Also written with curly brackets, but with a colon between the key and value.

You can build any of these three with a comprehension:

```python
# List: a new list of even numbers only
numbers = [1, 2, 3, 4]
evens = [x for x in numbers if x % 2 == 0]

# Set: a collection of unique word-lengths (no duplicates)
lengths = {len(word) for word in ["cat", "dog", "frog"]}

# Dict: a lookup table matching each name to how long it is
name_lengths = {name: len(name) for name in ["Ada", "Grace"]}
```

A quick note on that `%` symbol above: it's called the **modulo operator**, and it gives you the *remainder* after dividing two numbers. So `x % 2 == 0` means "when you divide x by 2, is there nothing left over?" — in other words, "is x an even number?"

## Adding a filter (the "if" part)

Sometimes you don't want to include every item — only the ones that meet some condition. You add this with `if` at the end:

```python
[x ** 2 for x in numbers if x % 2 == 0]
```

Read this as: **"give me x squared, for every x in numbers, but only if x is even."** Anything that doesn't pass the `if` check just gets skipped — it never makes it into the new list.


## When should you NOT use a comprehension?

Comprehensions are meant for one specific job: **building a new collection out of an old one.** If what you actually need to do is more complicated — for example, doing several different things depending on different conditions, or keeping a running count as you go — a regular loop (the longer version we saw at the top) is easier to read and easier to fix later if something goes wrong.

A good rule of thumb: if you can't say what the comprehension does in one plain sentence, it's probably trying to do too much — switch back to a normal loop.

## Try it yourself

Before running this, guess what each line will produce:

```python
a = [x for x in range(5)]
b = [x for x in range(5) if x > 2]
c = {x: x ** 2 for x in range(4)}
```

(`range(5)` just means "every whole number starting at 0, up to but not including 5" — so `0, 1, 2, 3, 4`.)

<details>
<summary>Answers</summary>

```python
a = [0, 1, 2, 3, 4]        # every number from range(5), unchanged
b = [3, 4]                  # only the numbers bigger than 2
c = {0: 0, 1: 1, 2: 4, 3: 9} # each number paired with its own square
```
</details>
