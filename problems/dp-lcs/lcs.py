import sys


def solve(i, j, s, t, dp):

    if i < 0 or j < 0:
        return 0

    if dp[i][j] is not None:
        return dp[i][j]

    ans1 = solve(i - 1, j, s, t, dp)
    ans2 = solve(i, j - 1, s, t, dp)
    ans3 = ans2
    if s[i] == t[j]:
        ans3 = 1 + solve(i - 1, j - 1, s, t, dp)

    dp[i][j] = max(ans1, ans2, ans3)

    return dp[i][j]


def main():
    data = sys.stdin.read().split()
    s, t = data[0][::-1], data[1][::-1]
    i, j = len(s), len(t)
    dp = [[None] * j for _ in range(i)]
    sys.setrecursionlimit(i + j + 100)
    sys.stdout.write(str(solve(i - 1, j - 1, s, t, dp)))


main()
