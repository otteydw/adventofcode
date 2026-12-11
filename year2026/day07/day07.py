import argparse
import pathlib
from pprint import pprint

from sympy import Eq, Expr, Symbol
from sympy import solve as sp_solve
from sympy.parsing.sympy_parser import parse_expr


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> list[str]:
    return [line for line in puzzle_input.splitlines()]


def parse_instruction(instruction: str) -> list[str]:
    equation_strings = []
    instruction_left, instruction_right = instruction.split(" is ", 1)

    if "at" in instruction_right:
        # A is at 10606,13707
        _, coordinates = instruction_right.split("at ")
        if "," in coordinates:
            coordinateX, coordinateY = [int(x) for x in coordinates.split(",")]
            equation_strings.extend([f"{instruction_left}_X = {coordinateX}", f"{instruction_left}_Y = {coordinateY}"])
        else:
            raise RuntimeError("'is at' should always have a comma")
    elif "from" in instruction_right:
        # B is +17,-161 from A
        coordinate_offsets, target = instruction_right.split(" from ")
        coordinate_offset_X, coordinate_offset_Y = [int(x) for x in coordinate_offsets.split(",")]
        equation_strings.extend(
            [
                f"{instruction_left}_X = {target}_X + {coordinate_offset_X}",
                f"{instruction_left}_Y = {target}_Y + {coordinate_offset_Y}",
            ]
        )
    elif "between" in instruction_right:
        # D is between E and B
        instruction_right = instruction_right.replace("between ", "")
        letter1, letter2 = instruction_right.split(" and ")
        equation_strings.extend(
            [
                f"{instruction_left}_X = ({letter1}_X + {letter2}_X) / 2",
                f"{instruction_left}_Y = ({letter1}_Y + {letter2}_Y) / 2",
            ]
        )
    else:
        raise RuntimeError("We didn't parse an instruction!")

    # elif "between" in instruction_right:
    #     _, coordinates = instruction_right.split("is at ")

    return equation_strings


def get_equations(data: list[str]) -> list[Expr]:
    equation_strings = []
    for instruction in data:
        print(instruction)
        equation_strings.extend(parse_instruction(instruction))

    print()
    pprint(equation_strings)

    equations = []
    for equation_string in equation_strings:
        lhs_str, rhs_str = equation_string.split("=")
        lhs = parse_expr(lhs_str)
        rhs = parse_expr(rhs_str)
        equation = Eq(lhs, rhs)
        equations.append(equation)

    print()
    pprint(equations)
    return equations


def part1(equations: list[Expr], target: str = "SHOVEL") -> str:
    # equations = get_equations(data)

    # print()
    # shovel_x = Symbol("SHOVEL_X")
    # shovel_y = Symbol("SHOVEL_Y")
    # solutions = sp_solve(equations)

    # shovel_x_int = solutions[shovel_x]
    # shovel_y_int = solutions[shovel_y]
    # answer = f"{shovel_x_int},{shovel_y_int}"
    # return answer
    goal_x_str = f"{target}_X"
    goal_y_str = f"{target}_Y"
    goal_x = Symbol(goal_x_str)
    goal_y = Symbol(goal_y_str)
    solutions = sp_solve(equations)

    goal_x_int = solutions[goal_x]
    goal_y_int = solutions[goal_y]
    answer = f"{goal_x_int},{goal_y_int}"
    return answer


# def part2(equations: list[Expr], target: str) -> str:
#     # equations = get_equations(data)

#     # print()
#     # goal_x = Symbol("X_X")
#     # goal_y = Symbol("X_Y")
#     # solutions = sp_solve(equations)

#     # goal_x_int = solutions[goal_x]
#     # goal_y_int = solutions[goal_y]
#     # answer = f"{goal_x_int},{goal_y_int}"
#     # return answer
#     return part1(equations)

# def equation_solver(equations: list[Expr], target: str) -> str:


def solve(puzzle_input: str) -> tuple[str | None, str | None]:
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solve1 = True
    solve2 = True
    equations = get_equations(data)
    solution1 = part1(equations) if solve1 else None
    solution2 = part1(equations, target="X") if solve2 else None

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
