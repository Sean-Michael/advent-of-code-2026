"""
--- Day 4: Perilous Pier ---

Barcodes consist of an ordered list of any of six colors:
red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

Each instruction consists of a single color, and once you push "print",
it will repeat that list of instructions until it has produced a barcode of the desired length.

The goal is to identify the shortest sequence of instructions possible.

Illegal colors marked with '?' may be replaced with any color.

Examples:

The barcode `o??v???y` requires a minimum of five instructions to reproduce, such as `ovyvo`.
These instructions would cause the barcode printer to produce `ovyvoovy`.

The barcode `??bg?v??` requires a minimum of four instructions; one way to do this is with `bvbg`, producing `bvbgbvbg`.
(I think `vvbg` would work too?)

The barcode ??b????? requires a minimum of one instruction, b, which produces bbbbbbbb.

The fully-illegible barcode ??? can be replaced by sending the printer any instructions,
so the minimum number of required instructions is one (like, for example, r, which would produce rrr)

Figure out the fewest number of instructions required to reprint each barcode in the list.
What is the total number of required instructions?
"""

from collections import defaultdict


def main():
    """
    Okay been thinking about this wrong I don't actually need to make the instructions,
    or fill-in the blanks. I need to calculate the instructions.

    Line up
    """

    with open("input.txt", "r") as f:
        barcodes = f.read().splitlines()

    total_instructions = 0
    for barcode in barcodes:
        n = 1
        print(f"processing: {barcode}")

        while n < len(barcode):
            memory = defaultdict(str)
            print(f"\tN={n}, memory={memory.items()}")
            conflict = False
            for i, c in enumerate(barcode):
                print(f"\t[{i}][{c}]")
                if c == "?":
                    print(f"\tSkipping {c} at {i}")
                elif memory[i % n] == "":
                    print("\tmemory[i % n] is None")
                    memory[i % n] = c
                else:
                    if c != memory[i % n]:
                        print(f"\tMemory miss {c} != {memory[i % n]}")
                        n += 1
                        conflict = True
                        break
            if not conflict:
                print(f"\tAdding {n} to total {total_instructions}")
                total_instructions += n
                break
        if n == len(barcode):
            total_instructions += n

    print(f"Total Instructions: {total_instructions}")


if __name__ == "__main__":
    main()
