""" Unit test for day 1 solution """

from pathlib import Path
from day01 import parse, solve1, solve2

# get the relative path of the sample file from this test file, so Pytest can find it
# both when ran from the top-level folder of from the day folder
TEST_FILE = Path(__file__).parent / 'input' / 'sample.txt'

def test_part1():
    """ Validate part 1 logic against the provided example """
    assert solve1(parse(TEST_FILE)) == 186276

def test_part2():
    """ Validate part 2 logic against the provided example """
    assert solve2(parse(TEST_FILE)) == 193050
