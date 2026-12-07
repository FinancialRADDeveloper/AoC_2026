from typing import List, Dict
from collections import Counter
import heapq


def calculate_distance(input_data: str, waypoint_chunk = 'roygbv') -> int:

    current_pos = 0
    cum_sum_pos = 0

    for wp in input_data:

        next_waypoint_idx = waypoint_chunk.find(wp)
        next_waypoint_distance = next_waypoint_idx - current_pos

        if next_waypoint_distance <= 0:
            next_waypoint_distance = len(waypoint_chunk) + next_waypoint_distance

        cum_sum_pos += next_waypoint_distance

        # print(f"{next_waypoint_distance=} from {wp} to {waypoint_chunk[current_pos]}, {cum_sum_pos=}")

        current_pos = next_waypoint_idx

    print(f"Final {cum_sum_pos=}")

    return cum_sum_pos




def calculate_longest_wp_programme(input_data: str, waypoint_pattern: str = 'roygbv') -> str:

    # 3rd attempt.

    # lets have the detailed pseudo code as if they was a timed exercise / pair programming


    current_wp = 'r'
    waypoint_counter = Counter(input_data)

    re_ordered_waypoints = ''

    # we are going to be deleting the points out so we should not iterate on this directly
    number_of_wp = len(waypoint_counter)

    for i in range(number_of_wp):

        print(f"{waypoint_counter=}")

        # find the biggest move from current_wp to a wp in the counter
        distances = calculate_distances_from_current_pos(current_wp, waypoint_pattern)
        print(f"{distances} before trim to only relevant")

        distances = {letter: distance for letter, distance in distances.items() if letter in waypoint_counter}

        print(f"{distances} after ")

        biggest_next_move = max(distances, key=distances.get)

        print(f"{biggest_next_move}")

        re_ordered_waypoints += biggest_next_move * waypoint_counter[biggest_next_move]
        del waypoint_counter[biggest_next_move]
        current_wp = biggest_next_move


    print(f"{re_ordered_waypoints=}")
    return re_ordered_waypoints


def calculate_longest_distance_2(input_data: str, waypoint_pattern: str = 'roygbv') -> int:

    # I realise now that we already have a working algorithm to calculate the distance.
    # The first attempt was tryingh to do two things when it didnt need to.   What it needed to do
    # was work out going through the letter set what the most efficient order would be.
    # in this case this is looknig at the input and taking the next biggest move from the list and appending
    # it to a new list until the list is gone.   then feed that back into part 1 for the total number!

    current_wp = 'r'
    waypoint_counter = Counter(input_data)

    # Psuedo code time
    # start at r, then see what the next biggest move is.   pick that and then we know that if there are any more
    # of that letter thses will be 6.  When they are depleted we need to see what the next biggest move is
    # from the previous letter, move.  if there are any more of that letter, do the same.  Do this until the counter
    # has been depleted

    reordered_instruction_set = ''

    waypoints_to_process = True

    while(waypoints_to_process):

        print(f"Waypoint under consideration: {current_wp}")

        current_pos = waypoint_chunk.find(current_wp)

        distances = calculate_distances_from_current_pos(current_wp, waypoint_pattern)

        # find the biggest "first move", then eat the rest up

        for wp, freq in waypoint_counter.items():

            # biggest move first as that is maximal, then exhaust the moves from that
            # the reason why is that the next biggest chunk on its own wouldnt include that first move so would
            # be sub-optimal. so move first, exhaust and then go again
            wp_letter = max(distances, key=distances.get)

            if wp_letter in waypoint_counter:
                # reflect a move

                distance = distances[wp_letter]
                frequency = waypoint_counter[wp_letter]
                # then look at the frequency of them, for further moves.  add them to the list
                reordered_instruction_set += wp_letter * frequency
                del waypoint_counter[wp_letter]
                break
            else:
                del distances[wp_letter]
        # move the pos to next biggest move after that, eat those, continue

        waypoints_to_process = not waypoint_counter is None

    distance =  calculate_distance(reordered_instruction_set)
    print(f"{reordered_instruction_set}, leads to a {distance=}")
    return distance

def calculate_distances_from_current_pos(current_wp: str, waypoint_chunk: str) -> Dict:
    distances = {}

    current_pos = waypoint_chunk.find(current_wp)

    for d in waypoint_chunk:

        wp_distance = waypoint_chunk.find(d)
        next_waypoint_distance = wp_distance - current_pos

        # as we are running on one array we need to wrap around and cater for the in the total ditance measure .
        if next_waypoint_distance <= 0:
            next_waypoint_distance = len(waypoint_chunk) + next_waypoint_distance

        print(f"Calculating the distance from {current_wp=} to {d} as {next_waypoint_distance} given {waypoint_chunk=}")

        # add this to the dict and carry on, we can make this more efficient later but we need the answer first,
        # then tests, then refactor
        distances[d] = next_waypoint_distance

    print(f"{distances=}")
    return distances



def calculate_longest_distance(input_data: str, waypoint_chunk = 'roygbv') -> int:

    # if we use a Counter, we will know how many of each letter we have in the waypoint instructions.
    # then we can compute the total value for the greatest distance by multiplying the frequency of each letter
    # by the distance.
    waypoint_counter = Counter(input_data)

    # now we need to calculate the weighted distance for each waypoint based on its frequency and the distance to the next waypoint in the chunk
    # we then can remove those letters from the population and then move the position to there and recalculate
    # so that we know what is the next best move, and can re-arrange the letters
    # we currently have 2 examples where we know the output and 2 where we only know the answer ( part_two_sample_input.txt )

    starting_wp  = 'r'
    cum_sum = 0

    # start off at the first position
    start_pos = waypoint_chunk[0]
    reordered_waypoints = ''

    # TODO:  We have an issue.  We need to go from the instruction set and tweak this as looping through the wp order isnt correct
    # there may be an edge case where the next move is the biggest but doesnt lead to the best overall.
    # we need to check this forst

    # the rules seem to state that we start at r always
    current_wp = 'r'

    while(len(input_data) > 0):


        print(f"Waypoint under consideration: {current_wp}")

        current_pos = waypoint_chunk.find(current_wp)

        distances = {}

        for d in waypoint_chunk:

            wp_distance = waypoint_chunk.find(d)
            next_waypoint_distance = wp_distance - current_pos

            # as we are running on one array we need to wrap around and cater for the in the total ditance measure .
            if next_waypoint_distance <= 0:
                next_waypoint_distance = len(waypoint_chunk) + next_waypoint_distance

            print(f"Calculating the distance from {wp=} to {d} as {next_waypoint_distance}")

            # add this to the dict and carry on, we can make this more efficient later but we need the answer first,
            # then tests, then refactor
            distances[d] = next_waypoint_distance

        print(f"{distances=}")


        # now we need to see what we have in the instructions
        weighted_distances = {}


        # iterating on the waypoint_count is ther wrong way around.  Instead we need to
        # loop on the waypoont chunk and if missing assign a value of zero


        for wp2 in input_data:

            distance = distances[wp2]
            frequency = waypoint_counter.get(wp2, 0)

            print(f"{distance=} {frequency=}")

            weighted_distances[wp2] = distance * frequency

        print(f"{weighted_distances=}")


        # now we pick the highest value, add it to the cumsum and also lets keep a track of the actual reordered
        # array in case we need to debug it later
        highest_key = max(weighted_distances, key=weighted_distances.get, default=None)

        distance_to_move =  weighted_distances[highest_key]
        cum_sum += distance_to_move
        reordered_waypoints += highest_key * waypoint_counter.get(highest_key, 0)


        print(f"{cum_sum=}, {reordered_waypoints=}")

        pass

if __name__ == '__main__':


    # Part 1

    # test solution
    # get the ids from the input file
    with open('sample_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    waypoint_chunk = 'roygbv'

    for input in input_data:
        travel_distance = calculate_distance(input, waypoint_chunk)
        print(f"Travel distance for {input=} is {travel_distance=}")


    # full solution
    # get the ids from the input file
    with open('full_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    waypoint_chunk = 'roygbv'

    for input in input_data:
        travel_distance = calculate_distance(input, waypoint_chunk)
        print(f"Travel distance for {input=} is {travel_distance=}")


    # Part 2


    # test solution
    # get the ids from the input file
    with open('part_two_sample_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    for wp in input_data:
        reordered_wps = calculate_longest_wp_programme(wp, waypoint_chunk)
        travel_distance = calculate_distance(reordered_wps)
        print(f"Original waypoint instructions {wp}. Re-ordered {reordered_wps} is {travel_distance=}")


    # full solution
    with open('full_input.txt', 'r') as f:
        input_data = [(line.strip()) for line in f.readlines()]

    reordered_wps = calculate_longest_wp_programme(input_data[0], waypoint_chunk)
    travel_distance = calculate_distance(reordered_wps)
    print(f"Original waypoint instructions {wp}. Re-ordered {reordered_wps} is {travel_distance=}")

