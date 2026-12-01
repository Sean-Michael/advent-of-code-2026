from collections import Counter


def main():
    lines = []
    with open("input.txt", "r") as input_file:
        lines = input_file.read().splitlines()

    counts = Counter(lines)
    # print(counts)
    top_three = counts.most_common(3)
    print(top_three)

    product = 1
    for numfreq in top_three:
        num, _ = numfreq
        product *= int(num)

    print(product)


if __name__ == "__main__":
    main()
