import sys


def solve(s, k):
    stack = []

    for c in s:
        if stack and stack[-1][0] == c:
            stack[-1][1] += 1
        else:
            stack.append([c, 1])

        if stack[-1][1] == k:
            stack.pop()

    return "".join(c * count for c, count in stack)


def main():
    data = sys.stdin.read().split()

    sys.stdout.write(solve(data[0], int(data[1])))


main()
