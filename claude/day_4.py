"""Day 4: Perilous Pier. Shortest repeating instruction list that prints a barcode."""
from _inputs import read


def fits(barcode: str, period: int) -> bool:
    """Every position i is printed by instruction i % period, so each of those
    strided slices may contain at most one readable colour."""
    return all(len(set(barcode[start::period]) - {"?"}) <= 1 for start in range(period))


def shortest_program(barcode: str) -> int:
    return next(p for p in range(1, len(barcode) + 1) if fits(barcode, p))


if __name__ == "__main__":
    sample = read(4, "sample_input.txt").split()
    assert [shortest_program(b) for b in sample] == [3, 2, 5, 4, 1, 1]

    joined = ("rro?? ?g ?g??? ??r????? ??g? ?? yy?v?o ???v b?g?? ?y??v?or "
              "????r?o ?? ????? ?r??v?r").replace(" ", "")
    assert shortest_program(joined) == 16

    barcodes = read(4).split()
    print("Part 1:", sum(map(shortest_program, barcodes)))
    print("Part 2:", shortest_program("".join(barcodes)))
