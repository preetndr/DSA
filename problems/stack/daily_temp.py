import sys


def solve(arr):
    stack = []
    ans = []
    for i in range(len(arr) - 1, -1, -1):
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()
        ans.append(str(stack[-1] - i) if stack else "0")
        stack.append(i)
    ans = ans[::-1]
    return ans


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(" ".join(solve(data[1:])))


main()
