import heapq
import sys


class Median_Finder:
    def __init__(self):
        self.left = []  # Max Heap
        self.right = []  # Min Heap

    #     def add_num(self, num: int):

    #         if not self.left_heap:
    #             self.left_heap.append(-num)
    #             return

    #         if not self.right_heap:
    #             self.right_heap.append(num)
    #             if self.right_heap[0] < -self.left_heap[0]:
    #                 self.left_heap[0], self.right_heap[0] = (
    #                     -self.right_heap[0],
    #                     -self.left_heap[0],
    #                 )
    #             return

    #         if num < -self.left_heap[0]:
    #             if len(self.left_heap) == len(self.right_heap):
    #                 pop_val = -heapq.heappushpop(self.left_heap, -num)
    #                 heapq.heappush(self.right_heap, pop_val)
    #             else:
    #                 heapq.heappush(self.left_heap, -num)

    #         else:
    #             if len(self.right_heap) > len(self.left_heap):
    #                 pop_val = heapq.heappushpop(self.right_heap, num)
    #                 heapq.heappush(self.left_heap, -pop_val)
    #             else:
    #                 heapq.heappush(self.right_heap, num)

    #     def find_median(self) -> float:
    #         if not self.right_heap:
    #             return float(-self.left_heap[0])

    #         return (
    #             round((-self.left_heap[0] + self.right_heap[0]) / 2, 5)
    #             if len(self.left_heap) == len(self.right_heap)
    #             else float(self.right_heap[0])
    #         )
    def add_num(self, num: int) -> None:
        if len(self.left) == len(self.right):
            heapq.heappush(self.left, -heapq.heappushpop(self.right, num))
        else:
            heapq.heappush(self.right, -heapq.heappushpop(self.left, -num))

    def find_median(self) -> float:
        if len(self.left) > len(self.right):
            return float(-self.left[0])
        return (-self.left[0] + self.right[0]) / 2


def main():
    data = map(int, sys.stdin.read().split())

    mf = Median_Finder()
    ans = []

    q = next(data)
    for _ in range(q):
        if next(data) == 1:
            mf.add_num(next(data))
        else:
            ans.append(mf.find_median())

    sys.stdout.write("\n".join(map(str, ans)))


main()
