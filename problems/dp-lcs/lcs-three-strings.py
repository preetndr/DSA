import sys


def solve(i, j, k, s1, s2, s3, dp):

    if i < 0 or j < 0 or k < 0:
        return 0

    if dp[i][j][k] is not None:
        return dp[i][j][k]

    ans1 = solve(i - 1, j, k, s1, s2, s3, dp)
    ans2 = solve(i, j - 1, k, s1, s2, s3, dp)
    ans3 = solve(i, j, k - 1, s1, s2, s3, dp)
    ans4 = ans3
    if s1[i] == s2[j] == s3[k]:
        ans4 = 1 + solve(i - 1, j - 1, k - 1, s1, s2, s3, dp)

    dp[i][j][k] = max(ans1, ans2, ans3, ans4)

    return dp[i][j][k]


def main():
    data = sys.stdin.read().split()
    s1, s2, s3 = data[0][::-1], data[1][::-1], data[2][::-1]
    i, j, k = len(s1), len(s2), len(s3)
    dp = [[[None] * k for a in range(j)] for _ in range(i)]
    sys.setrecursionlimit(i + j + k + 100)
    sys.stdout.write(str(solve(i - 1, j - 1, k - 1, s1, s2, s3, dp)))


main()
