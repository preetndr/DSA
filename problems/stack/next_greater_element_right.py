import sys


def solve(arr):
    # arr = arr[::-1]
    stack = []
    ans = []
    for e in arr[::-1]:
        while stack and stack[-1] <= e:
            stack.pop()
        ans.append(str(stack[-1]) if stack else "X")
        stack.append(e)
    # ans = ans[::-1]
    return ans[::-1]


def main():
    data = list(map(int, sys.stdin.read().split()))
    sys.stdout.write(" ".join(solve(data[1:])))


main()
