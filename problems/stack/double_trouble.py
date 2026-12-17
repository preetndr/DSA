import sys


def solve(s):
    stack = []

    for c in s:
        if stack and stack[-1] == c:
            stack.pop()
        else:
            stack.append(c)

    return "".join(stack)


def main():
    data = sys.stdin.read().strip()

    sys.stdout.write(solve(data))


main()
