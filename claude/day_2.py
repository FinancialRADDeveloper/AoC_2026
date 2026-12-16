"""Day 2: Fulminating Farmland. A robot hops round a repeating r-o-y-g-b-v track."""
from collections import Counter

from _inputs import read

TRACK = "roygbv"


def hop(src: str, dst: str) -> int:
    """Steps forward from one colour to the next waypoint of another (1 to 6)."""
    return (TRACK.index(dst) - TRACK.index(src) - 1) % len(TRACK) + 1


def distance(program: str, start: str = "r") -> int:
    return sum(hop(a, b) for a, b in zip(start + program, program))


def longest_rearrangement(program: str, start: str = "r") -> str:
    """Greedy: always jump to the remaining colour that is furthest away.

    Once on a colour, repeating it costs a full lap (6), the maximum possible,
    so each colour is used up in one block before moving on.
    """
    remaining = Counter(program)
    here, order = start, []
    while remaining:
        here = max(remaining, key=lambda colour: hop(here, colour))
        order.append(here * remaining.pop(here))
    return "".join(order)


if __name__ == "__main__":
    for program, expected in [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]:
        assert distance(program) == expected
    for program, expected in [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55),
                              ("roygbvroygbvroygbv", 103)]:
        assert distance(longest_rearrangement(program)) == expected

    program = read(2).strip()
    print("Part 1:", distance(program))
    print("Part 2:", distance(longest_rearrangement(program)))
