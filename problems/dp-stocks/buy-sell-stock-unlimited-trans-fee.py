import sys


def solve(n, buy, f, prices, dp):

    if n < 0:
        return 0

    if dp[n][buy] is not None:
        return dp[n][buy]

    ans1 = solve(n - 1, buy, f, prices, dp)
    ans2 = ans1
    if buy:
        ans2 = -prices[n] + solve(n - 1, False, f, prices, dp)
    else:
        ans2 = prices[n] + solve(n - 1, True, f, prices, dp) - f

    dp[n][buy] = max(ans1, ans2)

    return dp[n][buy]


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, f, prices = data[0], data[1], data[:1:-1]
    dp = [[None] * (2) for _ in range(n)]
    sys.setrecursionlimit(n + 100)
    sys.stdout.write(str(solve(n - 1, True, f, prices, dp)))


main()
