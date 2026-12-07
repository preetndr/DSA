import sys


def solve(day: int, buy: bool, prices: list[int], dp) -> int:

    if day < 0:
        return 0

    if dp[day][buy] is not None:
        return dp[day][buy]

    ans1 = solve(day - 1, buy, prices, dp)
    ans2 = ans1
    if buy:
        ans2 = -prices[day] + solve(day - 1, False, prices, dp)
    else:
        ans2 = prices[day]

    dp[day][buy] = max(ans1, ans2)

    return dp[day][buy]


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, prices = data[0], data[:0:-1]
    dp = [[None] * 2 for _ in range(n)]
    sys.setrecursionlimit(n + 100)
    sys.stdout.write(str(solve(n - 1, True, prices, dp)))


main()
