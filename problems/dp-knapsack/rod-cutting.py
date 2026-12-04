import sys


def solve(i, n, prices, dp):
    if i <= 0 or n == 0:
        return 0

    if dp[i][n] is not None:
        return dp[i][n]

    ans1 = solve(i - 1, n, prices, dp)

    ans2 = ans1
    if n - i >= 0:
        ans2 = prices[i] + solve(i, n - i, prices, dp)

    dp[i][n] = max(ans1, ans2)
    return dp[i][n]


def main():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    prices = [0] + data[1:]

    dp = [[None] * (n + 2) for _ in range(n + 1)]
    sys.setrecursionlimit(n + n + 100)
    sys.stdout.write(str(solve(n, n, prices, dp)))


if __name__ == "__main__":
    main()
