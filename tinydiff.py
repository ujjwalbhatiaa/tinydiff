"""tinydiff: a small line-based diff tool built on longest common subsequence."""
import sys


def lcs_table(a, b):
    """Return the LCS length table for sequences a and b."""
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            if a[i] == b[j]:
                table[i][j] = table[i + 1][j + 1] + 1
            else:
                table[i][j] = max(table[i + 1][j], table[i][j + 1])
    return table


def diff(a, b):
    """Yield (tag, line) pairs where tag is ' ', '-' or '+'."""
    table = lcs_table(a, b)
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            yield " ", a[i]
            i += 1
            j += 1
        elif table[i + 1][j] >= table[i][j + 1]:
            yield "-", a[i]
            i += 1
        else:
            yield "+", b[j]
            j += 1
    for line in a[i:]:
        yield "-", line
    for line in b[j:]:
        yield "+", line


def main(argv):
    if len(argv) != 3:
        print("usage: python tinydiff.py OLD NEW", file=sys.stderr)
        return 2
    with open(argv[1]) as f:
        old = f.read().splitlines()
    with open(argv[2]) as f:
        new = f.read().splitlines()
    changed = False
    for tag, line in diff(old, new):
        if tag != " ":
            changed = True
        print(f"{tag} {line}")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
