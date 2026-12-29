import heapq
import sys


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, x, y):
        return ((self.x - x) ** 2 + (self.y - y) ** 2) ** 0.5


def solve(points: list[Point], k):
    h = []

    for point in points:
        heapq.heappush(h, (-point.distance(0, 0), point))
        if len(h) > k:
            heapq.heappop(h)

    return [[pair[1].x, pair[1].y] for pair in h]


def main():
    data = map(int, sys.stdin.read().split())
    n = next(data)
    k = next(data)
    points = [Point(next(data), next(data)) for _ in range(n)]

    sys.stdout.write("\n".join(" ".join(map(str, point)) for point in solve(points, k)))


main()
