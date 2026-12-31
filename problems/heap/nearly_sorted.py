import heapq
import sys


def solve(data, k):
    h = data[:k]
    n = len(data)
    heapq.heapify(h)

    for i in range(k, n):
        data[i - k] = heapq.heappushpop(h, data[i])

    for i in range(n - k, n):
        data[i] = heapq.heappop(h)

    return data


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(" ".join(map(str, solve(data[2:], data[1]))))


main()
