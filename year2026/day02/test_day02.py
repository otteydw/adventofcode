import pathlib

import pytest

from . import day02 as aoc

PUZZLE_DIR = pathlib.Path(__file__).parent


@pytest.fixture
def example1():
    puzzle_input = aoc.load_input(PUZZLE_DIR / "example1.txt")
    return aoc.parse(puzzle_input)


@pytest.fixture
def example2():
    puzzle_input = aoc.load_input(PUZZLE_DIR / "example2.txt")
    return aoc.parse(puzzle_input)


# @pytest.mark.skip(reason="Not implemented")
def test_parse_example1(example1):
    """Test that input is parsed properly."""
    assert example1 == "obbvb"


# def test_is_after():
#     assert aoc.is_after(0, "o")
#     assert not aoc.is_after(0, 'r')


def test_distance_between():
    assert aoc.distance_between("r", "r") == 6
    assert aoc.distance_between("g", "g") == 6
    assert aoc.distance_between("v", "v") == 6

    assert aoc.distance_between("r", "o") == 1
    assert aoc.distance_between("o", "b") == 3

    assert aoc.distance_between("b", "o") == 3
    assert aoc.distance_between("g", "y") == 5

    assert aoc.distance_between("v", "r") == 1


# @pytest.mark.skip(reason="Not implemented")
def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc.part1(example1) == 16


def test_part1_other_examples():
    assert aoc.part1("roygbv") == 11
    assert aoc.part1("vbgyor") == 30
    assert aoc.part1("vvvvvv") == 35


# @pytest.mark.skip(reason="Not implemented")
def test_part2_example2(example2):
    """Test part 2 on example input."""
    assert aoc.part2(example2) == 32


def test_part2_other_examples():
    assert aoc.part2("vrvbvg") == 33
    assert aoc.part2("groovyyoyo") == 55
    assert aoc.part2("roygbvroygbvroygbv") == 103
