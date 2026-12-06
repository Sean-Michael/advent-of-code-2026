from collections import defaultdict
from itertools import combinations


def main():
    with open("input.txt", "r") as f:
        lines = f.readlines()

    grid_map = [list(line.strip()) for line in lines]

    tree_map = [
        (x, y)
        for y, row in enumerate(grid_map)
        for x, symbol in enumerate(row)
        if symbol == "#"
    ]

    trees_dict = defaultdict(list)
    for x, y in tree_map:
        trees_dict[y].append(x)

    squares = 0
    for i in range(len(grid_map)):
        x_vals = trees_dict.get(i)
        if x_vals:
            pairs = list(combinations(x_vals, 2))

            for p in pairs:
                a, b = p
                length = b - a
                candidates = trees_dict.get(i + length)
                if candidates and a in candidates and b in candidates:
                    squares += 1
    print(f"Part 1 Answer: {squares}")


if __name__ == "__main__":
    main()
