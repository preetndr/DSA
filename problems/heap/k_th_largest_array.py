import heapq
import sys


def solve(arr, k):
    h = []
    for i in range(len(arr)):
        heapq.heappush(h, arr[i])
        if len(h) > k:
            heapq.heappop(h)
    return h[0]


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(str(solve(data[2:], data[1])))


main()
