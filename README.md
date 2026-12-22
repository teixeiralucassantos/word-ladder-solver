# word-ladder-solver

Word ladder solving, built entirely from scratch: finds the
shortest sequence of single-letter transformations turning a start
word into an end word, with every intermediate word required to
appear in a given word list, via breadth-first search.

## Decisions worth knowing

- **BFS is the only correct choice for *shortest* path here**, not
  just a convenient one. BFS explores every word reachable in k
  transformations before considering any word reachable in k+1 -
  so the very first time the end word is reached, it's guaranteed
  to have been reached by one of the shortest possible paths.
  Depth-first search could find *a* path, but not reliably the
  shortest one.
- **Each word is only ever enqueued the first time it's
  discovered.** Since BFS processes shorter paths before longer
  ones, the first path to reach any given word is already optimal
  for that word - revisiting it later with a longer path could
  never improve on that, so marking it visited immediately avoids
  redundant exploration without losing any shorter path.
- **The end word must be present in the word list, but the start
  word does not need to be.** A real puzzle typically starts from
  a given word that isn't itself part of the allowed dictionary
  (you're transforming *into* valid words), but the ladder has to
  actually terminate on a word from that list - otherwise "reaching
  the end word" wouldn't mean anything within the given vocabulary.

## Usage

```python
from word_ladder_solver import shortest_transformation

shortest_transformation("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
# ['hit', 'hot', 'dot', 'dog', 'cog']
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: the classic "hit" to
"cog" textbook example, a missing target word correctly reporting
`None`, a larger word bank with multiple possible routes, and 300
random small vocabularies all producing genuinely valid ladders (or
correctly reporting none exists).

- `test_many_random_vocabularies_produce_valid_ladders_or_correctly_report_none`
  and the demo's larger-scale version are the strongest available
  correctness checks - confirming every returned path actually
  starts and ends where it should, uses only words from the given
  list, and changes exactly one letter at each step.

## Known limitations

- Only single-letter *substitutions* are considered (changing one
  letter while keeping the same word length); this does not handle
  insertions or deletions that would change a word's length between
  steps.
- When multiple shortest paths of the same minimum length exist,
  this returns only one of them (determined by iteration order over
  the alphabet), not all of them.
