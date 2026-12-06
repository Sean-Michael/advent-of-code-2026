from collections import defaultdict
from itertools import combinations

"""
The map is a grid where each position either contains a tree (#) or just ground (.).
Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.


I think a key to finding a 'square' is that the y coord doesn't matter but it has to be the same for each pair,
and the x coord also has to be the same width across for all four, so the top and bottom obviously have to be aligned,
and then they have to be the same distance apart.

I'm thinking if I can get this into a 2D array it will be easier

So with the grid in an array I'm thinking I can make a dictionary or something of the position of every tree? and then I can compare that
across every line to see if there are trees that line up on the x axis in pairs?
"""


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
    freq_dict = defaultdict(list)
    for y_key in trees_dict:
        tree_list = trees_dict.get(y_key)
        if tree_list:
            for x_val in tree_list:
                freq_dict[x_val].append(y_key)

    squares = []
    for i in range(len(tree_map)):
        x_vals = trees_dict.get(i)
        if x_vals:
            pairs = list(combinations(x_vals, 2))
            # print(f"{i}: {pairs}")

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
                if c in tree_map and d in tree_map:
                    squares.append((a, b, c, d))

    print(squares)
    print(len(squares))


if __name__ == "__main__":
    main()
