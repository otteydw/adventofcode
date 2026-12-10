import pathlib

import pytest

from . import day06 as aoc

PUZZLE_DIR = pathlib.Path(__file__).parent


@pytest.fixture
def example1():
    puzzle_input = aoc.load_input(PUZZLE_DIR / "example1.txt")
    return aoc.parse(puzzle_input)


def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc.part1(example1) == 6


def test_part2_example1(example1):
    """Test part 2 on example input."""
    assert aoc.part2(example1, first_three_coordinates=[(11, 20), (10, 22), (12, 20)], light_id=7) == "12,22"
