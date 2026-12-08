import argparse
import pathlib
from itertools import permutations
from math import floor


def load_input(path: pathlib.Path) -> str:
    return pathlib.Path(path).read_text().strip()


def parse(puzzle_input: str) -> list[str]:
    # line0 = [line for line in puzzle_input.splitlines()][0]
    line0 = next(iter(puzzle_input.splitlines()))
    line0 = line0.replace("[", "")
    line0 = line0.replace("]", "")
    buttons = line0.split(" ")
    return buttons


class Microwave:
    def __init__(self, initial_display: str = "0") -> None:
        self._display: str = initial_display

    @property
    def display(self) -> str:
        return self._display

    @display.setter
    def display(self, value: str) -> None:
        MAX_DIGITS = 4
        if len(value) <= MAX_DIGITS:
            self._display = value

    # def display_as_string(self):
    #     return ("").join(self.display)

    def display_as_int(self) -> int:
        return int(self.display)

    def __repr__(self) -> str:
        return self.display

    # def show_display(self):
    #     s = ("").join(self.display)
    #     print(s)

    def backspace(self) -> None:
        if len(self.display) == 1:
            self.display = "0"
        else:
            self.display = self.display[:-1]

    def octal(self) -> None:
        display_as_int = self.display_as_int()
        display_as_oct_str = oct(display_as_int)[2:]
        self.display = "".join([str(i) for i in display_as_oct_str])

    def a_to_b(self, button: str) -> None:
        a, b = button.split("->")
        new_display = ""
        for char in self.display:
            if char == a:
                # new_display.append(b)
                new_display += b
            else:
                # new_display.append(char)
                new_display += char
        self.display = new_display

    def divide(self, button: str) -> None:
        divisor = float(button[1:])
        self.display = str(floor(float(self.display_as_int()) / divisor))

    def multiply(self, button: str) -> None:
        multiplier = int(button[1:])
        self.display = str(self.display_as_int() * multiplier)

    def append_or_replace(self, button: str) -> None:
        value = button
        if self.display == "0":
            self.display = value
        else:
            self.display += str(value)

    def press(self, button: str) -> None:

        if button == "bksp":
            self.backspace()
        elif button == "oct":
            self.octal()
        elif "*" in button:
            self.multiply(button)
        elif "/" in button:
            self.divide(button)
        elif "->" in button:
            self.a_to_b(button)
        else:
            self.append_or_replace(button)


def part1(data: list[str]) -> int:
    # print(data)
    # micro = Microwave()
    # print(micro)
    all_reached_values = set("0")
    button_presses = 3
    all_buttons = data * button_presses
    for three_buttons in permutations(all_buttons, button_presses):
        m = Microwave()
        for button in three_buttons:
            m.press(button)
            all_reached_values.add(m.display)
    #     print(f"{three_buttons=}, {m.display=}")
    # print(all_reached_values)
    return sum([int(value) for value in all_reached_values])


def part2(data: list[str]) -> int:
    seen_values = set("0")
    new_values = set("0")
    seen_new_value = True
    while seen_new_value:
        previous_new_values = new_values
        new_values = set()
        for value in previous_new_values:
            for button in data:
                m = Microwave(value)
                m.press(button)
                if m.display not in seen_values:
                    seen_values.add(m.display)
                    new_values.add(m.display)
        seen_new_value = len(new_values) > 0

    return sum([int(value) for value in seen_values])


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
