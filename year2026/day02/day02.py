import argparse
import pathlib

# from itertools import cycle

REPEATING_PATTERN = "roygbv"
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
    elif b == "r":
        distance = REPEATING_PATTERN_SIZE - a_pos
    else:
        # distance = distance_between(a, "v") + 1 + distance_between("r", b)
        distance = REPEATING_PATTERN_SIZE - a_pos + distance_between("r", b)

    # if a_pos < b_pos:
    #     distance = b_pos - a_pos
    # # elif: a_pos == b_pos:
    # #     distance = REPEATING_PATTERN_SIZE
    # else:
    #     distance = REPEATING_PATTERN_SIZE - 1 - a_pos

    print(f"Distance between {a} and {b} == {distance}")
    return distance


# def part1(data: list[str]) -> int:  # type: ignore[empty-body]
def part1(data: str) -> int:
    total_distance = 0
    # current_pattern_position=0
    current_letter = "r"
    for instruction in data:
        total_distance += distance_between(current_letter, instruction)
        current_letter = instruction
    return total_distance

    # def part1(data: str) -> int:
    #     total_distance = 0
    #     my_cycle = cycle(REPEATING_PATTERN)
    #     for instruction in cycle(REPEATING_PATTERN):

    return total_distance


def part2(data: str) -> int:  # type: ignore[empty-body]
    pass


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
