""" Unit test for day 2 solution """

from pathlib import Path
from day02 import parse, solve1, solve2

# get the relative path of the sample file from this test file, so Pytest can find it
# both when ran from the top-level folder of from the day folder
INPUT_FOLDER = Path(__file__).parent / 'input'

def test_part1():
    """ Validate part 1 logic against the provided example """
    assert solve1(parse(INPUT_FOLDER / 'sample_1_1.txt')) == 16
    assert solve1(parse(INPUT_FOLDER / 'sample_1_2.txt')) == 11
    assert solve1(parse(INPUT_FOLDER / 'sample_1_3.txt')) == 30
    assert solve1(parse(INPUT_FOLDER / 'sample_1_4.txt')) == 35

def test_part2():
    """ Validate part 2 logic against the provided example """
    assert solve2(parse(INPUT_FOLDER / 'sample_2_1.txt')) == 32
    assert solve2(parse(INPUT_FOLDER / 'sample_2_2.txt')) == 33
    assert solve2(parse(INPUT_FOLDER / 'sample_2_3.txt')) == 55
    assert solve2(parse(INPUT_FOLDER / 'sample_2_4.txt')) == 103
