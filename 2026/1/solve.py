import argparse
from collections import defaultdict
from functools import reduce


class Solver:
    def __init__(self, test=False):
        self.test = test

    def parse(self):
        file = "test.txt" if self.test else "input.txt"
        with open(file, "r") as f:
            for line in f.read().strip().split("\n"):
                yield line

    def part1(self):
        lines = self.parse()
        out = defaultdict(int)
        for line in lines:
            out[int(line)] += 1

        keys = [i[0] for i in sorted(out.items(), key=lambda x: x[1], reverse=True)[:3]]
        return reduce(lambda x, y: x * y, keys)

    def part2(self):
        lines = self.parse()
        out = defaultdict(int)
        for line in lines:
            out[int(line)] += 1

        keys = [i[0] for i in sorted(out.items(), key=lambda x: x[1])[:3]]
        return reduce(lambda x, y: x * y, keys)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--test", type=bool, default=False)
    args = parser.parse_args()
    solver = Solver(args.test)
    if args.part == 2:
        print(solver.part2())
    else:
        print(solver.part1())
