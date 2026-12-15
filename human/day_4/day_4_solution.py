UNKNOWN_COLOUR = '?'


def create_empty_columns(number_of_instructions: int) -> list[set[str]]:
    """
    One column per instruction. Each column collects the known colours that
    instruction would be forced to print.
    """
    columns = []
    for _ in range(number_of_instructions):
        columns.append(set())
    return columns


def assign_barcode_to_columns(barcode: str, number_of_instructions: int) -> list[set[str]]:
    """
    The printer repeats its instructions, so the character at position i is
    printed by instruction (i % number_of_instructions).
    Unreadable characters can be any colour, so they are ignored.
    """
    columns = create_empty_columns(number_of_instructions)

    for position, colour in enumerate(barcode):
        if colour == UNKNOWN_COLOUR:
            continue

        column_index = position % number_of_instructions
        columns[column_index].add(colour)

    return columns


def has_conflicting_colours(columns: list[set[str]]) -> bool:
    """A column with more than one known colour needs an instruction to print two colours."""
    for column in columns:
        if len(column) > 1:
            return True
    return False


def can_print_barcode(barcode: str, number_of_instructions: int) -> bool:
    columns = assign_barcode_to_columns(barcode, number_of_instructions)
    return not has_conflicting_colours(columns)


def find_minimum_instructions(barcode: str) -> int:
    """
    Try the smallest number of instructions first, so the first one that
    works is the minimum. Using one instruction per character always works,
    so this always finds an answer.
    """
    for number_of_instructions in range(1, len(barcode) + 1):
        if can_print_barcode(barcode, number_of_instructions):
            return number_of_instructions

    raise ValueError(f"No valid instruction count found for barcode: {barcode!r}")


def read_barcodes(file_name: str) -> list[str]:
    barcodes = []
    with open(file_name, 'r') as input_file:
        for line in input_file:
            barcode = line.strip()
            if barcode:
                barcodes.append(barcode)
    return barcodes

def read_barcodes_into_single_barcode(file_name: str) -> list[str]:
    full_barcode = ''
    with open(file_name, 'r') as input_file:
        for line in input_file:
            barcode = line.strip()
            if barcode:
                full_barcode += barcode
    return full_barcode


def calculate_total_instructions(barcodes: list[str]) -> int:
    total_instructions = 0
    for barcode in barcodes:
        total_instructions += find_minimum_instructions(barcode)
    return total_instructions


if __name__ == '__main__':
    # Part 1
    barcodes = read_barcodes('sample_input.txt')
    print(f"Total instructions: {calculate_total_instructions(barcodes)}")


    full_barcodes = read_barcodes('full_input.txt')
    print(f"Total instructions: {calculate_total_instructions(full_barcodes)}")

    # Part 2
    # We need to remove the new lines

    full_joined_barcode = read_barcodes_into_single_barcode('full_input.txt')
    # here we can skip the looping and just run the algo on the one full barcode we created.
    print(f"Total instructions: {find_minimum_instructions(full_joined_barcode)}")