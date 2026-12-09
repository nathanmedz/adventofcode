import argparse

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test

    def possible(self, length, line):
        for i in range(length):
            instruction = "?"
            for j in range(i, len(line), length):
                char = line[j]
                if char == "?":
                    continue
                elif instruction == "?":
                    instruction = char
                elif instruction != char:
                    return False
        return True

    def min_sol(self, line):
        for length in range(1, len(line) + 1):
            if self.possible(length, line):
                return length
        raise ValueError

    def part1(self):
        lines = self.parse_as_lines()
        instructions = 0
        for line in lines:
            instructions += self.min_sol(line)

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
