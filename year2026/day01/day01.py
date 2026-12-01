import argparse
import pathlib
from collections import Counter
from math import prod


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> list[str]:
    return [line for line in puzzle_input.splitlines()]


def part1(data: list[str]) -> int:
    things: list[int] = [int(thing) for thing in data]
    counts = Counter(things)
    most = counts.most_common(3)
    most_ids = [x for x, y in most]
    return prod(most_ids)


def part2(data: list[str]) -> int:
    things: list[int] = [int(thing) for thing in data]
    counts = Counter(things)
    # print(counts)
    all_ids = [x for x, y in counts.most_common()]
    # print(all_ids)
    return prod(all_ids[-3:])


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
