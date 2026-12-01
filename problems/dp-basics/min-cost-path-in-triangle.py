import sys

sys.setrecursionlimit(2000000)


def solve(i, j, n, arr, dp):
    if i > n - 1:
        return sys.maxsize

    if i == n - 1:
        return arr[i][j]

    if dp[i][j]:
        return dp[i][j]

    option1 = solve(i + 1, j, n, arr, dp)

    option2 = solve(i + 1, j + 1, n, arr, dp)

    dp[i][j] = arr[i][j] + min(option1, option2)

    return dp[i][j]


def main():
    data = map(int, sys.stdin.read().split())
    n = next(data)
    arr = [[next(data) for _ in range(i)] for i in range(1, n + 1)]

    dp = [[None] * i for i in range(1, n + 1)]

    sys.stdout.write(str(solve(0, 0, n, arr, dp)))


if __name__ == "__main__":
    main()
