import heapq
import sys


def solve(arr, k):
    n = len(arr)
    k = min(k, n)
    if k <= 0:
        return []

    h = [[-arr[i], -i] for i in range(k)]

    heapq.heapify(h)
    for i in range(k, n):
        heapq.heappushpop(h, [-arr[i], -i])

    return reversed([-heapq.heappop(h)[1] for _ in range(k)])


def main():
    data = map(int, sys.stdin.read().split())
    it = lambda: next(data)
    n, m, k = it(), it(), it()

    arr = [sum(it() for _ in range(m)) for _ in range(n)]

    sys.stdout.write(" ".join(map(str, solve(arr, k))))


main()
