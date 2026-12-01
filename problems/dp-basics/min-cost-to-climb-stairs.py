import sys

sys.setrecursionlimit(2000000)


def solve(i, n, arr, dp):
    if i == n + 1:
        return 0
    if i > n:
        return sys.maxsize

    if dp[i] != -1:
        return dp[i]

    dp[i] = arr[i] + min(solve(i + 1, n, arr, dp), solve(i + 2, n, arr, dp))

    return dp[i]


def main():
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    arr = [0] + data[1:]
    dp = [-1] * (n + 1)

    sys.stdout.write(str(solve(0, n, arr, dp) if n != 1 else arr[1]))


if __name__ == "__main__":
    main()
