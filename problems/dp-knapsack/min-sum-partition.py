import sys

sys.setrecursionlimit(100000)


def solve(n, subset, total, target, arr, dp):
    if n < 0:
        return abs((total - subset) - subset)

    if dp[n][subset] is not None:
        return dp[n][subset]

    ans1 = solve(n - 1, subset, total, target, arr, dp)

    ans2 = ans1
    if subset + arr[n] <= target:
        ans2 = solve(n - 1, subset + arr[n], total, target, arr, dp)

    dp[n][subset] = min(ans1, ans2)

    return dp[n][subset]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    arr = data[1:]
    total = sum(arr)
    target = total // 2

    dp = [[None] * (target + 1) for _ in range(n)]

    sys.stdout.write(str(solve(n - 1, 0, total, target, arr, dp)))


if __name__ == "__main__":
    main()
