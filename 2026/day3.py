import argparse

from utils import read_input

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("part", type=int, choices=[1, 2])
    args = parser.parse_args()

    tree_map = read_input("input.txt")
    n, m = len(tree_map), len(tree_map[0])

    if args.part == 1:
        n_squares = 0
        for i in range(n):
            for j in range(m):
                if tree_map[i][j] == "#":
                    max_size = min(n - i, m - j)
                    for size in range(1, max_size):
                        if (
                            tree_map[i + size][j] == "#"
                            and tree_map[i][j + size] == "#"
                            and tree_map[i + size][j + size] == "#"
                        ):
                            n_squares += 1

        print("Part 1:", n_squares)

    if args.part == 2:
        n_squares = 0
        for i in range(n):
            for j in range(m):
                if tree_map[i][j] == "#":
                    for k in range(0, n - i):
                        for l in range(1, m - j):
                            x1, y1, x2, y2, x3, y3 = i + k, j + l, i + k + l, j + l - k, i + l, j - k
                            if (
                                x1 < 0
                                or x1 >= n
                                or y1 < 0
                                or y1 >= m
                                or x2 < 0
                                or x2 >= n
                                or y2 < 0
                                or y2 >= n
                                or x3 < 0
                                or x3 >= n
                                or y3 < 0
                                or y3 >= n
                            ):
                                continue
                            elif tree_map[x1][y1] == "#" and tree_map[x2][y2] == "#" and tree_map[x3][y3] == "#":
                                n_squares += 1

        print("Part 2:", n_squares)
