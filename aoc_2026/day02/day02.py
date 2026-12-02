"""Solution for AOC 2026 day 2"""

from collections import Counter
from pathlib import Path

COLORS = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5 }

def parse(file_path):
    """Parse the input file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        return [COLORS[c] for c in file.readline().strip()]


def solve1(program):
    """Solve part 1"""
    curr_color, distance = 0, 0
    for color in program:
        # walk at least one step
        distance += 1
        curr_color += 1
        # walk to the closest step of the target color
        distance += (color - curr_color) % 6
        curr_color = color
    return distance


def solve2(program):
    """Solve part 2"""
    curr_color, distance = 0, 0
    color_count = dict(Counter(program).items())
    while len(color_count) > 0:
        # walk to the next waypoint of the same color as many times as possible
        if curr_color in color_count:
            distance += 6 * color_count[curr_color]
            del color_count[curr_color]
        # otherwise, move one step behind and do the same
        else:
            curr_color = (curr_color - 1) % 6
            distance -= 1
    return distance


if __name__ == '__main__':
    parsed = parse(Path(__file__).parent / 'input' / 'data.txt')
    print('Day 2:', solve1(parsed), solve2(parsed))
