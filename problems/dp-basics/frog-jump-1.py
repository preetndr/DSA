import sys

sys.setrecursionlimit(2000000)


def solve(i, n, arr, dp):
    if i == n - 1:
        return 0

    if dp[i] is not None:
        return dp[i]

    option1 = abs(arr[i] - arr[i + 1]) + solve(i + 1, n, arr, dp)

    option2 = (
        abs(arr[i] - arr[i + 2]) + solve(i + 2, n, arr, dp)
        if i + 2 < n
        else sys.maxsize
    )

    dp[i] = min(option1, option2)

    return dp[i]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    arr = data[1:]
    dp = [None] * n

    sys.stdout.write(str(solve(0, n, arr, dp)))


if __name__ == "__main__":
    main()
