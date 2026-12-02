
from typing import List
import math
from collections import Counter

def get_most_common_ids(input_ids: List, num_ids: int) -> List:

    # n most common distinct ids
    n_most_common_ids = [val for val, _ in Counter(input_ids).most_common(num_ids)]

    return n_most_common_ids

def get_least_common_ids(input_ids: List, num_ids: int) -> List:

    n_least_common_ids = [val for val, _ in Counter(input_ids).most_common()[:-num_ids-1:-1]]

    return n_least_common_ids


if __name__ == '__main__':


    # Part 1

    # test solution
    # get the ids from the input file
    with open('sample_input.txt', 'r') as f:
        input_ids = [int(line.strip()) for line in f.readlines()]

    answer_for_sample_data = math.prod(get_most_common_ids(input_ids, 3))
    print(f'Sample 3 most common Answer: {answer_for_sample_data}')

    # full solution
    # get the ids from the input file
    with open('full_input.txt', 'r') as f:
        input_ids = [int(line.strip()) for line in f.readlines()]

    answer_for_full_data = math.prod(get_most_common_ids(input_ids, 3))
    print(f'Full 3 most common Answer: {answer_for_full_data}')


    # Part 2

    # test solution
    # get the ids from the input file
    with open('sample_input.txt', 'r') as f:
        input_ids = [int(line.strip()) for line in f.readlines()]

    answer_for_sample_data = math.prod(get_least_common_ids(input_ids, 3))
    print(f'Sample 3 least common Answer: {answer_for_sample_data}')

    # full solution
    # get the ids from the input file
    with open('full_input.txt', 'r') as f:
        input_ids = [int(line.strip()) for line in f.readlines()]

    answer_for_full_data = math.prod(get_least_common_ids(input_ids, 3))
    print(f'Full 3 least common Answer: {answer_for_full_data}')

