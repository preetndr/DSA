import sys

sys.setrecursionlimit(2000000)


def main():
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    arr = data[1:]

    def solve(i, n):
        if i > n:
            return 0

        if i == n:
            return arr[i]

        if dp[i] is not None:
            return dp[i]

        option1 = solve(i + 1, n)

        option2 = arr[i] + solve(i + 2, n)

        dp[i] = max(option1, option2)

        return dp[i]

    if n == 1:
        ans = solve(0, n - 1)
    else:
        dp = [None] * n
        a = solve(0, n - 2)
        dp = [None] * n
        b = solve(1, n - 1)

        ans = max(a, b)

    sys.stdout.write(str(ans))


if __name__ == "__main__":
    main()
