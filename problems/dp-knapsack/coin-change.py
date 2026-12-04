import sys


def solve(n, s, arr, dp):
    if s == 0:
        return 0
    if n < 0:
        return sys.maxsize

    if dp[n][s] is not None:
        return dp[n][s]

    ans1 = solve(n - 1, s, arr, dp)

    ans2 = ans1
    if s - arr[n] >= 0:
        ans2 = 1 + solve(n, s - arr[n], arr, dp)

    dp[n][s] = min(ans1, ans2)

    return dp[n][s]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, s = data[0], data[1]
    arr = sorted(data[2:])
    dp = [[None] * (s + 1) for _ in range(n)]
    sys.setrecursionlimit(n + s + 100)

    ans = solve(n - 1, s, arr, dp)
    sys.stdout.write(str(-1 if ans == sys.maxsize else ans))


if __name__ == "__main__":
    main()
