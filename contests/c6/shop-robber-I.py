import sys


# ===================== Implement this =====================
class Solution:
    def maxValue(
        self,
        n,
        W: int,
        weights: list[int],
        values: list[int],
        special: list[int],
        dp,
    ) -> int:

        if n < 0:
            return 0

        if dp[n][W] is not None:
            return dp[n][W]

        ans1 = self.maxValue(n - 1, W, weights, values, special, dp)

        ans2 = ans1
        if W - weights[n] >= 0 and n not in special:
            ans2 = values[n] + self.maxValue(
                n - 1, W - weights[n], weights, values, special, dp
            )

        dp[n][W] = max(ans1, ans2)

        return dp[n][W]


# ===================== I/O driver (do not modify) =====================
def main():
    data = sys.stdin.buffer.read().split()
    n, W = int(data[0]), int(data[1])
    weights = list(map(int, data[2 : 2 + n]))
    values = list(map(int, data[2 + n : 2 + 2 * n]))
    K = int(data[2 + 2 * n])
    special = list(map(int, data[3 + 2 * n : 3 + 2 * n + K]))

    special_weight = 0
    special_value = 0
    special_set = set()
    for i in range(K):
        special_weight += weights[special[i] - 1]
        special_value += values[special[i] - 1]
        special_set.add(special[i] - 1)

    W -= special_weight
    dp = [[None] * (W + 1) for _ in range(n)]

    ans = (
        -1
        if W < 0
        else special_value
        + Solution().maxValue(n - 1, W, weights, values, special_set, dp)
    )
    sys.stdout.write(str(ans))


main()
