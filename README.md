# dominoes-solver

A domino chain solver - built entirely from scratch - finds an
ordering of a given set of domino tiles into a single valid chain,
where every tile's touching end matches the end before it, flipping
tiles as needed, using every tile exactly once.

## Decisions worth knowing

- **A tile can be placed in either orientation**: `(a, b)` is
  physically the same tile as `(b, a)`, so the solver tries both
  orientations against the chain's open end - except for a
  "double" like `(4, 4)`, where both orientations are identical, so
  only one needs trying.
- **The search always extends from the chain's open end**: once
  started, a domino chain only ever has one place a new tile can
  attach - the pip value at its current loose end - so the search
  asks "which unused tile has an end matching this specific
  number", directly reflecting how the chain can only grow in one
  direction at a time.
- **Why some tile sets have no solution at all**: treating each pip
  value as a node and each tile as an edge, a full chain through
  every tile is exactly an Eulerian path - which exists only if at
  most two pip values have an odd number of tiles touching them.
  Three or more odd-degree pip values makes a full chain impossible
  no matter the ordering, a real mathematical property of the tile
  set, not a solver shortcoming.

## Usage

```python
from dominoes_solver import solve

solve([(5, 2), (2, 2), (3, 5), (6, 3), (2, 6), (1, 2)])
# [(2, 5), (5, 3), (3, 6), (6, 2), (2, 2), (2, 1)]
```

## Tests

`pytest` (4 tests, including a double-tile case and the odd-degree
unsolvability proof) plus an end-to-end demo: a scrambled 6-tile
hand successfully chained, a hand with two double tiles, and a
hand independently confirmed (via pip-value degree counting) to
have more than 2 odd-degree nodes and therefore no valid chain.

- `test_a_set_with_four_odd_degree_pip_values_is_unsolvable` is the
  strongest available correctness check for the unsolvable side -
  it independently computes each pip value's degree and confirms
  the mathematical precondition for unsolvability actually holds,
  rather than just trusting the solver's own verdict.

## Known limitations

- Plain backtracking, not the faster Eulerian-path-specific
  algorithm (Hierholzer's algorithm) that the underlying graph
  structure would support - fine for hand-sized tile sets (a dozen
  or so tiles) but would be slow for a full double-nine or
  double-twelve domino set.
- Finds one valid chain, not every possible valid ordering - a tile
  set can often be chained in multiple distinct valid orders.
