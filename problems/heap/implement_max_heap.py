import sys


class Max_Heap:
    def __init__(self, values=None):
        self.heap = []
        self.build(values)

    def build(self, values):
        if not values:
            return

        for val in list(values):
            self.insert(val)

    def insert(self, val):
        self.heap.append(val)

        idx = self.size() - 1
        p_idx = (idx - 1) // 2

        while idx > 0 and self.heap[idx] > self.heap[p_idx]:
            self.heap[idx], self.heap[p_idx] = self.heap[p_idx], self.heap[idx]
            idx = p_idx
            p_idx = (idx - 1) // 2

    def remove_max(self):
        if not self.heap:
            return

        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        rm_val = self.heap.pop()
        n = self.size()
        p_idx = 0
        while True:
            largest = p_idx
            lc_idx = 2 * p_idx + 1
            rc_idx = 2 * p_idx + 2

            if lc_idx < n and self.heap[lc_idx] > self.heap[largest]:
                largest = lc_idx
            if rc_idx < n and self.heap[rc_idx] > self.heap[largest]:
                largest = rc_idx

            if largest == p_idx:
                break

            self.heap[p_idx], self.heap[largest] = self.heap[largest], self.heap[p_idx]
            p_idx = largest

        return rm_val

    def get_max(self):
        return self.heap[0] if self.heap else -1

    def size(self):
        return len(self.heap)


def main():
    data = iter(sys.stdin.read().split())
    Q = int(next(data))

    hp = Max_Heap()

    for _ in range(Q):
        type_ = int(next(data))

        if type_ == 1:
            x = int(next(data))
            hp.insert(x)
        elif type_ == 2:
            hp.remove_max()
        elif type_ == 3:
            print(hp.get_max())
        else:
            print(hp.size())


if __name__ == "__main__":
    main()
