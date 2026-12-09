import sys


# ===================== Implement this =====================
class Solution:
    def lcsOfFour(
        self, i, j, k, l, A: list[int], B: list[int], C: list[int], D: list[int], dp
    ) -> int:

        if i < 0 or j < 0 or k < 0 or l < 0:
            return 0

        if dp[i][j][k][l] is not None:
            return dp[i][j][k][l]

        if A[i] == B[j] == C[k] == D[l]:
            ans = 1 + self.lcsOfFour(i - 1, j - 1, k - 1, l - 1, A, B, C, D, dp)
        else:
            ans1 = self.lcsOfFour(i - 1, j, k, l, A, B, C, D, dp)
            ans2 = self.lcsOfFour(i, j - 1, k, l, A, B, C, D, dp)
            ans3 = self.lcsOfFour(i, j, k - 1, l, A, B, C, D, dp)
            ans4 = self.lcsOfFour(i, j, k, l - 1, A, B, C, D, dp)
            ans = max(ans1, ans2, ans3, ans4)

        dp[i][j][k][l] = ans

        return dp[i][j][k][l]


# ===================== I/O driver (do not modify) =====================
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    A = list(map(int, data[1 : 1 + n]))
    B = list(map(int, data[1 + n : 1 + 2 * n]))
    C = list(map(int, data[1 + 2 * n : 1 + 3 * n]))
    D = list(map(int, data[1 + 3 * n : 1 + 4 * n]))
    i, j, k, l = len(A), len(B), len(C), len(D)
    dp = [[[[None] * l for _ in range(k)] for _ in range(j)] for _ in range(i)]
    sys.setrecursionlimit(i + j + k + l + 100)
    sys.stdout.write(
        str(Solution().lcsOfFour(i - 1, j - 1, k - 1, l - 1, A, B, C, D, dp))
    )


main()
