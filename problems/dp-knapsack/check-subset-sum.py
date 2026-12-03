import sys


def solve(n, s, arr, dp):
    if n < 0:
        return True if s == 0 else False

    if dp[n][s] is not None:
        return dp[n][s]

    ans1 = solve(n - 1, s, arr, dp)

    ans2 = 0
    if s - arr[n] >= 0:
        ans2 = solve(n - 1, s - arr[n], arr, dp)

    dp[n][s] = ans1 or ans2

    return dp[n][s]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, s = data[0], data[1]
    arr = data[2:]
    dp = [[None] * (s + 1) for _ in range(n)]

    sys.stdout.write(str("YES" if solve(n - 1, s, arr, dp) else "NO"))


if __name__ == "__main__":
    main()
