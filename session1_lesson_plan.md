# Session 1: Data Structures Deep Dive + Comprehensions

**Duration:** ~2 hours
**Format:** Mini-lecture → live coding → guided mini-project → wrap-up

## Learning Objectives
By the end of this session, students will be able to:
- Choose the right built-in data structure (list, dict, set, tuple) for a given problem
- Use nested data structures confidently (list of dicts, dict of lists)
- Write list, dict, and set comprehensions to replace verbose loops
- Apply comprehensions with conditional filtering (`if`) and transformation

## Prerequisites
Basic Python: variables, `for` loops, `if` statements, basic list/dict usage.

---

## Part 1: Data Structures Recap & Leveled Up (30 min)

### Talking points
- **List** — ordered, mutable, allows duplicates. Good for sequences/collections you'll iterate or modify.
- **Tuple** — ordered, immutable. Good for fixed groupings (coordinates, RGB values, function returns).
- **Dict** — key-value pairs, unordered (but insertion-ordered since 3.7), fast lookups. Good for records/lookups.
- **Set** — unordered, unique elements. Good for de-duplication and membership tests.

### Live coding demo
Show a "messy" nested structure (list of dicts representing student records) and demonstrate:
- Accessing nested values (`students[0]["grades"][2]`)
- Looping and extracting/aggregating values
- When a dict-of-lists vs list-of-dicts makes more sense

### Quick check-in (ask the class)
"If I need to store 1,000 unique usernames and check membership fast, what structure do I reach for, and why?" (→ set, O(1) lookup)

---

## Part 2: Comprehensions (40 min)

### Concept ladder (build up gradually)
1. Basic list comprehension: `[x**2 for x in numbers]`
2. With filtering: `[x for x in numbers if x % 2 == 0]`
3. With transformation + filtering: `[x**2 for x in numbers if x % 2 == 0]`
4. Dict comprehension: `{name: len(name) for name in names}`
5. Set comprehension: `{x % 3 for x in numbers}`
6. Nested comprehension (briefly — flag as "use sparingly for readability"): flattening a list of lists

### Key teaching point
A comprehension should read like a sentence: "give me x, for every x in this collection, if this condition holds." If it stops reading like a sentence (nested + multiple conditions), it's time to go back to a regular loop for readability.

### Live coding demo
Refactor a verbose `for` loop with `.append()` into a comprehension, side-by-side, so students see the transformation directly.

---

## Part 3: Guided Mini-Project (35 min)

**Project: Data-Processing Script**

Students are given a raw dataset (a list of dictionaries representing product sales records) with some messy/inconsistent data. They must:
1. Filter out invalid records (missing price or negative quantity)
2. Transform the data (add a computed `total` field per record) using a comprehension
3. Build a summary dict: total revenue per category
4. Build a set of unique categories present in the valid data

Starter file: `starter_data_processing.py`
Solution file: `solution_data_processing.py`

Walk the room during independent work; common stuck point is usually the dict comprehension for per-category aggregation — hint: hold off on comprehension for that part and use a regular loop with `.get()` accumulation, then optionally show a comprehension-based alternative after.

---

## Part 4: Wrap-Up & Homework (15 min)

### Recap
- Data structure choice affects both code clarity and performance
- Comprehensions aren't just "shorter syntax" — they express *intent* more clearly when used well

### Homework
1. Extend the mini-project: add a function that returns the top 3 categories by revenue (hint: `sorted()` with a `key=`)
2. Write one dict comprehension and one set comprehension from scratch on a dataset of their choosing (e.g. their own contacts, songs, etc.)

### Preview next session
"Next time: functions leveled up — `*args`, `**kwargs`, closures, and decorators. We'll use decorators to build a tool that times how long any function takes to run."
