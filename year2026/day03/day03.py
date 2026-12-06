import argparse
import pathlib
from functools import cache
from itertools import combinations
from math import sqrt


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> list[str]:
    return [line for line in puzzle_input.splitlines()]


def is_tree(character: str) -> bool:
    return character == "#"


def find_all_trees(data: list[str]) -> set[tuple[int, int]]:
    all_trees: set[tuple[int, int]] = set()
    for row_number, column in enumerate(data):
        for column_number, char in enumerate(column):
            if is_tree(char):
                all_trees.add((row_number, column_number))
    return all_trees


def find_squares(data: list[str], start_row: int, start_column: int) -> int:
    """Return count of squares where its sides are parallel to the grid"""
    height = len(data)
    squares = 0
    candidate_columns = [
        index for index, character in enumerate(data[start_row]) if index > start_column and is_tree(character)
    ]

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


@cache
def linear_distance(point1: tuple[int, int], point2: tuple[int, int]) -> float:
    """find the distance between two points using Pythagorean theorem"""
    r1, c1 = point1
    r2, c2 = point2
    a = abs(r2 - r1)
    b = abs(c2 - c1)
    c = sqrt(a**2 + b**2)
    return c


def linear_distances_between_trees(data: list[str]) -> dict[tuple[int, int], dict[float, set[tuple[int, int]]]]:
    """Create a dictionary containing each tree where its values are dictionaries containing its distances from other trees and the set of trees at that distance"""
    distances: dict[tuple[int, int], dict[float, set[tuple[int, int]]]] = {}
    trees = find_all_trees(data)

    for treeA, treeB in combinations(trees, 2):
        this_distance = linear_distance(treeA, treeB)

        for tree in [treeA, treeB]:
            if tree not in distances:
                distances[tree] = {}
            if this_distance not in distances[tree]:
                distances[tree][this_distance] = set()

        distances[treeA][this_distance].add(treeB)
        distances[treeB][this_distance].add(treeA)

    return distances


def part1(data: list[str]) -> int:
    """Counting the 'normal' squares"""
    squares = 0
    height = len(data)
    width = len(data[0])
    print(f"{height=}, {width=}")
    for row_number in range(height):
        for column_number in range(width):
            if is_tree(data[row_number][column_number]):
                squares += find_squares(data, row_number, column_number)
    return squares


def part2(data: list[str]) -> int:
    """Counting all squares (including diagonals)

    My algorithm is to iterate through every tree as the first corner of a square.  It would need to have at least 2 trees that are equal distances from it,
    and then those two trees would each need to have 2 trees that are the same distance from them. It found, one of those trees was the first tree and the other
    could be a fourth point in a square.  Not all such occurrences are actually squares, so lastly we check that the distance between any two of the four points
    is either a side length or the length of a line going from one corner of the square to an opposite corner across the middle.

    """
    all_squares = set()
    all_distances = linear_distances_between_trees(data)

    for treeA, distances in all_distances.items():
        for length, target_trees in distances.items():
            if len(target_trees) < 2:
                continue

            for source_combo in combinations(target_trees, 2):
                treeB, treeC = source_combo
                overlaps = all_distances[treeB][length].intersection(all_distances[treeC][length])
                if len(overlaps) == 2:
                    (treeD,) = overlaps - {treeA}

                    this_square = frozenset({treeA, treeB, treeC, treeD})
                    linear_distances = {linear_distance(*tree_pair) for tree_pair in combinations(this_square, 2)}
                    if len(linear_distances) != 2:
                        continue
                    all_squares.add(this_square)
    found_squares = len(all_squares)

    return found_squares


def solve(puzzle_input: str) -> tuple[int | None, int | None]:
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solve1 = False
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
