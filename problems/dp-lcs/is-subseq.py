import sys


def solve(i, j, s, t, dp):
    if i < 0:
        return True
    if j < 0:
        return False

    if dp[i][j] is not None:
        return dp[i][j]

    ans1 = solve(i, j - 1, s, t, dp)
    ans2 = ans1
    if s[i] == t[j]:
        ans2 = solve(i - 1, j - 1, s, t, dp)

    dp[i][j] = ans1 or ans2

    return dp[i][j]


def main():
    data = sys.stdin.read().split()
    s, t = data[0][::-1], data[1][::-1]
    i, j = len(s), len(t)
    dp = [[None] * j for _ in range(i)]
    sys.setrecursionlimit(j + 100)
    ans = "YES" if solve(i - 1, j - 1, s, t, dp) else "NO"
    sys.stdout.write(ans)


main()
