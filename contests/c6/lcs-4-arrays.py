import sys


# ===================== Implement this =====================
class Solution:
    def lcsOfFour(self, A: list[int], B: list[int], C: list[int], D: list[int]) -> int:
        # TODO
        pass


# ===================== I/O driver (do not modify) =====================
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    A = list(map(int, data[1 : 1 + n]))
    B = list(map(int, data[1 + n : 1 + 2 * n]))
    C = list(map(int, data[1 + 2 * n : 1 + 3 * n]))
    D = list(map(int, data[1 + 3 * n : 1 + 4 * n]))
    print(Solution().lcsOfFour(A, B, C, D))


main()
