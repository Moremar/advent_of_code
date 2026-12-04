"""Solution for AOC 2026 day 4"""

from pathlib import Path

def parse1(file_path):
    """Parse the input file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        result = []
        # only record the positions of a barcode with a color constraint
        for line in file.readlines():
            barcode = set()
            for (i, c) in enumerate(line.strip()):
                if c != '?':
                    barcode.add((i, c))
            result.append(barcode)
        return result


def parse2(file_path):
    """Parse the input file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        # merge all lines into a single barcode
        barcode_str = ''
        for line in file.readlines():
            barcode_str += line.strip()
        # same representation logic as in parse1()
        barcode = set()
        for (i, c) in enumerate(barcode_str):
            if c != '?':
                barcode.add((i, c))
        return [ barcode ]


def get_min_sequence_size(barcode):
    """Get the size of the shortest sequence that can generate the given barcode"""
    length = 0
    while True:
        length += 1
        constraints = {}
        for (i, c) in barcode:
            position = i % length
            if position in constraints and constraints[position] != c:
                # conflict, not a valid sequence size
                break
            constraints[position] = c
        else:
            return length


def solve(barcodes):
    """Solve part 1"""
    return sum(get_min_sequence_size(barcode) for barcode in barcodes)


if __name__ == '__main__':
    path = Path(__file__).parent / 'input' / 'data.txt'
    print('Day 4:', solve(parse1(path)), solve(parse2(path)))
