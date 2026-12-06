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

    first_row = [x for x, y in tree_map if y == 0]
    print(first_row)


if __name__ == "__main__":
    main()
