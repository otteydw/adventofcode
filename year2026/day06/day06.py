import argparse
import pathlib
from itertools import combinations
from queue import Queue
from typing import Any

P2_TARGETS = [(47, 30), (29, 59), (56, 35)]

type Square = list[list[int]]
type Coordinate = tuple[int, int]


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

    # print(came_from)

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
    # print(data)

    borders = find_borders(data)
    border_data = {}

    for light, targets in data.items():
        if light not in borders:
            continue
        border_targets = [target for target in targets if target in borders]
        border_data[light] = border_targets

    # print(f"{border_data=}")

    corners = find_corners(data)

    # print(f"{corners=}")

    paths = []
    for start, goal in combinations(corners, 2):
        # print(f"From {start} to {goal}")
        paths.append(shortest_path(border_data, start, goal))
    border_paths = sorted(paths, key=len)[:4]
    # print(f"{border_paths=}")

    square_sideA = border_paths[0]
    square_sideB = None
    for border_path in border_paths[1:]:
        if not any(item in border_path for item in square_sideA):
            square_sideB = border_path
            break

    assert square_sideB is not None
    # print(f"{square_sideA=}")
    # print(f"{square_sideB=}")

    mid_element_index = index_of_middle_of_list(square_sideA)
    # print(f"{mid_element_index=}")
    midA = square_sideA[mid_element_index]
    midB = square_sideB[mid_element_index]

    middle_line = shortest_path(data, midA, midB)
    # print(f"{middle_line=}")
    middle_of_square_value = middle_line[mid_element_index]

    assert middle_of_square_value is not None

    return middle_of_square_value


def produce_square(data: dict[int, list[int]], top_row: list[int]) -> Square:
    square = []
    points_already_in_square = set()
    new_row_added_to_square = True
    square.append(top_row)
    for column_value in top_row:
        points_already_in_square.add(column_value)
    previous_row = top_row
    while new_row_added_to_square:
        row = []
        for column_value in previous_row:
            possible_targets = [target for target in data[column_value] if target not in points_already_in_square]
            # print(f"{points_already_in_square=}")
            # print(f"Possible targets for {previous_row=} at {column_value=}: {possible_targets=}")
            assert len(possible_targets) <= 1
            if len(possible_targets) == 0:
                continue
            target = possible_targets[0]
            row.append(target)
            points_already_in_square.add(target)
        if len(row) > 0:
            square.append(row)
        else:
            new_row_added_to_square = False
        previous_row = row
    return square


def print_square(square: Square) -> None:
    for row in square:
        print(row)


def coordinate_of_value(square: Square, value: int) -> Coordinate:
    for row_number, row in enumerate(square):
        for column_number, column in enumerate(row):
            if column == value:
                return (row_number, column_number)
    raise RuntimeError("Should not get here!")


def square_aligns(
    square: Square, first_three_targets: list[Coordinate], target_id: int
) -> tuple[bool, Coordinate | None]:
    target1, target2, target3 = first_three_targets[0], first_three_targets[1], first_three_targets[2]
    my1 = coordinate_of_value(square, 1)
    # print(f"{my1=}")
    # print(f"{target1=}")
    offset1_row = target1[0] - my1[0]
    offset1_col = target1[1] - my1[1]
    # print(f"{offset1_row=}, {offset1_col=}")

    my2 = coordinate_of_value(square, 2)
    goal2_row = my2[0] + offset1_row
    goal2_col = my2[1] + offset1_col
    if (goal2_row, goal2_col) != target2:
        return False, None

    my3 = coordinate_of_value(square, 3)
    goal3_row = my3[0] + offset1_row
    goal3_col = my3[1] + offset1_col
    if (goal3_row, goal3_col) == target3:
        my_target = coordinate_of_value(square, target_id)
        target_row = my_target[0] + offset1_row
        target_col = my_target[1] + offset1_col
        target = (target_row, target_col)
        return True, target
    else:
        return False, None


def part2(
    data: dict[int, list[int]], first_three_coordinates: list[Coordinate] = P2_TARGETS, light_id: int = 2026
) -> str:
    # print(data)

    borders = find_borders(data)
    border_data = {}

    for light, targets in data.items():
        if light not in borders:
            continue
        border_targets = [target for target in targets if target in borders]
        border_data[light] = border_targets

    # print(f"{border_data=}")

    corners = find_corners(data)

    # print(f"{corners=}")

    paths = []
    for start, goal in combinations(corners, 2):
        # print(f"From {start} to {goal}")
        paths.append(shortest_path(border_data, start, goal))
    border_paths = sorted(paths, key=len)[:4]
    # print(f"{border_paths=}")

    # top = border_paths[0]
    # print(f"{top=}")

    squares = []
    for border_path in border_paths:
        square = produce_square(data, border_path)
        squares.append(square)
        square = [row[::-1] for row in square]  # flip the square
        squares.append(square)

    for num, square in enumerate(squares, start=1):
        # print(f"Square {num}")
        # print_square(square)

        # if square_aligns(square, target1=(11, 20), target2=(10, 22), target3=(12, 20)):
        aligns, coord = square_aligns(square, first_three_coordinates, target_id=light_id)
        if aligns:
            # print("ALIGNS!")
            # coord = coordinate_of_value(square, light_id)
            assert coord is not None
            coord_str = f"{coord[0]},{coord[1]}"
            return coord_str
        # print()

    # for target in [1, 2, 3]:
    #     coordinate = coordinate_of_value(squares[0], target)
    #     print(f"{coordinate=}")

    # square_aligns(squares[0], target1=(11, 20), target2=(10, 22), target3=(12, 20))
    # sys.exit()
    raise RuntimeError("Should not get here!")


def solve(puzzle_input: str) -> tuple[int | None, str | None]:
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
            print(f"Solution {solution_number}: {solution}")
