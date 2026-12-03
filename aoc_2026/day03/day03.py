"""Solution for AOC 2026 day 3"""

from pathlib import Path

def parse(file_path):
    """Parse the input file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        trees = set()
        for (i, line) in enumerate(file.readlines()):
            for (j, c) in enumerate(line):
                if c == '#':
                    trees.add((i, j))
        return trees


def solve1(trees):
    """Solve part 1"""
    squares = 0
    for tree1 in trees:
        for tree2 in trees:
            if tree1[0] == tree2[0] and tree1[1] < tree2[1]:
                dj = tree2[1] - tree1[1]
                if (tree1[0] + dj, tree1[1]) in trees \
                        and (tree1[0] + dj, tree2[1]) in trees:
                    squares += 1
    return squares


def solve2(trees):
    """Solve part 2"""
    squares = 0
    for tree1 in trees:
        for tree2 in trees:
            if tree1[0] >= tree2[0] and tree1[1] < tree2[1]:
                di, dj = tree2[0] - tree1[0], tree2[1] - tree1[1]
                if (tree1[0] + dj, tree1[1] - di) in trees \
                        and (tree2[0] + dj, tree2[1] - di) in trees:
                    squares += 1
    return squares


if __name__ == '__main__':
    parsed = parse(Path(__file__).parent / 'input' / 'data.txt')
    print('Day 3:', solve1(parsed), solve2(parsed))
