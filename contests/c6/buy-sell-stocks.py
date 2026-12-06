import sys


# ===================== Implement this =====================
class Solution:
    def maxMoney(self, day, purse, stock, prices: list[int], dp) -> int:
        if day < 0:
            return purse

        if dp[stock][day][purse] is not None:
            return dp[stock][day][purse]

        ans1 = self.maxMoney(day - 1, purse, stock, prices, dp)
        ans2 = ans1
        if stock == 0 and prices[day] <= purse:
            ans2 = self.maxMoney(day - 1, purse - prices[day], stock + 1, prices, dp)
        ans3 = ans2
        if stock == 1:
            ans3 = self.maxMoney(day - 1, purse + prices[day], stock - 1, prices, dp)

        dp[stock][day][purse] = max(ans1, ans2, ans3)

        return dp[stock][day][purse]


# ===================== I/O driver (do not modify) =====================
def main():
    data = sys.stdin.buffer.read().split()
    n, W = int(data[0]), int(data[1])
    prices = list(map(int, data[2 : 2 + n]))[::-1]
    # Max purse = max W (100) + 50 trades (n // 2) * max profit (99) = 5050 (+1 for 0-indexing)
    dp = [[[None] * (101 + 99 * 50) for _ in range(n)] for i in range(2)]

    sys.stdout.write(str(Solution().maxMoney(n - 1, W, 0, prices, dp)))


main()
