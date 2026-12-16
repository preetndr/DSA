import sys


def solve(s):
    count = 0
    max_depth = 0
    for c in s:
        if c == "(":
            count += 1
            max_depth = max(max_depth, count)
        elif c == ")":
            count -= 1

    return max_depth


def main():
    data = sys.stdin.read().split()

    sys.stdout.write(str(solve(data[0])))


main()
