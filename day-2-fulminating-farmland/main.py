"""
Starting at a red waypoint, what distance would the program
cause the robot to travel?

The waypoints are always laid out like roygbvroygbv
- would be helpful to automatically compute the distance between the letters,
like the distance to the next waypoint of the same color is always 6

0 r
1 o
2 y
3 g
4 b
5 v
6 r

I think we can setup something like the distance between two points is the
diff of their indeces unless it's the next same color then it's just 6
"""


def main():
    waypoints = ["r", "o", "y", "g", "b", "v"]

    program = ""
    with open("input.txt", "r") as programfile:
        program = list(programfile.read())

    print(program)

    curr_idx = waypoints.index("r")
    total_distance = 0
    for c in program:
        distance = 0
        if c in waypoints:
            next_idx = waypoints.index(c)
        else:
            break

        if next_idx == curr_idx:
            distance += 6

        else:
            distance += next_idx - curr_idx
        print(
            f"The train starts at {waypoints[curr_idx]} and ends at {waypoints[next_idx]} moving {distance} distance."
        )
        total_distance += distance
        curr_idx = next_idx


if __name__ == "__main__":
    main()
