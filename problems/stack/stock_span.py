import sys


def solve(arr):
    stack = []
    ans = [None] * len(arr)
    for i in range(len(arr)):
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()
        ans[i] = str(i - (stack[-1] if stack else -1))
        stack.append(i)

    return ans


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(" ".join(solve(data[1:])))


main()
