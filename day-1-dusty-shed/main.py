from collections import Counter


def mult_ids(id_freq):
    product = 1
    for numfreq in id_freq:
        num, _ = numfreq
        product *= int(num)
    return product


def main():
    """
    Part 1:
        What do you get if you multiply together the three IDs which appear
        most often?
    """
    lines = []
    with open("input.txt", "r") as input_file:
        lines = input_file.read().splitlines()

    counts = Counter(lines)
    top_three = counts.most_common(3)

    first_answer = mult_ids(top_three)

    print(f"First Answer: {first_answer}")

    """
    Part 2: 
        What do you get if you multiply together the three IDs which appear 
        least often?
    """
    least_three = counts.most_common()[-3:]
    second_answer = mult_ids(least_three)
    print(f"Second Answer: {second_answer}")


if __name__ == "__main__":
    main()
