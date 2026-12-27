

import sys


def clean_name(name):
    """Keep only letters, lowercase."""
    return [c for c in name.lower() if c.isalpha()]


def remove_common(a, b):
    """Cancel each common letter once. Return the remaining letters."""
    a, b = a[:], b[:]          # work on copies
    for ch in a[:]:
        if ch in b:
            a.remove(ch)
            b.remove(ch)
    return a, b


def flames(count):
    res = ["Friends", "Lovers", "Affectionate",
           "Marriage", "Enemies", "Siblings"]

    while len(res) > 1:
        idx = (count % len(res)) - 1
        if idx >= 0:
            res = res[idx + 1:] + res[:idx]
        else:
            res.pop()
    return res[0]


if __name__ == "__main__":
    n1 = clean_name(input("Player 1 name: "))
    n2 = clean_name(input("Player 2 name: "))

    if not n1 or not n2:
        print("Please enter valid names (letters only).")
        sys.exit()

    left1, left2 = remove_common(n1, n2)
    count = len(left1) + len(left2)

    print("Remaining letters:", count)
    print("Relationship status:", flames(count))