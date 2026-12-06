"""
The map is a grid where each position either contains a tree (#) or just ground (.).
Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.


I think a key to finding a 'square' is that the y coord doesn't matter but it has to be the same for each pair,
and the x coord also has to be the same width across for all four, so the top and bottom obviously have to be aligned,
and then they have to be the same distance apart.

I'm thinking if I can get this into a 2D array it will be easier
"""

TREE = "#"
GROUND = "."


def main():
    with open("input.txt", "r") as f:
        lines = f.readlines()

    rows = len(lines)
    cols = len(lines[0])

    grid_map = [list(line.strip()) for line in lines]

    print(grid_map[0][1])


if __name__ == "__main__":
    main()
