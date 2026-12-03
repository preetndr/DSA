import sys

sys.setrecursionlimit(100000)


def solve(i, w, n, values, weights, dp):
    if i == n:
        return 0

    if dp[i][w] is not None:
        return dp[i][w]

    ans1 = solve(i + 1, w, n, values, weights, dp)

    ans2 = 0
    if w - weights[i] >= 0:
        ans2 = values[i] + solve(i + 1, w - weights[i], n, values, weights, dp)

    dp[i][w] = max(ans1, ans2)

    return dp[i][w]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, w = data[0], data[1]

    weights = data[2 : 2 + n]
    values = data[2 + n : 2 + n + n]

    dp = [[None] * (w + 1) for _ in range(n)]

    sys.stdout.write(str(solve(0, w, n, values, weights, dp)))


if __name__ == "__main__":
    main()
