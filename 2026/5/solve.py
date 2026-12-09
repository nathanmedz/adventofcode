import argparse
from itertools import product

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test

    def handle(self, button, val, part2=False):
        if button == "bksp":
            out = val // 10
        elif button == "oct":
            out = int(oct(val)[2:])
        elif "->" in button:
            a, b = button.split("->")
            out = int(str(val).replace(a, b))
        elif "/" in button:
            a = int(str(button).replace("/", ""))
            out = val // a
        elif "*" in button:
            a = int(str(button).replace("*", ""))
            out = val * a
        else:
            out = int(str(val) + button)
        if part2 and out >= 10000:
            return val
        return out

    def part1(self):
        buttons = [
            i.replace("]", "").replace("[", "") for i in self.parse_as_line().split()
        ]
        opts = (
            list(product(buttons, repeat=1))
            + list(product(buttons, repeat=2))
            + list(product(buttons, repeat=3))
        )

        seen = set()
        for seq in opts:
            seen.add(self.calc(seq))
        return sum(list(seen))

    def calc(self, seq, part2=False):
        val = 0
        for b in seq:
            val = self.handle(b, val, part2)
        return val

    def part2(self):
        seen = set()
        buttons = [
            i.replace("]", "").replace("[", "") for i in self.parse_as_line().split()
        ]
        seqs = [[i] for i in buttons]

        while seqs:
            seq = seqs.pop(0)
            val = self.calc(seq, part2=True)
            if val in seen:
                continue
            seen.add(val)
            for i in buttons:
                seqs.append(seq + [i])
        return sum(list(seen))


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
