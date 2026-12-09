import sys


def solve(i, j, s, t, dp):

    if i == len(s):
        return len(t) - j
    if j == len(t):
        return len(s) - i

    if dp[i][j] is not None:
        return dp[i][j]

    ans1 = ans2 = ans3 = float("inf")
    if s[i] == t[j]:
        ans1 = solve(i + 1, j + 1, s, t, dp)
    else:
        ans2 = 1 + solve(i + 1, j, s, t, dp)
        ans3 = 1 + solve(i, j + 1, s, t, dp)

    dp[i][j] = min(ans1, ans2, ans3)

    return dp[i][j]


def main():
    data = sys.stdin.read().split()
    s, t = list(data[0]), list(data[1])
    i, j = len(s), len(t)
    dp = [[None] * j for _ in range(i)]
    sys.setrecursionlimit(i + j + 100)
    sys.stdout.write(str(solve(0, 0, s, t, dp)))


main()
