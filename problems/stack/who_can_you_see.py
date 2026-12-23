import sys


def solve(arr):
    arr = arr[::-1]
    stack = []
    ans = []
    for e in arr:
        count = 0
        while stack and stack[-1] <= e:
            count += 1
            stack.pop()
        ans.append(str(count + (1 if stack else 0)))
        stack.append(e)

    ans = ans[::-1]

    return ans


def main():
    data = map(int, sys.stdin.read().split())
    it = lambda: next(data)
    ans = []
    for _ in range(it()):
        query = []
        for i in range(it()):
            query.append(it())
        ans.append(solve(query))

    sys.stdout.write("\n".join(" ".join(a) for a in ans))


main()
