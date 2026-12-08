import argparse

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test
        self.forest = {}
        self.found = set()

    def rotate(self, a, b, c, d):
        return ((a[0] + 1, a[1]), (b[0], b[1] + 1), (c[0] - 1, c[1]), (d[0], d[1] - 1))

    def get_from_forest(self, x, y):
        return self.forest.get((x, y))

    def find_squares(self, x, y):
        diff = 1
        found = 0
        while self.get_from_forest(x + diff, y):
            a, b, c, d = (x, y), (x + diff, y), (x + diff, y + diff), (x, y + diff)

            if all([self.get_from_forest(*i) == "#" for i in [a, b, c, d]]):
                found += 1

            diff += 1

        return found

    def find_rotated_squares(self, x, y):
        diff = 1
        while self.get_from_forest(x + diff, y):
            vals = ((x, y), (x + diff, y), (x + diff, y + diff), (x, y + diff))

            for _ in range(diff):
                if all([self.get_from_forest(*i) == "#" for i in vals]):
                    self.found.add(tuple(sorted(vals)))
                vals = self.rotate(*vals)

            diff += 1

    def part1(self):
        self.forest = self.parse_as_dict()
        found = 0
        for x, y in self.forest:
            if self.get_from_forest(x, y) != "#":
                continue

            found += self.find_squares(x, y)

        return found

    def part2(self):
        self.forest = self.parse_as_dict()
        for x, y in self.forest:
            self.find_rotated_squares(x, y)

        return len(self.found)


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
