import sys


def solve(arr):
    sub_arr = [0] * len(arr[0])
    area = 0
    for row in arr:
        sub_arr = [i + 1 if j else 0 for i, j in zip(sub_arr, row)] + [0]
        stack = []

        for i in range(len(sub_arr)):
            while stack and sub_arr[stack[-1]] >= sub_arr[i]:
                height = sub_arr[stack.pop()]
                width = i - (stack[-1] if stack else -1) - 1
                area = max(area, height * width)
            stack.append(i)
    return area


def main():
    data = sys.stdin.read().split()

    arr = [[int(c) for c in s] for s in data[2:]]

    sys.stdout.write(str(solve(arr)))


main()
