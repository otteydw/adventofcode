import argparse
import pathlib
from typing import TypedDict


class Data(TypedDict):
    seed: str
    password_start: int
    password_length: int


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> Data:
    lines = [line for line in puzzle_input.splitlines()]
    # data: dict[str, str|int] = {}
    # data["seed"] = lines[0].split(": ")[1]
    # data["password_start"] = lines[1].split(": ")[1]
    # data["password_length"] = lines[2].split(": ")[1]

    data: Data = {
        "seed": lines[0].split(": ")[1],
        "password_start": int(lines[1].split(": ")[1]),
        "password_length": int(lines[2].split(": ")[1]),
    }

    return data


def extract_password(s: str, start: int, length: int) -> str:
    start_index = start - 1
    end_index = start + length - 1
    return s[start_index:end_index]


def part1a(data: Data) -> str:
    s = data["seed"]
    password_start = data["password_start"]
    password_length = data["password_length"]

    s_min_length = password_start + password_length - 1

    step = 1

    while len(s) < s_min_length:
        print(f"{step=}")
        # print(f"{s=}")
        print(f"{len(s)=}")
        n_chars_start = step - 1
        n_chars_end = step + step
        n_chars = s[n_chars_start : n_chars_end - 1]
        print(f"{n_chars=}")
        s += n_chars[::-1]
        # print()
        step += 1

    return extract_password(s, password_start, password_length)


def part1(data: Data) -> str:
    s = data["seed"]
    password_start = data["password_start"]
    password_length = data["password_length"]

    s_min_length = password_start + password_length - 1

    step = 1
    fake_password_length = len(s)
    while fake_password_length < s_min_length:
        # while step < 5:
        print(f"{step=}")
        fake_password_length_percentage = 100 * fake_password_length / s_min_length
        print(f"{fake_password_length=} ({fake_password_length_percentage:.0f}%)")
        print(f"{s=}")
        print(f"{len(s)=}")
        n_chars = s[:step]
        # print(f"{n_chars=}")
        s = s[1:] + n_chars[::-1]
        print()
        step += 1
        fake_password_length = len(s) + step

    return extract_password(s, password_start - step + 1, password_length)


def part2(data: Data) -> str:
    data["password_start"] = data["password_start"] + 100000000000000
    return part1(data)


def solve(puzzle_input: str) -> tuple[str | None, str | None]:
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solve1 = True
    solve2 = False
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
            print(f"Solution {solution_number}: {solution}")
