"""Solution for AOC 2026 day 1"""

from collections import Counter
from pathlib import Path


def parse(file_path):
    """Parse the input file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        return [int(line) for line in file.readlines()]


def solve1(ids):
    """Solve part 1"""
    (id1, _), (id2, _), (id3, _) = Counter(ids).most_common(3)
    return id1 * id2 * id3


def solve2(ids):
    """Solve part 2"""
    (id1, _), (id2, _), (id3, _) = Counter(ids).most_common()[-3:]
    return id1 * id2 * id3


if __name__ == '__main__':
    parsed = parse(Path(__file__).parent / 'input' / 'data.txt')
    print('Day 1:', solve1(parsed), solve2(parsed))
