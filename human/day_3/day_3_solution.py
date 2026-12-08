from typing import List
from itertools import combinations

def find_tree_squares_in_forest_map(fm: List) -> int:
    num_squares_found = 0
    fm_height = len(fm)

    for i in range(fm_height):
        for j in range(len(fm[i])):

            # must not expand past the edge
            max_offset = min(fm_height - i, len(fm[i]) - j)

            for offset in range(1, max_offset):
                if j + offset >= len(fm[i + offset]):
                    continue

                top_left = fm[i][j]
                top_right = fm[i][j + offset]
                bottom_left = fm[i + offset][j]
                bottom_right = fm[i + offset][j + offset]

                if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
                    # print(f"Found a square at ({i}, {j}) with offset {offset}")
                    num_squares_found += 1


    return num_squares_found

def find_squares_with_rotation(forest_map: List[str]) -> int:
    """Count squares formed by four trees, including rotated squares."""
    # Coordinates are (column, row), with rows increasing down the map.
    tree_positions = {
        (column, row_index)
        for row_index, row in enumerate(forest_map)
        for column, cell in enumerate(row)
        if cell == '#'
    }

    unique_squares = set()

    # Any pair of trees could be the endpoints of a square's side.
    for (start_x, start_y), (end_x, end_y) in combinations(tree_positions, 2):
        side_dx = end_x - start_x
        side_dy = end_y - start_y

        # Swapping the offsets and negating one gives a perpendicular side
        # of the same length. Try both sides of the chosen tree pair.
        perpendicular_offsets = [
            (-side_dy, side_dx),
            (side_dy, -side_dx),
        ]
        for offset_x, offset_y in perpendicular_offsets:
            opposite_start = (start_x + offset_x, start_y + offset_y)
            opposite_end = (end_x + offset_x, end_y + offset_y)

            if opposite_start in tree_positions and opposite_end in tree_positions:
                # Each side can discover the same square. An unordered,
                # immutable set of corners identifies it only once.
                unique_squares.add(frozenset({
                    (start_x, start_y), (end_x, end_y),
                    opposite_start, opposite_end,
                }))

    return len(unique_squares)


if __name__ == '__main__':

    # Part 1 - Sample Data
    forest_maps = []
    with open("sample_input.txt", "r") as file:
        current_map = []
        for line in file:
            row = line.strip()
            if row:
                current_map.append(row)
            elif current_map:
                forest_maps.append(current_map)
                current_map = []

        if current_map:
            forest_maps.append(current_map)

    print(f"Forest Maps ingested: {forest_maps}")


    for fm in forest_maps:
        # now we loop through the maps and try a brute force method first to at least get some
        # idea on small data sets if the algorithm is working

        num_squares_found = find_tree_squares_in_forest_map(fm)

        print(f"Forest Map{fm=} contains {num_squares_found} squares")


    # Part 1 - Full Data

    forest_maps = []
    with open("full_input.txt", "r") as file:
        current_map = []
        for line in file:
            row = line.strip()
            if row:
                current_map.append(row)
            elif current_map:
                forest_maps.append(current_map)
                current_map = []

        if current_map:
            forest_maps.append(current_map)

    print(f"Forest Maps ingested: {forest_maps}")

    for fm in forest_maps:
        # now we loop through the maps and try a brute force method first to at least get some
        # idea on small data sets if the algorithm is working

        num_squares_found = find_tree_squares_in_forest_map(fm)

        print(f"Forest Map {fm=}  \n contains {num_squares_found} squares")

        num_squares_rotation_allowed = find_squares_with_rotation(fm)
        print(f"Forest Map {fm=}  \n contains {num_squares_rotation_allowed} squares [with rotation allowed]")