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

    trees_dict = {i: [x for x, y in tree_map if y == i] for i in range(len(grid_map))}

    squares = []
    for i in range(len(grid_map)):
        x_vals = trees_dict.get(i)
        if x_vals:
            pairs = list(combinations(x_vals, 2))

            for p in pairs:
                """
                Build a square of points:
                    ab
                    cd
                """
                a, b = p
                length = b - a
                c = (a, i + length)
                d = (b, i + length)
                candidates = trees_dict.get(i + length)
                if candidates and a in candidates and b in candidates:
                    squares.append((a, b, c, d))

    print(f"Part 1 Answer: {len(squares)}")


if __name__ == "__main__":
    main()
