import sys


def solve(i, j, s, t, dp):

    if j < 0:
        return 1

    if i < 0:
        return 0

    if dp[i][j] is not None:
        return dp[i][j]

    ans1 = solve(i - 1, j, s, t, dp)
    ans2 = 0
    if s[i] == t[j]:
        ans2 = solve(i - 1, j - 1, s, t, dp)

    dp[i][j] = ans1 + ans2
    return dp[i][j]


def main():
    data = sys.stdin.read().split()
    s, t = list(data[0]), list(data[1])
    i, j = len(s), len(t)
    dp = [[None] * j for _ in range(i)]
    sys.setrecursionlimit(i + 100)
    sys.stdout.write(str(solve(i - 1, j - 1, s, t, dp)))


main()
