import argparse
from itertools import product

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test

    def verify(self, instruction, barcode):
        built = instruction * (len(barcode) // len(instruction) + 1)
        for i, char in enumerate(barcode):
            if built[i] != char and char != "?" and built[i] != "?":
                return False
        return True

    def min_instructions(self, line):
        needed = set(list(line.replace("?", "")))

        if len(needed) <= 1:
            return 1

        repeat = len(needed)
        while True:
            perms = product(needed, repeat=repeat)
            for i in perms:
                if self.verify(i, line):
                    print(f"{line=}, {repeat=}")
                    return repeat
            repeat += 1

    def min_sol(self, line):
        sol = line[:2]
        while len(sol) < len(line):
            if self.verify(sol, line):
                return len(sol)
            sol += line[len(sol)]

    def part1(self):
        lines = self.parse_as_lines()
        instructions = 0
        for line in lines:
            instructions += self.min_instructions(line)

        return instructions

    def part2(self):
        line = ""
        for i in self.parse_as_lines():
            line += i

        return self.min_sol(line)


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
