import argparse
from collections import defaultdict
from functools import reduce

from helpers.solver_base import SolverBase


class Solver(SolverBase):
    def __init__(self, test=False):
        self.test = test

    def build_adj(self):
        lines = self.parse_as_lines()
        adj = defaultdict(set)
        for line in lines:
            a, b = line.split("-")
            for i in b.split(","):
                adj[a].add(i)
                adj[i].add(a)
        return adj

    def part1(self):
        adj = self.build_adj()
        sorted_adj = sorted(adj.items(), key=lambda x: len(x[1]))
        corner_dicts = [
            self.search(adj, corner[0]).items() for corner in sorted_adj[:4]
        ]
        return reduce(lambda x, y: x & y, corner_dicts)

    def search(self, adj, start, end=None):
        seen = {}
        idx = 0
        unvisited = [(start, idx)]

        while unvisited:
            curr, idx = unvisited.pop(0)
            seen[curr] = idx
            for i in adj[curr]:
                if i not in seen:
                    if (i, idx + 1) not in unvisited:
                        unvisited.append((i, idx + 1))
                        if end and i == end:
                            seen[i] = idx + 1
                            return seen
        return seen

    def part2(self):
        if self.test:
            coords = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
            target = "7"
        else:
            coords = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
            target = "2026"

        adj = self.build_adj()
        grid = self.build_grid(adj)
        all_grids = self.flip_and_spin(grid)
        for grid in all_grids:
            adj_x, adj_y = grid["1"][0] - coords["1"][0], grid["1"][1] - coords["1"][1]
            if all(
                (grid[i][0] - adj_x, grid[i][1] - adj_y) == j for i, j in coords.items()
            ):
                return grid[target][0] - adj_x, grid[target][1] - adj_y

    def build_grid(self, adj):
        sorted_adj = sorted(adj.items(), key=lambda x: len(x[1]))
        corner_dict = self.search(adj, sorted_adj[0][0])
        corners = sorted_adj[1:4]
        close_corner = sorted(corners, key=lambda x: corner_dict[x[0]])[0][0]
        close_corner_dict = self.search(adj, close_corner)
        side_len = corner_dict.get(close_corner)
        grid = {}
        for point in corner_dict.keys():
            x = (corner_dict[point] - close_corner_dict[point] + side_len) // 2
            y = (corner_dict[point] + close_corner_dict[point] - side_len) // 2
            grid[point] = (x, y)

        return grid

    def flip_and_spin(self, grid):
        for flip_x in (-1, 1):
            for flip_y in (-1, 1):
                for swap in (True, False):
                    new_grid = {}
                    for val, p in grid.items():
                        if swap:
                            y, x = p
                        else:
                            x, y = p
                        new_grid[val] = (x * flip_x, y * flip_y)
                    yield new_grid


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
