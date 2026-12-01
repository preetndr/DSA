import sys

sys.setrecursionlimit(2000000)


def solve(i, j, n, m, arr, dp):
    if j > m - 1 or i > n - 1:
        return sys.maxsize

    if i == n - 1 and j == m - 1:
        return arr[i][j]

    if dp[i][j]:
        return dp[i][j]

    option1 = solve(i + 1, j, n, m, arr, dp)

    option2 = solve(i, j + 1, n, m, arr, dp)

    dp[i][j] = arr[i][j] + min(option1, option2)

    return dp[i][j]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, m = data[0], data[1]
    arr = [data[2 + i : 2 + i + m] for i in range(0, n * m, m)]

    dp = [[None] * m for _ in range(n)]

    sys.stdout.write(str(solve(0, 0, n, m, arr, dp)))


if __name__ == "__main__":
    main()
