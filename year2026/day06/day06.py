import argparse
import pathlib
from itertools import combinations
from queue import Queue
from typing import Any


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> dict[int, list[int]]:
    lines = [line for line in puzzle_input.splitlines()]
    lights: dict[int, list[int]] = {}
    for line in lines:
        light_str, targets_str = line.split("-")
        light = int(light_str)
        targets = [int(target_str) for target_str in targets_str.split(",")]

        if light not in lights:
            lights[light] = []

        for target in targets:
            lights[light].append(target)
            if target not in lights:
                lights[target] = []
            lights[target].append(light)

    return lights


def find_corners(lights: dict[int, list[int]]) -> list[int]:
    corners: list[int] = []
    for light, targets in lights.items():
        if len(targets) == 2:
            corners.append(light)
    return corners


def find_borders(lights: dict[int, list[int]]) -> list[int]:
    corners: list[int] = []
    for light, targets in lights.items():
        if len(targets) in [2, 3]:
            corners.append(light)
    return corners


# def shortest_path(data, current: int, target: int, seen: list[int]|None = None):
#     print(f"{current=},{target=}, {seen=}")
#     input("stop")
#     if seen == None:
#         seen = []

#     seen.append(current)

#     if current == target:
#         return seen

#     futures = data[current]

#     for future in futures:
#         if future not in seen:
#             shortest = shortest_path(data, future, target, seen)
#             if shortest:
#                 return shortest


# Hacky "Any" type annotation
def shortest_path(data: dict[int, list[int]], start: int, goal: int) -> list[Any]:
    frontier: Queue[int | None] = Queue()

    frontier.put(start)
    came_from: dict[int, int | None] = {}
    came_from[start] = None

    while not frontier.empty():
        current = frontier.get()
        assert current is not None
        for next in data[current]:
            if next not in came_from:
                frontier.put(next)
                came_from[next] = current

    print(came_from)

    current = goal
    path: list[int | None] = []
    while current != start:
        path.append(current)
        assert current is not None
        current = came_from[current]
    path.append(start)
    return path


def index_of_middle_of_list(lst: Any) -> int:
    mid_index = int((len(lst) - 1) / 2)
    return mid_index


def part1(data: dict[int, list[int]]) -> int:
    print(data)

    borders = find_borders(data)
    border_data = {}
    # border_data = {key: value for key, value in data.items() if key in borders}
    for light, targets in data.items():
        if light not in borders:
            continue
        border_targets = [target for target in targets if target in borders]
        border_data[light] = border_targets

    print(f"{border_data=}")
    # sys.exit()
    corners = find_corners(data)
    # print(f"{borders=}")
    print(f"{corners=}")
    # sys.exit()
    # frontier: Queue[int] = Queue()
    # START = corners[0]
    # # GOAL = corners[1]

    # frontier.put(START)
    # came_from: dict[int, int|None] = {}
    # came_from[START] = None

    # while not frontier.empty():
    #     current = frontier.get()
    #     for next in data[current]:
    #         if next not in came_from:
    #             frontier.put(next)
    #             came_from[next] = current

    # print(came_from)
    # sys.exit()
    paths = []
    for start, goal in combinations(corners, 2):
        print(f"From {start} to {goal}")
        paths.append(shortest_path(border_data, start, goal))
    border_paths = sorted(paths, key=len)[:4]
    print(f"{border_paths=}")

    square_sideA = border_paths[0]
    square_sideB = None
    for border_path in border_paths[1:]:
        if not any(item in border_path for item in square_sideA):
            square_sideB = border_path
            break

    assert square_sideB is not None
    print(f"{square_sideA=}")
    print(f"{square_sideB=}")
    # side_length = len(square_sideA)
    mid_element_index = index_of_middle_of_list(square_sideA)
    print(f"{mid_element_index=}")
    midA = square_sideA[mid_element_index]
    midB = square_sideB[mid_element_index]

    middle_line = shortest_path(data, midA, midB)
    print(f"{middle_line=}")
    middle_of_square_value = middle_line[mid_element_index]

    assert middle_of_square_value is not None

    return middle_of_square_value


def part2(data: dict[int, list[int]]) -> int:  # type: ignore[empty-body]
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
