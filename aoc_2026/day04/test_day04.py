""" Unit test for day 4 solution """

from pathlib import Path
from day04 import parse1, parse2, solve

# get the relative path of the sample file from this test file, so Pytest can find it
# both when ran from the top-level folder of from the day folder
INPUT_FOLDER = Path(__file__).parent / 'input'

def test_part1():
    """ Validate part 1 logic against the provided example """
    assert solve(parse1(INPUT_FOLDER / 'sample_1.txt')) == 16

def test_part2():
    """ Validate part 2 logic against the provided example """
    assert solve(parse2(INPUT_FOLDER / 'sample_2.txt')) == 16
