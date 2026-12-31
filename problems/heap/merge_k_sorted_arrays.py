import heapq
import sys
from collections import deque


def solve(arr: list[deque], rows, cols):
    h = [[arr[row].popleft(), row] for row in range(rows)]
    ans = []
    heapq.heapify(h)

    for _ in range(rows * cols):
        min_row = h[0][1]
        if arr[min_row]:
            ans.append(heapq.heappushpop(h, [arr[min_row].popleft(), min_row])[0])
        else:
            ans.append(heapq.heappop(h)[0])

    ans.extend(h)

    return ans


def main():
    data = map(int, sys.stdin.read().split())
    n, m = next(data), next(data)
    arr = [deque([next(data) for _ in range(m)]) for _ in range(n)]
    sys.stdout.write(" ".join(map(str, solve(arr, n, m))))


main()
