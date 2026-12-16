import itertools
import random
from typing import Dict, List

def calculate_possible_combinations(available_fancy_buttons: str,
                                    max_button_presses: int) -> Dict:

    # here I dont think we initially need to over think this.

    # we take all the buttons and try to loop through what can be pressed 3 times and
    # keep a tally of the presses and the dict key of the number produced.

    # if we hit a collision I don't think that matters?
    # first we break up the instruction set into its component parts
    avail_buttons = (available_fancy_buttons.split(" "))

    # I guess we start by working out what are the combinations in the list
    # max = 3 in this case?
    # so we say we can do a combination of.

    all_possible_presses = []

    for i in range(max_button_presses + 1):

        for seq in itertools.product(avail_buttons, repeat=i):
            print(f"{seq=} for {i=}")
            all_possible_presses.append(seq)


    return all_possible_presses


def apply_combination(combination: List) -> int:

    val = 0

    for item in combination:
        val = apply_transformation(val, item)

    return val


def apply_transformation(start_val: int, instruction: str) -> int:

    """

    [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
    [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
    [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
    [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
    [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
    [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

    ok, so initially

    :param start_num:
    :param instruction:
    :return:
    """

    # ok, now we need to go through

    new_val = 0

    if not isinstance(start_val, int):
        start_val = int(start_val)

    match instruction:


        case "[oct]":
            new_val = int(oct(start_val)[2:])

        case "[bksp]":
            new_val = str(start_val)

            if len(new_val) == 1:
                new_val = 0
            else:
                new_val = int(new_val[:-1])

        case mult if mult.startswith("[*"):
            new_val = start_val *  int(instruction[2:-1])

        case div if div.startswith("[/"):
            new_val = int(start_val) // int(instruction[2:-1])

        case app if app[1:-1].isdigit():

            val_to_append = app[1:-1]

            if start_val == 0:
                new_val = val_to_append
            else:
                new_val = int(str(start_val) + val_to_append)

        case repl if repl[1:-1].split("->"):

            x = repl[1:-1].split("->")
            new_val = int(str(start_val).replace(x[0], x[1]))
            pass
        case _:
            # print(f"Instruction: {instruction} not yet implemented")
            raise ValueError(f"Instruction: {instruction} not recognised")

    return int(new_val)


if __name__ == '__main__':


    # Part 1

    # test solution

    input_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    MAX_BUTTON_PRESSES = 3

    combinations = calculate_possible_combinations(available_fancy_buttons=input_data,
                                                   max_button_presses=MAX_BUTTON_PRESSES)


    vals_dict = {}

    for comb in combinations:

        val = apply_combination(comb)

        current_combinations = vals_dict.get(val, [])
        current_combinations.append(comb)

        vals_dict[val] = current_combinations

    vals_dict_sorted = dict(sorted(vals_dict.items()))

    print(f"{vals_dict_sorted=}")

    sum_of_keys = sum(vals_dict.keys())

    print(f"{sum_of_keys=}")


    # Part 1 Proper Input

    input_data = "[0->9] [bksp] [1->9] [/2] [oct] [3] [2] [*9] [*5]"
    MAX_BUTTON_PRESSES = 3

    combinations = calculate_possible_combinations(available_fancy_buttons=input_data,
                                                   max_button_presses=MAX_BUTTON_PRESSES)


    vals_dict = {}

    for comb in combinations:

        val = apply_combination(comb)

        current_combinations = vals_dict.get(val, [])
        current_combinations.append(comb)

        vals_dict[val] = current_combinations

    vals_dict_sorted = dict(sorted(vals_dict.items()))

    print(f"{vals_dict_sorted=}")

    sum_of_keys = sum(vals_dict.keys())

    print(f" Proper {sum_of_keys=}")


    # Part Two

    """
    
    Here we need to start thinking about building a frontier as the problem has been 
    expanded to something either nearly impossible to brute force or would be considered 
    very silly to attempt. 
    
    Instead of looking at possible combinations ahead of time and iterating on that ( tut tut 
    for round one ) we need to think about building out all possible presses at each stage 
    where we know what was pressed before and we start thinking of new sets of data rather 
    than collissions on tve values produced in a dict 
    
    """

    found_vals = {0}
    # we start off with zero as that is the default value on the screen
    frontier = {0}

    input_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    buttons = input_data.split(" ")

    while frontier:

        # we need to see if the next set of button presses from the previous frontier leads to anything new
        next_frontier = set()

        for value in frontier:

            for button in buttons:
                res = apply_transformation(start_val=value, instruction=button)

                if res <= 9999:

                    if res not in found_vals:
                        found_vals.add(res)
                        next_frontier.add(res)


        frontier = next_frontier

        print(f"{len(frontier)}")

    answer = sum(found_vals)

    # print(f"All values found: {found_vals}")
    print(f"Sum: {answer}")


    found_vals = {0}
    # we start off with zero as that is the default value on the screen
    frontier = {0}

    input_data = "[0->9] [bksp] [1->9] [/2] [oct] [3] [2] [*9] [*5]"
    buttons = input_data.split(" ")

    while frontier:

        # we need to see if the next set of button presses from the previous frontier leads to anything new
        next_frontier = set()

        for value in frontier:

            for button in buttons:
                res = apply_transformation(start_val=value, instruction=button)

                if res <= 9999:

                    if res not in found_vals:
                        found_vals.add(res)
                        next_frontier.add(res)


        frontier = next_frontier

        print(f"{len(frontier)}")

    answer = sum(found_vals)

    # print(f"All values found: {found_vals}")
    print(f"Sum Part II : {answer}")
