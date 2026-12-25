"""A domino chain solver - built from scratch - finds an ordering
of a given set of domino tiles into a single valid chain, where
every tile's touching end matches the end of the tile before it,
flipping tiles as needed, using every tile exactly once.

## Why a tile can be placed in either orientation

A domino tile `(a, b)` is physically the same object as `(b, a)` -
it can be flipped before being placed, so the solver always tries
both orientations of an unused tile against the open end of the
chain, rather than only its given orientation. The one exception
that needs no special handling is a "double" tile like `(4, 4)`,
where both orientations are identical, so only one needs to be
tried (an easy case to overlook, since trying both wastes no
correctness, only a little redundant work).

## Why the search always extends from the chain's open end

A domino chain, once started, has exactly one place a new tile can
attach: the pip value at its current loose end (the very first tile
placed has two loose ends, but every tile placed after that only
ever has one). So after the first tile, the search doesn't ask
"where could this next tile go" - it asks "which unused tile has an
end matching this one specific number", directly reflecting how a
domino chain can only ever grow in one direction at a time once
started.

## Why no solution exists for some sets of tiles (even some that
"feel" like they should fit)

Picturing each distinct pip value as a node and each domino tile as
an edge between the two pip values it carries, a full chain through
every tile is exactly an Eulerian path in that graph - a path using
every edge exactly once. Such a path exists only if at most two pip
values have an odd number of tiles touching them (their edge
"degree"); three or more odd-degree pip values makes a full chain
impossible, no matter how the tiles are ordered.
"""

from __future__ import annotations

__all__ = ["solve"]


def solve(tiles):
    """`tiles` is a list of `(a, b)` pip-value pairs. Returns an
    ordered list of tiles (each possibly flipped from its input
    orientation) forming one valid chain using every tile, or
    `None` if no such chain exists."""
    n = len(tiles)
    used = [False] * n
    chain = []

    def backtrack():
        if len(chain) == n:
            return True

        if not chain:
            for i in range(n):
                orientations = [tiles[i]] if tiles[i][0] == tiles[i][1] else [tiles[i], tiles[i][::-1]]
                for tile in orientations:
                    used[i] = True
                    chain.append(tile)
                    if backtrack():
                        return True
                    chain.pop()
                    used[i] = False
            return False

        open_end = chain[-1][1]
        for i in range(n):
            if used[i]:
                continue
            a, b = tiles[i]
            candidates = []
            if a == open_end:
                candidates.append((a, b))
            if b == open_end and a != b:
                candidates.append((b, a))

            for tile in candidates:
                used[i] = True
                chain.append(tile)
                if backtrack():
                    return True
                chain.pop()
                used[i] = False

        return False

    if backtrack():
        return list(chain)
    return None
