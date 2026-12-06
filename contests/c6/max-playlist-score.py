import sys


# ===================== Implement this =====================
class Solution:
    def maxScore(self, n, a: list[int], dp) -> int:
        if n < 0:
            return 0

        if dp[n] is not None:
            return dp[n]
        ans1 = self.maxScore(n - 1, a, dp)
        ans2 = a[n] + self.maxScore(n - 2, a, dp)

        dp[n] = max(ans1, ans2)
        return dp[n]


# ===================== I/O driver (do not modify) =====================
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1 : 1 + n]))
    dp = [None] * (n + 1)
    sys.setrecursionlimit(n + 100)
    sys.stdout.write(str(Solution().maxScore(n - 1, a, dp)))


main()
