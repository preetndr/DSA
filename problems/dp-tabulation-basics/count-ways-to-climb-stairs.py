import sys


def main():
    n = int(sys.stdin.read().strip())
    dp = [0, 1, 2]
    for i in range(3, n + 1):
        dp[i % 3] = (dp[(i - 1) % 3] + dp[(i - 2) % 3]) % (10**9 + 7)

    sys.stdout.write(str(dp[n % 3]))


if __name__ == "__main__":
    main()
