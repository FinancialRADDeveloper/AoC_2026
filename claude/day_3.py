"""Day 3: Foggy Forest. Count squares whose four corners are all trees."""
from itertools import permutations

from _inputs import read

Point = tuple[int, int]


def trees(grid: str) -> set[Point]:
    return {(x, y)
            for y, row in enumerate(grid.splitlines())
            for x, cell in enumerate(row) if cell == "#"}


def count_squares(forest: set[Point], rotated: bool = True) -> int:
    """Treat every ordered pair of trees as one side, walked clockwise.

    Turning that side through 90 degrees gives the other two corners. A square
    has four sides, so it is found exactly four times: divide by 4.
    For part 1 we keep only sides that run along the grid.
    """
    found = 0
    for (x1, y1), (x2, y2) in permutations(forest, 2):
        dx, dy = x2 - x1, y2 - y1
        if not rotated and dx and dy:
            continue
        if (x2 - dy, y2 + dx) in forest and (x1 - dy, y1 + dx) in forest:
            found += 1
    return found // 4


if __name__ == "__main__":
    samples = [trees(block) for block in read(3, "sample_input.txt").split("\n\n")]
    # The sixth sample map in human/day_3 is missing its middle row, so it holds 1 square, not 2.
    assert [count_squares(s, rotated=False) for s in samples] == [1, 1, 1, 1, 2, 1, 2, 2, 5, 30]
    assert count_squares(trees("#######\n" * 7)) == 196

    forest = trees(read(3))
    print("Part 1:", count_squares(forest, rotated=False))
    print("Part 2:", count_squares(forest))
