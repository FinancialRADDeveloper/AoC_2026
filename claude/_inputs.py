"""Shared input loading: the puzzle inputs live beside Alan's own solutions in human/."""
from pathlib import Path

HUMAN = Path(__file__).resolve().parent.parent / "human"


def read(day: int, name: str = "full_input.txt") -> str:
    return (HUMAN / f"day_{day}" / name).read_text()
