import pathlib

import pytest

from . import day05 as aoc

PUZZLE_DIR = pathlib.Path(__file__).parent


@pytest.fixture
def example1():
    puzzle_input = aoc.load_input(PUZZLE_DIR / "example1.txt")
    return aoc.parse(puzzle_input)


@pytest.mark.parametrize(
    ("button", "initial_display", "expected"),
    [
        ("bksp", "12345", "1234"),
        ("bksp", "10", "1"),
        ("bksp", "7", "0"),
        ("bksp", "0", "0"),
        ("oct", "123", "173"),
        ("oct", "173", "255"),
        ("1->8", "101", "808"),
        ("0->8", "0", "8"),
        ("/7", "118", "16"),
        ("/7", "16", "2"),
        ("*11", "0", "0"),
        ("*11", "123", "1353"),
        ("*2", "4096", "8192"),
        ("*2", "8192", "8192"),
    ],
)
def test_buttons(button, initial_display, expected):
    m = aoc.Microwave(initial_display=initial_display)
    m.press(button)
    assert m.display == expected


def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc.part1(example1) == 4268


def test_part2_example1(example1):
    """Test part 2 on example input."""
    assert aoc.part2(example1) == 35332647
