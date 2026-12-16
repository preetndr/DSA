import sys

sys.setrecursionlimit(100000)


def in_directions(row, col, grid):
    if "Q" in grid[row][:col]:
        return True

    for r in range(row):
        if "Q" in grid[r][col]:
            return True

    c = col - 1
    for r in range(row - 1, -1, -1):
        if c > -1 and "Q" == grid[r][c]:
            return True
        c -= 1

    c = col + 1
    for r in range(row - 1, -1, -1):
        if c < len(grid) and "Q" == grid[r][c]:
            return True
        c += 1

    return False


def f(row, col, ans, grid):
    if col == len(grid):
        return

    if row == len(grid):
        ans.append([r[:] for r in grid])
        return

    if not in_directions(row, col, grid):
        grid[row][col] = "Q"
        f(row + 1, 0, ans, grid)
        grid[row][col] = "."

    f(row, col + 1, ans, grid)


def main():
    n = int(sys.stdin.read().strip())
    ans = []
    grid = [["."] * n for _ in range(n)]
    f(0, 0, ans, grid)

    sys.stdout.write(
        str(len(ans))
        + "\n"
        + "\n\n".join("\n".join("".join(r) for r in g) for g in ans)
    )


if __name__ == "__main__":
    main()
