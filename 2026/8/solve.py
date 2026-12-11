import argparse
import math

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test

    def part1(self):
        lines = list(self.parse_as_lines())
        seed = lines[0].split(": ")[1]
        start = int(lines[1].split(": ")[1])
        length = int(lines[2].split(": ")[1])
        n = 0
        while len(seed) <= start + length:
            seed += seed[n : n * 2 + 1][::-1]
            n += 1
        return seed[start - 1 : start + length - 1]

    def part2(self):
        lines = list(self.parse_as_lines())
        seed = lines[0].split(": ")[1]
        seed_len = len(seed)
        start = int(lines[1].split(": ")[1]) + 100000000000000
        length = int(lines[2].split(": ")[1])
        num_terms = math.ceil(((1 + 8 * start) ** 0.5 - 1) / 2)
        len_before = (num_terms - 1) * num_terms // 2

        n = 0
        while len(seed) <= num_terms * 2:
            seed += seed[n : n * 2 + 1][::-1]
            n += 1

        chunk = seed[num_terms - 1 : (num_terms - 1) * 2 + 1][::-1]
        offset = start - len_before - 1 - seed_len

        return chunk[offset : offset + length]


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
