from typing import List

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

        print(f"Forest Map{fm=}  \n contains {num_squares_found} squares")