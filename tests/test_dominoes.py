from collections import Counter

from dominoes_solver import solve


def _normalize(tile):
    return tuple(sorted(tile)) if tile[0] != tile[1] else tile


def _validate_chain(chain, original_tiles):
    if chain is None:
        return False
    for i in range(len(chain) - 1):
        if chain[i][1] != chain[i + 1][0]:
            return False
    chain_counts = Counter(_normalize(t) for t in chain)
    original_counts = Counter(_normalize(t) for t in original_tiles)
    return chain_counts == original_counts


class TestSolvableChains:
    def test_a_simple_already_aligned_chain_is_solved(self):
        tiles = [(1, 2), (2, 3), (3, 4)]
        assert _validate_chain(solve(tiles), tiles)

    def test_a_chain_requiring_tile_flips_is_still_solved(self):
        tiles = [(2, 1), (3, 2), (4, 3)]
        assert _validate_chain(solve(tiles), tiles)

    def test_a_chain_including_a_double_tile_is_solved(self):
        tiles = [(1, 1), (1, 2), (2, 3)]
        assert _validate_chain(solve(tiles), tiles)


class TestUnsolvableSets:
    def test_a_set_with_four_odd_degree_pip_values_is_unsolvable(self):
        """0 touches three tiles (degree 3, odd); 1, 2, and 3 each
        touch exactly one tile (degree 1, odd) - 4 odd-degree pip
        values means no Eulerian path, and therefore no valid
        domino chain, can exist through all three tiles."""
        tiles = [(0, 1), (0, 2), (0, 3)]
        degree = Counter()
        for a, b in tiles:
            degree[a] += 1
            degree[b] += 1
        assert sum(1 for d in degree.values() if d % 2 == 1) == 4
        assert solve(tiles) is None
