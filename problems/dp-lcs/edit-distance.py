import sys


def solve(i, j, s, t, dp):

    if i == len(s):
        return len(t) - j

    if j == len(t):
        return len(s) - i

    if dp[i][j] is not None:
        return dp[i][j]

    if s[i] == t[j]:
        dp[i][j] = solve(i + 1, j + 1, s, t, dp)
    else:
        replace = 1 + solve(i + 1, j + 1, s, t, dp)
        delete = 1 + solve(i + 1, j, s, t, dp)
        insert = 1 + solve(i, j + 1, s, t, dp)
        dp[i][j] = min(replace, delete, insert)

    return dp[i][j]


def main():
    data = sys.stdin.read().split()
    s1, s2 = list(data[0]), list(data[1])
    i, j = len(s1), len(s2)
    dp = [[None] * j for _ in range(i)]
    sys.setrecursionlimit(i + j + 100)
    sys.stdout.write(str(solve(0, 0, s1, s2, dp)))


main()
