import sys

sys.setrecursionlimit(10000)


def solve(n, target, arr, dp):

    if n < 0:
        return 1 if target == 0 else 0

    if dp[n][target] is not None:
        return dp[n][target]

    ans1 = solve(n - 1, target - (-1) * arr[n], arr, dp)

    ans2 = solve(n - 1, target - (+1) * arr[n], arr, dp)

    dp[n][target] = ans1 + ans2
    return dp[n][target]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, target = data[0], data[1]
    arr = data[2:]
    dp = [[None] * (abs(target) + 1 + sum(arr)) * 2 for _ in range(n)]

    sys.stdout.write(str(solve(n - 1, target, arr, dp)))


if __name__ == "__main__":
    main()
