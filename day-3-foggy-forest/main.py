from collections import Counter
from collections import defaultdict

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

TREE = "#"
GROUND = "."


def main():
    with open("input.txt", "r") as f:
        lines = f.readlines()

    # rows = len(lines)
    # cols = len(lines[0])

    grid_map = [list(line.strip()) for line in lines]

    # print(grid_map[0][1])

    # Get the (x,y) coordinates of every tree from the grid.
    tree_map = [
        (x, y)
        for y, row in enumerate(grid_map)
        for x, symbol in enumerate(row)
        if symbol == TREE
    ]

    # first_row = [x for x, y in tree_map if y == 0]
    # print(first_row)
    """    for i in range(len(grid_map)):
        # print(f"Row: {i} Trees: {[x for x, y in tree_map if y == i]}")
        current_row = [x for x, y in tree_map if y == i]
        matches = dict((key, i) for key in current_row)
        j = i + 1
        while j < len(grid_map):
            search_row = [
                x for x, y in tree_map if y == j
            ]  # this is a horrible way to do this lol
    """

    """
    I'm thinking I should actually use a dictionary. 
    Like maybe just:
    trees = {y: x[]}
    """
    trees_dict = {i: [x for x, y in tree_map if y == i] for i in range(len(grid_map))}
    # print(trees_dict.get(2))
    freq_dict = defaultdict(list)
    for y_key in trees_dict:
        tree_list = trees_dict.get(y_key)
        if tree_list is not None:
            for x_val in tree_list:
                freq_dict[x_val].append(y_key)
    print(freq_dict.get(8))


"""Brute-force I think find every matching x val across rows,
    then check if those matches have a cooresponding one.
    Will go top down left right to avoid duplication .. and I'll just increase a count
    rather than moving on because multiple could exist per row and col.."""

if __name__ == "__main__":
    main()
