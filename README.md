# Tuples Lab

**Author:** Heidi Jeruto
**School:** Moringa School — Module 4

A Python lab on creating and working with tuples, assessed in CodeGrade.

## What is a tuple?

A tuple is an immutable, ordered collection of elements. Like lists, tuples can store
multiple items — numbers, strings, and even other collections — but once a tuple is
created, its contents **cannot** be changed.

Because they can't be modified, tuples are safer than lists wherever accidental change
would cause bugs. They're a reliable structure for fixed sets of related values like
coordinates, RGB colour codes, or database records, and they're especially handy for
returning several values at once from a function.

```python
location = (-1.2921, 36.8219)   # a coordinate (Nairobi) — fixed, won't change
rgb_teal = (0, 128, 128)        # an RGB colour code
```

## Skills assessed

This lab checks my ability to:

1. **Create tuples with given values** — group items inside `()`, separated by commas.
2. **Print elements in a tuple** — access items by index, slice, and loop.
3. **Use tuple methods** — `count()` and `index()`.
4. **Check for the presence of an element** — the `in` and `not in` operators.
5. **Implement tuples into functions** — pass tuples in and return them out.

## Files

| File | Purpose |
|------|---------|
| `tuples_lab_practice.py` | Worked, tested examples of all five assessed skills, using my own details. |
| `README.md` | This overview. |

## What's in the practice file

| Skill | Example |
|-------|---------|
| Create tuples | `favourite_colours`, `location`, `rgb_teal`, `student_record` |
| Print elements | Indexing `[0]`/`[-1]`, slicing `[0:2]`, looping |
| `count()` / `index()` | `scores.count(90)`, `scores.index(85)` |
| Presence check | `"red" in favourite_colours`, `"pink" not in favourite_colours` |
| Tuples in functions | `min_max()`, `describe_colour()`, `count_occurrences()` |

## Running the practice file

```bash
python3 tuples_lab_practice.py
```

Expected output:

```
Whole tuple      => ('red', 'green', 'blue')
First element    => red
Last element     => blue
A slice [0:2]    => ('red', 'green')
Looping colour   => red
Looping colour   => green
Looping colour   => blue
count(90)        => 3
index(85)        => 1
index(90)        => 0
'red' in colours   => True
'pink' in colours  => False
'pink' NOT in it    => True
min_max(scores)       => (60, 90)
describe_colour(teal) => R=0, G=128, B=128
count_occurrences(90) => 3
```

## Tuple facts to remember

- **Immutable** — no `append()`, `remove()`, or item assignment. Only `count()` and
  `index()` are available.
- **One-item tuples need a trailing comma:** `("Nairobi",)` is a tuple, but
  `("Nairobi")` is just a string. This is the most common tuple trap CodeGrade checks.
- **`index()` returns the FIRST match only**, even if the value appears more than once.
- **Unpacking:** `red, green, blue = rgb_teal` splits a tuple into separate variables.
- Functions that `return` several values actually return them bundled as a tuple.

## Submitting

1. Launch CodeGrade and read each question carefully.
2. Write the solution in the built-in code editor.
3. Click **Check your answer** to test before submitting.
4. Use the navigation arrows to move between questions.
5. Click **Hand in** when finished. The most recent submission is graded.
