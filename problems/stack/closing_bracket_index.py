import sys


def solve(s, p):
    stack = []

    for i in range(len(s)):
        if s[i] in "(":
            stack.append(i)
        elif s[i] == ")" and stack.pop() == p:
            return i

    return -1


def main():
    data = sys.stdin.read().split()

    sys.stdout.write(str(solve(data[0], int(data[1]))))


main()
