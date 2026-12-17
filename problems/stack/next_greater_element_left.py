import sys


def solve(arr):
    stack = []
    ans = []
    for e in arr:
        while stack and stack[-1] <= e:
            stack.pop()
        ans.append(str(stack[-1]) if stack else "X")
        stack.append(e)
    return ans


def main():
    data = list(map(int, sys.stdin.read().split()))
    sys.stdout.write(" ".join(solve(data[1:])))


main()
