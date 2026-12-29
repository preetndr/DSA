import heapq
import sys


def solve(data, k, x):
    h = []

    for num in data:
        heapq.heappush(h, (-abs(num - x), -num))
        if len(h) > k:
            heapq.heappop(h)

    return sorted(-pair[1] for pair in h)


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(" ".join(map(str, solve(data=data[3:], k=data[1], x=data[2]))))


main()
