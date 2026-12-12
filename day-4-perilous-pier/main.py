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
