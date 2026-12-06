import pathlib

import pytest

from . import day03 as aoc

PUZZLE_DIR = pathlib.Path(__file__).parent


@pytest.fixture
def example():
    def _example(example_id: str):
        puzzle_input = aoc.load_input(PUZZLE_DIR / f"example{example_id}.txt")
        return aoc.parse(puzzle_input)

    return _example


@pytest.mark.parametrize(
    ("example_id", "expected"),
    [
        ("1a", 1),
        ("1b", 1),
        ("1c", 1),
        ("1d", 1),
        ("2a", 2),
        ("2b", 2),
        ("2c", 2),
        ("2d", 2),
        ("5", 5),
        ("30", 30),
    ],
)
def test_part1_example1(example, example_id, expected):
    """Test that input is parsed properly."""
    assert aoc.part1(example(example_id)) == expected


@pytest.mark.parametrize(
    ("example_id", "expected"),
    [
        ("1a", {(0, 0), (0, 4), (4, 0), (4, 4)}),
        ("1b", {(0, 1), (0, 4), (3, 1), (3, 4)}),
    ],
)
def test_find_all_trees(example, example_id, expected):
    """Test that input is parsed properly."""
    assert aoc.find_all_trees(example(example_id)) == expected


@pytest.mark.parametrize(
    ("example_id", "expected"),
    [
        ("p2-1a", 1),
        ("p2-1b", 1),
        ("p2-1c", 1),
        ("p2-1d", 1),
        ("p2-6a", 6),
        ("p2-6b", 6),
        ("p2-5", 5),
        ("p2-196", 196),
    ],
)
def test_part2_example1(example, example_id, expected):
    """Test that input is parsed properly."""
    assert aoc.part2(example(example_id)) == expected
