import pathlib

import pytest

from . import day07 as aoc

PUZZLE_DIR = pathlib.Path(__file__).parent


@pytest.fixture
def example1():
    puzzle_input = aoc.load_input(PUZZLE_DIR / "example1.txt")
    return aoc.parse(puzzle_input)


def test_part1_example1(example1):
    """Test part 1 on example input."""
    equations = aoc.get_equations(example1)
    assert aoc.part1(equations) == "10185,13797"


def test_part2_example1(example1):
    """Test part 1 on example input."""
    equations = aoc.get_equations(example1)
    assert aoc.part1(equations, "F") == "9960,13817"
