import sys


def solve(i, j, s1, s2, dp):
    if i == len(s1):
        return len(s2) - j
    if j == len(s2):
        return len(s1) - i

    if dp[i][j] is not None:
        return dp[i][j]

    ans1 = 1 + solve(i + 1, j, s1, s2, dp)
    ans2 = 1 + solve(i, j + 1, s1, s2, dp)
    ans3 = ans2
    if s1[i] == s2[j]:
        ans3 = 1 + solve(i + 1, j + 1, s1, s2, dp)

    dp[i][j] = min(ans1, ans2, ans3)

    return dp[i][j]


def main():
    data = sys.stdin.read().split()
    s1, s2 = list(data[0]), list(data[1])
    i, j = len(s1), len(s2)
    dp = [[None] * j for _ in range(i)]
    sys.setrecursionlimit(i + j + 100)
    sys.stdout.write(str(solve(0, 0, s1, s2, dp)))


main()
