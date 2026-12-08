import argparse

waypoints = "roygbv"


class Solver:
    def __init__(self, test=False):
        self.test = test

    def parse(self):
        file = "test.txt" if self.test else "input.txt"
        with open(file, "r") as f:
            return list(f.read().strip())

    def _move(self, instructions):
        distance = 0
        curr = "r"
        for i in instructions:
            next_idx = waypoints.index(i)
            curr_idx = waypoints.index(curr)

            if next_idx <= curr_idx:
                distance += 6
            distance += next_idx - curr_idx
            curr = i
        return distance

    def part1(self):
        return self._move(self.parse())

    def part2(self):
        instructions = self.parse()
        best = "rvbgyo"
        instructions.sort(key=lambda x: best.index(x))
        return self._move(instructions)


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
