import sys


def main():
    n = int(sys.stdin.read().strip())

    dp = [0, 1, 1] + ([None] * (n - 2))
    for idx in range(3, n + 1):
        dp[idx] = (dp[idx - 1] + dp[idx - 2] + dp[idx - 3]) % (10**9 + 7)

    sys.stdout.write(str(dp[n]))


if __name__ == "__main__":
    main()
