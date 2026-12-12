from collections import defaultdict


def main():
    """
    Not gonna lie this one feels tricky but I have a theory.

    I think what we can do is just simply remove the ?? or rather extract the remaining text,
    note the position and count of the '?' and then attempt to fill in the pattern with the extracted
    chars.

    That won't really work though need to note the position of the '?' and probably do like a find and replace.
    I also don't really understand the intended input is it jsut the string or also a number for repetitions?

    ohh is this kind of like a combination longest substring..
    basically the longest streak of uninterupted  but what if you had:
    "a???b???c" and the solution would be "abcabcabc"
    """

    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    map_list = []
    for line in lines:
        chars_index = {i: c for i, c in enumerate(line)}
        map_list.append(chars_index)

    print(map_list[0].items())


if __name__ == "__main__":
    main()
