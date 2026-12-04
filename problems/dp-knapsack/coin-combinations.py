import sys

mod = 10**9 + 7


def solve(n, x, arr, dp):
    if x == 0:
        return 1
    if n < 0:
        return 0

    if dp[n][x] is not None:
        return dp[n][x]

    ans1 = solve(n - 1, x, arr, dp)

    ans2 = 0
    if x - arr[n] >= 0:
        ans2 = solve(n, x - arr[n], arr, dp)

    dp[n][x] = (ans1 + ans2) % mod
    return dp[n][x]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, x = data[0], data[1]
    arr = sorted(data[2:])
    dp = [[None] * (x + 1) for _ in range(n)]

    sys.setrecursionlimit(n + x + 100)
    sys.stdout.write(str(solve(n - 1, x, arr, dp)))


if __name__ == "__main__":
    main()
