# Human vs AI-assisted: days 1 to 5

Alan's own solutions are in `human/`, written first and left untouched.
The files here are a second pass with Claude, aiming for the shortest version
that is still easy to read. Every file checks itself against the examples in
the puzzle text, and every answer matches the human version.

Run any day from this folder, for example `python day_3.py`.

| Day | Human (code lines) | Claude (code lines) | The one idea that made it shorter |
|---|---:|---:|---|
| 1 | 26 | 16 | Slice one ranked list from either end |
| 2 | 124 | 29 | Modular arithmetic replaces the distance table |
| 3 | 77 | 29 | One counting rule for both parts |
| 4 | 69 | 17 | Strided slices: `barcode[start::period]` |
| 5 | 131 | 41 | Buttons become functions; one search answers both parts |

Line counts ignore blanks and comments, and the human files include debug
prints and earlier attempts, so treat them as a rough guide rather than a score.

## Day 1: Dusty Shed

**Human:** two functions, one for most common and one for least common, and
the input reading repeated four times.

**Claude:** `Counter.most_common()` already gives a ranked list. Most common is
the front of it, least common is the back. One function with a `least` flag,
and a tiny shared `read()` helper so no file is opened twice by hand.

**Takeaway:** when two functions differ by one word, they usually want to be
one function with a parameter.

## Day 2: Fulminating Farmland

**Human:** the core idea was right from the start (greedy, and use up each
colour in one block), but it took three attempts to find, and the distance
logic was written out three times with `find`, subtraction and a wrap-around
fix.

**Claude:** one line does all the distance work:

```python
(TRACK.index(dst) - TRACK.index(src) - 1) % 6 + 1
```

The `- 1 ... + 1` shift turns "same colour" into 6 rather than 0, which is the
wrap-around case for free. Part 1 is then a `zip` over consecutive pairs, and
part 2 a short `while` loop that pops the furthest colour from a `Counter`.

**Takeaway:** a wrap-around `if` is often a `%` in disguise. Also, the third
attempt's comment ("we already have a working algorithm to calculate the
distance") was the real breakthrough: reuse part 1 rather than re-solve it.

## Day 3: Foggy Forest

**Human:** part 1 scanned the grid with nested loops and bounds checks; part 2
switched to a set of tree coordinates and pairs of trees, collecting each
square as a `frozenset` to remove duplicates. The part 2 idea was the elegant
one.

**Claude:** use the part 2 idea for both parts. Treat every *ordered* pair of
trees as one side of a square, turn it 90 degrees to find the other two
corners, and look them up in the set. Each square has four sides, so it is
found exactly four times: divide by four, no `frozenset` needed. Part 1 is the
same loop with diagonal sides skipped.

**Takeaway:** when part 2 generalises part 1, it is worth going back and
expressing part 1 as a special case. Counting each thing a known number of
times and dividing is often simpler than de-duplicating.

Side note: the sixth example map in `human/day_3/sample_input.txt` lost a row
when copied, so it contains one square rather than two. The assertion here
reflects the file as it is.

## Day 4: Perilous Pier

**Human:** already clean and well named. It builds one set per instruction
slot, checks for conflicts, and tries periods from 1 upwards.

**Claude:** the same algorithm, compressed. Python's extended slicing gives
"every character printed by instruction `start`" directly:

```python
all(len(set(barcode[start::period]) - {"?"}) <= 1 for start in range(period))
```

and `next(...)` over a generator replaces the search loop.

**Takeaway:** this is the day where the human version was closest. Shorter is
not always better: the human file reads like an explanation, the Claude file
reads like a formula. Both are fine; it depends on who reads it next.

## Day 5: Rhythmic Factory

**Human:** part 1 generated every possible sequence of presses with
`itertools.product`, then a `match` statement interpreted each button label on
every press. Part 2 switched to a frontier search, copied out once per input.

**Claude:** two changes.

1. Parse each label once into a small function (`[*9]` becomes `n * 9`), so the
   search never looks at strings again.
2. One breadth-first search with two optional limits: `max_presses` for part 1
   and `limit` (the four-digit screen) for part 2. Part 1 is just the first
   three layers of the part 2 search.

**Takeaway:** the comment in the human part 2 ("tut tut for round one") spotted
it. A frontier search beats enumerating sequences because many sequences reach
the same number, and the search only expands each number once.

## Themes for posts

- **Parse once, then work with clean data.** Days 1, 3 and 5.
- **Let the maths do the edge cases.** Day 2's modulo, day 3's divide by four.
- **Part 2 tells you what part 1 should have been.** Days 3 and 5.
- **Shorter is not the goal; fewer ideas is.** Day 4 barely changed, and that is fine.
