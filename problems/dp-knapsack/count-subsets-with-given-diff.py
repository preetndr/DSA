import sys

sys.setrecursionlimit(100000)


def solve(n, target, arr, dp):
    if n < 0:
        return 1 if target == 0 else 0

    if dp[n][target] is not None:
        return dp[n][target]

    ans1 = solve(n - 1, target, arr, dp)
    ans2 = 0
    if target - arr[n] >= 0:
        ans2 = solve(n - 1, target - arr[n], arr, dp)

    dp[n][target] = ans1 + ans2
    return dp[n][target]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, d = data[0], data[1]
    arr = data[2:]
    total = sum(arr)

    if (d + total) % 2 == 0:
        target = (d + total) // 2
        dp = [[None] * (target + 1) for _ in range(n)]
        ans = solve(n - 1, target, arr, dp)
    else:
        ans = 0

    sys.stdout.write(str(ans))


if __name__ == "__main__":
    main()
