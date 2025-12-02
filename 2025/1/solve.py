import argparse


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
        curr = 50
        zeros = 0
        for line in lines:
            dir, num = line[0], int(line[1:])
            op = -1 if dir == "L" else 1
            curr = (curr + (num * op)) % 100
            if curr == 0:
                zeros += 1

        return zeros

    def part2(self):
        lines = self.parse()
        curr = 50
        zeros = 0
        for line in lines:
            dir, num = line[0], int(line[1:])
            op = -1 if dir == "L" else 1
            for _ in range(1, num + 1):
                curr = (curr + op) % 100
                if curr == 0:
                    zeros += 1

        return zeros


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
