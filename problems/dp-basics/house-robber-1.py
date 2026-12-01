import sys

sys.setrecursionlimit(2000000)


def main():
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    arr = data[1:]
    dp = [None] * n

    def solve(i):
        if i >= n:
            return 0

        if i == n - 1:
            return arr[i]

        if dp[i] is not None:
            return dp[i]

        option1 = solve(i + 1)

        option2 = arr[i] + solve(i + 2)

        dp[i] = max(option1, option2)

        return dp[i]

    sys.stdout.write(str(solve(0)))


if __name__ == "__main__":
    main()
