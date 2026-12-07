import sys


def solve(n, buy, prices, dp):

    if n < 0:
        return 0

    if dp[n][buy] is not None:
        return dp[n][buy]

    ans1 = solve(n - 1, buy, prices, dp)
    ans2 = ans1
    if buy:
        ans2 = -prices[n] + solve(n - 1, False, prices, dp)
    else:
        ans2 = prices[n] + solve(n - 1, True, prices, dp)

    dp[n][buy] = max(ans1, ans2)

    return dp[n][buy]


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, prices = data[0], data[:0:-1]
    dp = [[None] * (3) for _ in range(n)]
    sys.setrecursionlimit(n + 100)
    sys.stdout.write(str(solve(n - 1, True, prices, dp)))


main()
