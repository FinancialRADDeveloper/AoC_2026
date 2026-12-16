from collections import defaultdict
from typing import List, DefaultDict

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
    print(f"{connections=}")
    pass