import sys

sys.setrecursionlimit(100000)


def solve(n, subset, s, arr, dp):
    if n < 0:
        return subset == s

    if dp[n][subset] is not None:
        return dp[n][subset]

    ans1 = solve(n - 1, subset, s, arr, dp)
    ans2 = 0
    if subset + arr[n] <= s:
        ans2 = solve(n - 1, subset + arr[n], s, arr, dp)

    dp[n][subset] = (ans1 + ans2) % (10**9 + 7)
    return dp[n][subset]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, s = data[0], data[1]
    arr = data[2:]

    dp = [[None] * (s + 1) for _ in range(n)]

    sys.stdout.write(str(solve(n - 1, 0, s, arr, dp)))


if __name__ == "__main__":
    main()
