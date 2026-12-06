import sys

mod = 10**9 + 7


# ===================== Implement this =====================
class Solution:
    def countPlaylists(self, n: int, dp) -> int:
        if n < 1:
            return 1

        if dp[n] is not None:
            return dp[n]

        ans1 = self.countPlaylists(n - 1, dp)
        ans2 = self.countPlaylists(n - 2, dp)

        dp[n] = (ans1 + ans2) % mod

        return dp[n]


# ===================== I/O driver (do not modify) =====================
def main():
    n = int(sys.stdin.read().split()[0])
    dp = [None] * (n + 1)
    sys.setrecursionlimit(n + 100)
    sys.stdout.write(str(Solution().countPlaylists(n, dp)))


main()
