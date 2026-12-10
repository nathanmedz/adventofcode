import argparse
from collections import defaultdict

import sympy as sp

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test

    def handle_from(self, split_line, known, needed, letter):
        dx, dy, target = (
            *[int(i) for i in split_line[2].split(",")],
            split_line[-1],
        )

        if target in known:
            known[letter] = (known[target][0] + dx, known[target][1] + dy)
        else:
            needed[letter].add(target)

    def handle_between(self, split_line, known, needed, letter):
        first, last = split_line[-3], split_line[-1]
        if first in known and last in known:
            known[letter] = (
                (known[first][0] + known[last][0]) // 2,
                (known[first][1] + known[last][1]) // 2,
            )
        if first not in known:
            needed[letter].add(first)
        if last not in known:
            needed[letter].add(last)

    def handle_line(self, line, known, needed):
        split_line = line.split(" ")
        letter = split_line[0]
        if " is at " in line:
            known[split_line[0]] = tuple([int(i) for i in split_line[-1].split(",")])
        elif " from " in line:
            self.handle_from(split_line, known, needed, letter)
        elif " between " in line:
            self.handle_between(split_line, known, needed, letter)

    def linear_line(self, line):
        split_line = line.split(" ")
        letter = sp.Symbol(split_line[0])
        if " is at " in line:
            x, y = [int(i) for i in split_line[-1].split(",")]
            return [sp.Eq(letter, x), sp.Eq(letter, y), [letter]]
        elif " from " in line:
            dx, dy, target = (
                *[int(i) for i in split_line[2].split(",")],
                sp.Symbol(split_line[-1]),
            )
            return [
                sp.Eq(letter - dx, target),
                sp.Eq(letter - dy, target),
                [letter, target],
            ]

        elif " between " in line:
            first, last = sp.Symbol(split_line[-3]), sp.Symbol(split_line[-1])
            return [
                sp.Eq((first + last) / 2, letter),
                sp.Eq((first + last) / 2, letter),
                [letter, first, last],
            ]
        else:
            raise ValueError

    def part1(self):
        instructions = self.parse_as_lines()
        parsed_instructions = {}
        known = {}
        needed = defaultdict(set)
        for line in instructions:
            split_line = line.split(" ")
            letter = split_line[0]
            parsed_instructions[letter] = line
            self.handle_line(line, known, needed)

        while "SHOVEL" not in known:
            needed_items = needed.copy().items()
            for letter, reqs in needed_items:
                if all(i in known for i in reqs):
                    line = parsed_instructions[letter]
                    self.handle_line(line, known, needed)
                    del needed[letter]
        return known["SHOVEL"]

    def part2(self):
        instructions = self.parse_as_lines()

        x_eq, y_eq, symbols = [], [], set()
        for line in instructions:
            x, y, s = self.linear_line(line)
            x_eq.append(x)
            y_eq.append(y)
            for i in s:
                symbols.add(i)

        symbols = sorted(list(symbols), key=str)
        (x_sol,) = sp.linsolve(x_eq, symbols)
        (y_sol,) = sp.linsolve(y_eq, symbols)
        merged_x = zip(symbols, x_sol)
        merged_y = zip(symbols, y_sol)
        return (dict(merged_x)[sp.Symbol("X")], dict(merged_y)[sp.Symbol("X")])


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
