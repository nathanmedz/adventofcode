import argparse
from itertools import product

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test
        self.min_sol = 9999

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

    def has_solutions(self, sol, line):
        while len(sol) <= min(self.min_sol, len(line) // 2):
            if self.verify(sol, line):
                self.min_sol = len(sol)
                return True
            sol += line[len(sol)]
        return False

    def min_instructions_left(self, line):
        needed = set(list(line.replace("?", "")))

        if len(needed) <= 1:
            return 1

        potential = list(needed)
        while potential:
            sol = potential.pop(0)

            if not self.has_solutions(sol, line):
                continue
            print(sol, self.min_sol)
            if self.verify(sol, line):
                return len(sol)
            for i in needed:
                if self.has_solutions(sol + i, line):
                    potential.append(sol + i)

        # todo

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

        return self.min_instructions_left(line)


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
