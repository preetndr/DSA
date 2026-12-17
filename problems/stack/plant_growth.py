import sys


def solve(arr):
    stack = []
    parent = [None] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()
        if stack:
            parent[i] = stack[-1]
        stack.append(i)

    g_parents = 0
    for i in range(len(parent)):
        if parent[i] and parent[parent[i]]:
            g_parents += 1
    return g_parents


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(str(solve(data[1:])))


main()
