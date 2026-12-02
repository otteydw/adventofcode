import argparse
import pathlib
from collections import Counter

# from itertools import cycle

REPEATING_PATTERN = "roygbv"
FIRST_LETTER = REPEATING_PATTERN[0]
REPEATING_PATTERN_SIZE = len(REPEATING_PATTERN)


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


# def parse(puzzle_input: str) -> list[str]:
#     return [line for line in puzzle_input.splitlines()]


def parse(puzzle_input: str) -> str:
    return puzzle_input.splitlines()[0]


# def is_after(current_position: int, check_letter: str) -> bool:
#     """ Return true if the letter we want exists after our current position in the repeating pattern """
#     return check_letter in REPEATING_PATTERN[current_position+1:]


def distance_between(a: str, b: str) -> int:
    a_pos = REPEATING_PATTERN.index(a)
    b_pos = REPEATING_PATTERN.index(b)

    if a_pos == b_pos:
        distance = REPEATING_PATTERN_SIZE
    elif a_pos < b_pos:
        distance = b_pos - a_pos
    elif b == FIRST_LETTER:
        distance = REPEATING_PATTERN_SIZE - a_pos
    else:
        distance = REPEATING_PATTERN_SIZE - a_pos + distance_between(FIRST_LETTER, b)

    return distance


def part1(data: str) -> int:
    total_distance = 0
    current_letter = FIRST_LETTER
    for instruction in data:
        total_distance += distance_between(current_letter, instruction)
        current_letter = instruction
    return total_distance


def part2(data: str) -> int:
    counts = Counter(data)
    # print(counts)
    # total_distance = 0
    # previous_letter = 'r'
    # for letter, count in counts.items():
    #     if letter == 'r':
    #         total_distance += REPEATING_PATTERN_SIZE * (count - 1)
    #     else:
    #         total_distance += REPEATING_PATTERN_SIZE * (count - 1) + distance_between(previous_letter, letter)
    #         previous_letter = letter
    pattern_by_distance = FIRST_LETTER + REPEATING_PATTERN[:0:-1]
    # print(pattern_by_distance)
    new_data = ""
    for letter in pattern_by_distance:
        new_data += letter * counts[letter]
    # print(f"new data = {new_data}")
    return part1(new_data)


def solve(puzzle_input: str) -> tuple[int | None, int | None]:
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solve1 = True
    solve2 = True
    solution1 = part1(data) if solve1 else None
    solution2 = part2(data) if solve2 else None

    return solution1, solution2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Solve Advent of Code puzzles")
    parser.add_argument("files", nargs="+", help="Input files to process")
    args = parser.parse_args()

    for path in args.files:
        print(f"{path}:")
        puzzle_input = load_input(path)
        solutions = solve(puzzle_input)
        for solution_number, solution in enumerate(solutions, start=1):
            print(f"Solution {solution_number}: {str(solution)}")
