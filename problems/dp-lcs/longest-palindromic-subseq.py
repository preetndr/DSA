import sys


def solve(l, r, s, dp):
    if r < l:
        return 0
    if r == l:
        return 1

    if dp[l][r] is not None:
        return dp[l][r]

    if s[l] == s[r]:
        ans = 2 + solve(l + 1, r - 1, s, dp)
    else:
        ans1 = solve(l + 1, r, s, dp)
        ans2 = solve(l, r - 1, s, dp)
        ans = max(ans1, ans2)
    dp[l][r] = ans

    return dp[l][r]


def main():
    data = sys.stdin.read().split()
    s = list(data[0])
    r = len(s)
    dp = [[None] * (r) for _ in range(r)]
    sys.setrecursionlimit(r + r + 100)
    sys.stdout.write(str(solve(0, r - 1, s, dp)))


main()
