from collections import defaultdict, deque
from typing import List, DefaultDict, Dict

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

    # full data
    # get the ids from the input file
    with open('full_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    connections = calculate_light_connections(input_data)
    # print(f"{connections=}")

    central_light_id = calculate_central_light_id(light_connections=connections)

    print(f"{central_light_id=}")
