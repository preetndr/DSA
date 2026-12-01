import sys

sys.setrecursionlimit(200000000)


def solve(i, k, n, arr, dp):
    if i == n - 1:
        return 0

    best = sys.maxsize
    for j in range(1, k + 1):
        option = (
            abs(arr[i] - arr[i + j])
            + (solve(i + j, k, n, arr, dp) if dp[i + j] is None else dp[i + j])
            if i + j < n
            else sys.maxsize
        )

        best = min(best, option)

    dp[i] = best
    return best


def main():
    data = list(map(int, sys.stdin.read().split()))

    n, k = data[0], data[1]
    arr = data[2:]
    dp = [None] * n

    sys.stdout.write(str(solve(0, k, n, arr, dp)))


if __name__ == "__main__":
    main()
