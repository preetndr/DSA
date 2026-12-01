import sys

sys.setrecursionlimit(2000000)


class Solution:
    def __init__(self, n):
        self.dp = [-1] * (n + 1)

    def solve(self, n):
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        if self.dp[n] != -1:
            return self.dp[n]

        self.dp[n] = (self.solve(n - 1) + self.solve(n - 2) + self.solve(n - 3)) % (
            10**9 + 7
        )

        return self.dp[n]


def main():
    n = int(sys.stdin.read().strip())

    sys.stdout.write(str(Solution(n).solve(n)))


if __name__ == "__main__":
    main()
