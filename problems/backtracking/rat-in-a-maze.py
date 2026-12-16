import sys

sys.setrecursionlimit(200000)


def solve(i, j, n, blocked, ans, curr):

    if i < 0 or j < 0 or i >= n or j >= n or not blocked[i * n + j]:
        return

    if i == n - 1 and j == n - 1:
        ans.append(list(curr))
        return

    blocked[i * n + j] = 0

    curr.append("D")
    solve(i + 1, j, n, blocked, ans, curr)
    curr.pop()

    curr.append("L")
    solve(i, j - 1, n, blocked, ans, curr)
    curr.pop()

    curr.append("R")
    solve(i, j + 1, n, blocked, ans, curr)
    curr.pop()

    curr.append("U")
    solve(i - 1, j, n, blocked, ans, curr)
    curr.pop()

    blocked[i * n + j] = 1


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, arr = data[0], data[1:]
    ans = []
    solve(0, 0, n, arr, ans, [])

    sys.stdout.write(f"{str(len(ans))}\n" + "\n".join("".join(x) for x in ans))


if __name__ == "__main__":
    main()
