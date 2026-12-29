import heapq
import sys


def solve(nums, k):
    dic = {}
    h = []
    for n in nums:
        dic[n] = dic.get(n, 0) + 1

    for key, val in dic.items():
        heapq.heappush(h, (val, key))
        if len(h) > k:
            heapq.heappop(h)

    return [str(pair[1]) for pair in reversed(h)]


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write(" ".join(map(str, solve(data[2:], data[1]))))


main()
