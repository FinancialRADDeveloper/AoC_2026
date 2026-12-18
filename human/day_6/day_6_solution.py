from collections import defaultdict, deque
from math import sqrt
from typing import List, DefaultDict, Dict


def find_corners(light_connections: Dict[str, set]) -> List[str]:

    # find the connections with only 2 edges, these are the corners.
    # edges have 3, internal nodes have 4
    corners = [k for k, v in light_connections.items() if len(v) == 2]

    if len(corners) != 4:
        raise ValueError(f"Input Grid does not have 4 corners: {corners}")

    return corners

def reorder_light_matrix(light_connections: Dict[str, set], corner_light_ids: List[str]) -> Dict[str, tuple]:



    # first how big is this grid
    side_len = int(sqrt(len(light_connections)))
    # take the first corner, run BFS to find the next corner

    start_corner = corner_light_ids[0]

    bfs_for_corner = bfs(light_connections, start_corner)

    # we are looking for nodes that are both side_len - 1 away and also marked as a corner.
    # i.e. the other two corners that are not the diagonally opposite corner

    corner_candidates = [k for k, v in bfs_for_corner.items() if v == side_len - 1]

    real_corners = [i for i in corner_candidates if i in corner_light_ids]

    other_corner = real_corners[0]

    bfs_for_other_corner = bfs(light_connections, other_corner)

    # steps from corner A = row + col, steps from corner B = row + (side_len - 1 - col)
    # so we can solve for the row and col of every light in our own frame (corner A is 0,0)
    light_positions = {}

    for light, steps_from_a in bfs_for_corner.items():
        steps_from_b = bfs_for_other_corner[light]

        row = (steps_from_a + steps_from_b - (side_len - 1)) // 2
        col = (steps_from_a - steps_from_b + (side_len - 1)) // 2

        light_positions[light] = (row, col)

    # ensure we have the right co-ords for the middle light
    central_light_id = calculate_central_light_id(light_connections)

    if light_positions[central_light_id] != (side_len // 2, side_len // 2):
        raise ValueError(f"Middle light {central_light_id} is not in the middle: {light_positions[central_light_id]}")

    return light_positions


def fit_to_anchors(light_positions: Dict[str, tuple], anchors: Dict[str, tuple]) -> Dict[str, tuple]:

    # our frame could be flipped or rotated compared to the real map, so try all 8
    # orientations and keep the one that puts the anchor lights where the puzzle says
    side_len = int(sqrt(len(light_positions)))
    last = side_len - 1

    orientations = [
        lambda r, c: (r, c),
        lambda r, c: (r, last - c),
        lambda r, c: (last - r, c),
        lambda r, c: (last - r, last - c),
        lambda r, c: (c, r),
        lambda r, c: (c, last - r),
        lambda r, c: (last - c, r),
        lambda r, c: (last - c, last - r),
    ]

    first_anchor_id, (first_x, first_y) = next(iter(anchors.items()))

    for orient in orientations:

        # the shift that moves the first anchor onto its required coords
        row, col = orient(*light_positions[first_anchor_id])
        shift_x, shift_y = first_x - row, first_y - col

        map_positions = {}
        for light, (r, c) in light_positions.items():
            new_r, new_c = orient(r, c)
            map_positions[light] = (new_r + shift_x, new_c + shift_y)

        # does this orientation also put the other anchors in the right place?
        if all(map_positions[light_id] == xy for light_id, xy in anchors.items()):
            return map_positions

    raise ValueError("No orientation fits the anchor lights")


def bfs(light_connections: Dict[str, set], start: str) -> Dict[str, int]:

    distance = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for light in light_connections[current]:
            if light not in distance:
                distance[light] = distance[current] + 1
                queue.append(light)

    return distance


def calculate_central_light_id(light_connections: Dict[str, set]):

    # now we need to loop through and work out som e sort of algorithm for
    # centrality or eccentricity

    # so here we need to run BFS on each light

    max_distance = {}


    for lc in light_connections:

        # print(f"{lc=}")
        bfs_for_light = bfs(light_connections, lc)
        # find the max distance  from this and keep tally
        max_distance[lc] = max(bfs_for_light.values())

        # print(f"{bfs_for_light=}")


    # once we have done this the light with the smallest maximal distance should be the
    # "most central"
    most_central_light_id = min(max_distance, key=max_distance.get)

    return most_central_light_id

def calculate_light_connections(input_data: List) -> DefaultDict[str, set]:

    light_connections: DefaultDict[str, set] = defaultdict(set)

    for line in input_data:

        # print(f"{line=}")
        data = line.split("-")
        connected_lights = data[1].split(",")

        # print(f"{data=}")
        light_id = data[0]

        connections = light_connections[light_id]
        # print(f"light_connections before: {light_connections}")
        connections.update(connected_lights)
        light_connections[light_id] = connections
        # print(f"light_connections after part 1 update: {light_connections}")

        # print(f"Starting Part two update - where the lights are connected unidirectionally")
        # looks like we also need to update the unidirectional connection so look at the elements of the
        for cl in connected_lights:
            light_connections[cl].add(light_id)


    return light_connections


if __name__ == '__main__':


    # Part 1

    # test solution
    # get the ids from the input file
    with open('sample_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    connections = calculate_light_connections(input_data)
    # print(f"{connections=}")

    central_light_id = calculate_central_light_id(light_connections=connections)

    print(f"{central_light_id=}")

    sample_corners = find_corners(light_connections=connections)

    ordered_lm = reorder_light_matrix(light_connections=connections, corner_light_ids=sample_corners)

    sample_anchors = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    sample_map = fit_to_anchors(ordered_lm, sample_anchors)
    print(f"Sample light 7 (expect (12, 22)): {sample_map['7']}")

    pass

    # full data
    # get the ids from the input file
    with open('full_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    connections = calculate_light_connections(input_data)
    # print(f"{connections=}")

    central_light_id = calculate_central_light_id(light_connections=connections)

    print(f"{central_light_id=}")

    # Part II

    full_corners = find_corners(light_connections=connections)

    full_ordered_lm = reorder_light_matrix(light_connections=connections, corner_light_ids=full_corners)

    full_anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    full_map = fit_to_anchors(full_ordered_lm, full_anchors)
    print(f"Light 2026 is at: {full_map['2026']}")

