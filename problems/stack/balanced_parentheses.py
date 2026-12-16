import sys


def check(open, close):
    return (
        (open == "(" and close == ")")
        or (open == "{" and close == "}")
        or (open == "[" and close == "]")
    )


MATCH = {"}": "{", "]": "[", ")": "("}


def solve(s):
    stack = []

    for c in s:
        if c in ("(", "[", "{"):
            stack.append(c)
        elif not stack or stack.pop() != MATCH[c]:
            return "No"

    return "Yes" if not stack else "No"


def main():
    data = sys.stdin.read().split()

    ans = []
    for s in data[1:]:
        ans.append(solve(s))

    sys.stdout.write("\n".join(ans))


main()
