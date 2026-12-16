"""Day 1: Dusty Shed. Multiply the three most (and least) common IDs."""
from collections import Counter
from math import prod

from _inputs import read


def product_of_extremes(ids: list[int], n: int = 3, least: bool = False) -> int:
    ranked = Counter(ids).most_common()
    chosen = ranked[::-1][:n] if least else ranked[:n]
    return prod(value for value, _count in chosen)


def parse(text: str) -> list[int]:
    return [int(line) for line in text.split()]


if __name__ == "__main__":
    sample = parse(read(1, "sample_input.txt"))
    assert product_of_extremes(sample) == 186276

    ids = parse(read(1))
    print("Part 1:", product_of_extremes(ids))
    print("Part 2:", product_of_extremes(ids, least=True))
