import heapq
import sys


class Kth_Largest:
    def __init__(self, nums, k):
        self.nums = nums
        self.k = k
        self.h = self.get_heap()

    def get_heap(self):
        k = self.k
        n = len(self.nums)
        k = min(k, n)

        h = self.nums[:k]
        heapq.heapify(h)
        for i in range(k, n):
            heapq.heappushpop(h, self.nums[i])

        return h

    def add(self, val):

        if len(self.h) == self.k:
            heapq.heappushpop(self.h, val)
        else:
            heapq.heappush(self.h, val)

        return self.h[0]


def main():
    data = map(int, sys.stdin.read().split())
    it = lambda: next(data)

    k = it()
    stream = Kth_Largest([it() for _ in range(it())], k)

    sys.stdout.write("\n".join(map(str, [stream.add(it()) for _ in range(it())])))


main()
