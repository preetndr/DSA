import sys


# ===================== Implement this =====================
class Solution:
    def maxTriangleScore(self, i, j, triangle: list[list[int]], dp) -> int:

        if i == len(triangle):
            return 0

        if dp[i][j] is not None:
            return dp[i][j]
        ans1 = self.maxTriangleScore(i + 1, j, triangle, dp)
        ans2 = self.maxTriangleScore(i + 1, j + 1, triangle, dp)
        ans3 = ans2
        if j - 1 >= 0:
            ans3 = self.maxTriangleScore(i + 1, j - 1, triangle, dp)

        dp[i][j] = triangle[i][j] + max(ans1, ans2, ans3)

        return dp[i][j]


# ===================== I/O driver (do not modify) =====================
def main():
    data = sys.stdin.buffer.read().split()
    R = int(data[0])
    pos = 1
    triangle = []
    for i in range(R):
        triangle.append(list(map(int, data[pos : pos + i + 1])))
        pos += i + 1
    dp = [[None] * (i + 1) for i in range(1, R + 1)]
    sys.setrecursionlimit(R + R + 100)
    sys.stdout.write(str(Solution().maxTriangleScore(0, 0, triangle, dp)))


main()
