import sys

sys.setrecursionlimit(10000)


def solve(n, w, weights, values, dp):
    if n < 0 or w == 0:
        return 0

    if dp[n][w] is not None:
        return dp[n][w]

    ans1 = solve(n - 1, w, weights, values, dp)

    ans2 = 0
    if w - weights[n] >= 0:
        ans2 = values[n] + solve(n, w - weights[n], weights, values, dp)

    dp[n][w] = max(ans1, ans2)

    return dp[n][w]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, w = data[0], data[1]
    values, weights = data[2 : 2 + n], data[2 + n :]
    dp = [[None] * (w + 1) for _ in range(n)]

    sys.stdout.write(str(solve(n - 1, w, weights, values, dp)))


if __name__ == "__main__":
    main()
