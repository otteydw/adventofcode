import argparse
import pathlib


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> list[str]:
    return [line for line in puzzle_input.splitlines()]


def is_tree(character: str) -> bool:
    return character == "#"


def find_squares(data: list[str], start_row: int, start_column: int) -> int:
    height = len(data)
    # width = len(data[0])
    squares = 0
    candidate_columns = [
        index for index, character in enumerate(data[start_row]) if index > start_column and is_tree(character)
    ]
    # print(candidate_columns)
    # for row_number in range(start_row+1, height):
    #     if is_tree(data[row_number][start_column]):
    #         for column_number in candidate_columns:
    #             squares += 1 if is_tree(data[row_number][column_number]) else 0

    # candidate_side_lengths = [candidate_column - start_column for candidate_column in candidate_columns]
    # # print(candidate_widths)
    # for candidate_side_length in candidate_side_lengths:

    for candidate_column in candidate_columns:
        candidate_side_length = candidate_column - start_column
        candidate_row = start_row + candidate_side_length
        if (
            candidate_row <= height - 1
            and is_tree(data[candidate_row][start_column])
            and is_tree(data[candidate_row][candidate_column])
        ):
            squares += 1
    return squares


def part1(data: list[str]) -> int:
    squares = 0
    height = len(data)
    width = len(data[0])
    print(f"{height=}, {width=}")
    for row_number in range(height):
        # print(data[row_number])
        for column_number in range(width):
            if is_tree(data[row_number][column_number]):
                squares += find_squares(data, row_number, column_number)
    return squares


def part2(data: list[str]) -> int:  # type: ignore[empty-body]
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
            print(f"Solution {solution_number}: {solution!r}")
