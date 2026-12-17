import sys


def solve(arr):
    n = len(arr)
    stack = []
    ans = [None] * n
    for i in range(n * 2 - 1, -1, -1):
        while stack and stack[-1] <= arr[i % n]:
            stack.pop()
        ans[i % n] = str(stack[-1]) if stack else "-1"
        stack.append(arr[i % n])

    return ans


def main():
    data = map(int, sys.stdin.read().split())
    it = lambda: next(data)
    ans = []

    for _ in range(it()):
        query = []
        for i in range(it()):
            query.append(it())
        ans.append(" ".join(solve(query)))

    sys.stdout.write("\n".join(ans))


main()
