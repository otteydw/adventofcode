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


# @pytest.fixture
# def example1():
#     puzzle_input = aoc.load_input(PUZZLE_DIR / "example1.txt")
#     return aoc.parse(puzzle_input)


# @pytest.fixture
# def example2():
#     puzzle_input = aoc.load_input(PUZZLE_DIR / "example2.txt")
#     return aoc.parse(puzzle_input)


# @pytest.mark.skip(reason="Not implemented")
# def test_parse_example(example):
#     """Test that input is parsed properly."""
#     assert example("1a") == 1


# @pytest.mark.skip(reason="Not implemented")
@pytest.mark.parametrize(
    ("example_id", "expected"),
    [
        ("1a", 1),
    ],
)
def test_parse_example1(example, example_id, expected):
    """Test that input is parsed properly."""
    assert example(example_id) == expected


# @pytest.mark.skip(reason="Not implemented")
# def test_part1_example1(example1):
#     """Test part 1 on example input."""
#     assert aoc.part1(example1) == ...


# @pytest.mark.skip(reason="Not implemented")
# def test_part2_example1(example1):
#     """Test part 2 on example input."""
#     assert aoc.part2(example1) == ...


# @pytest.mark.skip(reason="Not implemented")
# def test_part2_example2(example2):
#     """Test part 2 on example input."""
#     assert aoc.part2(example2) == ...
