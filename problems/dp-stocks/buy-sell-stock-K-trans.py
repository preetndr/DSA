import sys


def solve(n, buy, trans, prices, dp):

    if n < 0:
        return 0

    if dp[n][buy][trans] is not None:
        return dp[n][buy][trans]

    ans1 = solve(n - 1, buy, trans, prices, dp)
    ans2 = ans1
    if buy:
        ans2 = -prices[n] + solve(n - 1, False, trans, prices, dp)
    elif trans > 1:
        ans2 = prices[n] + solve(n - 1, True, trans - 1, prices, dp)
    else:
        ans2 = prices[n]

    dp[n][buy][trans] = max(ans1, ans2)

    return dp[n][buy][trans]


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, k, prices = data[0], data[1], data[:1:-1]
    dp = [[[None] * (k + 1) for i in range(3)] for _ in range(n)]
    sys.setrecursionlimit(n + 100)
    sys.stdout.write(str(solve(n - 1, True, k, prices, dp)))


main()
