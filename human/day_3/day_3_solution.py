from itertools import islice


if __name__ == '__main__':

    # Part 1
    forest_maps = []
    with open("sample_input.txt", "r") as file:
        while chunk := list(islice(file, 5)):
            chunk = [line.strip() for line in chunk]
            # print(chunk)
            forest_maps.append(chunk)
            next(file, None)  # Skip the blank line, if present

    print(f"Forest Maps ingested: {forest_maps}")


    for fm in forest_maps:
        # now we loop through the maps and try a brute force method first to at least get some
        # idea on small data sets if the algorithm is working

        num_squares_found = 0
        fm_width = len(fm[0])

        for i in range(fm_width):
            for j in range(fm_width):

                # must not expand past the edge
                max_offset = min(fm_width - i, fm_width - j)

                for offset in range(1, max_offset):

                    top_left = fm[i][j]
                    top_right = fm[i][j + offset]
                    bottom_left = fm[i + offset][j]
                    bottom_right = fm[i + offset][j + offset]

                    if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
                        # print(f"Found a square at ({i}, {j}) with offset {offset}")
                        num_squares_found += 1

        print(f"Forest Map{fm=} contains {num_squares_found} squares")


