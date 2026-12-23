import sys


def solve(arr):
    arr.append(0)
    stack = []
    area = 0
    for i in range(len(arr)):
        while stack and arr[stack[-1]] >= arr[i]:
            height = arr[stack.pop()]
            width = i - (stack[-1] if stack else -1) - 1
            area = max(area, height * width)
        stack.append(i)
    return area


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(str(solve(data[1:])))


main()
