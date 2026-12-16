"""Day 5: Rhythmic Factory. Every number a fancy microwave can display."""
import re
from typing import Callable

Button = Callable[[int], int]


def make_button(label: str) -> Button:
    """Turn a label such as '[*9]' or '[1->9]' into a function on the display."""
    if label == "oct":
        return lambda n: int(f"{n:o}")
    if label == "bksp":
        return lambda n: n // 10
    if m := re.fullmatch(r"(\d+)->(\d+)", label):
        old, new = m.groups()
        return lambda n: int(str(n).replace(old, new))
    if label.startswith("*"):
        return lambda n, k=int(label[1:]): n * k
    if label.startswith("/"):
        return lambda n, k=int(label[1:]): n // k
    return lambda n: int(f"{n or ''}{label}")        # append digits; 0 is replaced


def parse(panel: str) -> list[Button]:
    return [make_button(label) for label in re.findall(r"\[(.*?)\]", panel)]


def reachable(panel: str, max_presses: float = float("inf"), limit: float = float("inf")) -> set[int]:
    """Breadth-first search outwards from 0, one button press per layer.

    A press that would push the display past `limit` does nothing, so it adds
    nothing new and can simply be skipped.
    """
    buttons = parse(panel)
    seen = frontier = {0}
    presses = 0
    while frontier and presses < max_presses:
        frontier = {v for n in frontier for press in buttons
                    if (v := press(n)) <= limit and v not in seen}
        seen = seen | frontier
        presses += 1
    return seen


if __name__ == "__main__":
    example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert sum(reachable(example, max_presses=3)) == 4268
    assert sum(reachable(example, limit=9999)) == 35332647

    panel = "[0->9] [bksp] [1->9] [/2] [oct] [3] [2] [*9] [*5]"
    print("Part 1:", sum(reachable(panel, max_presses=3)))
    print("Part 2:", sum(reachable(panel, limit=9999)))
