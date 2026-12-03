import sys

sys.setrecursionlimit(100000)


def solve(n, s, target, arr, dp):
    if n < 0:
        return s == target

    if dp[n][s] is not None:
        return dp[n][s]

    ans1 = solve(n - 1, s + arr[n], target, arr, dp)

    ans2 = solve(n - 1, s, target, arr, dp)

    dp[n][s] = ans1 or ans2

    return dp[n][s]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    arr = data[1:]
    dp = [[None] * (1001 * n) for _ in range(n)]
    total = sum(arr)
    if total % 2 == 0:
        ans = "YES" if solve(n - 1, 0, total // 2, arr, dp) else "NO"
    else:
        ans = "NO"

    sys.stdout.write(str(ans))


if __name__ == "__main__":
    main()
