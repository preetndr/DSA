import sys

sys.setrecursionlimit(100000)


def in_small_grid(row, col, n, num, grid):
    left = (col // 3) * 3
    up = (row // 3) * 3

    for r in range(up, up + 3):
        if num in grid[r][left : left + 3]:
            return True

    return False

    # left = 0
    # for right in range(2, n, 3):
    #     if left <= col <= right:
    #         up = 0
    #         for down in range(2, n, 3):
    #             if up <= row <= down:
    #                 for r in range(up, down + 1):
    #                     if num in grid[r][left : right + 1]:
    #                         return True
    #             up += 3
    #     left += 3
    # return False


def f(row, col, n, grid):
    if col == n:
        row += 1
        col = 0

    if row == n:
        return True

    if grid[row][col] != ".":
        return f(row, col + 1, n, grid)

    for num in range(1, n + 1):
        num = str(num)
        if (
            num in grid[row][:]
            or num in [grid[r][col] for r in range(n)]
            or in_small_grid(row, col, n, num, grid)
        ):
            continue

        grid[row][col] = num

        if f(row, col + 1, n, grid):
            return True

        grid[row][col] = "."
    return False

    # for row in range(i, n + 1):
    #     if row == n:
    #         return True
    #     for col in range(j, n):
    #         if grid[row][col] == ".":
    #             for num in range(1, n + 2):
    #                 if num == n + 1:
    #                     return False
    #                 num = str(num)
    #                 if (
    #                     num in grid[row][:]
    #                     or num in [grid[r][col] for r in range(n)]
    #                     or in_small_grid(row, col, n, num, grid)
    #                 ):
    #                     continue

    #                 grid[row][col] = num
    #                 if f(row + 1, col + 1, n, grid):
    #                     return True

    #                 grid[row][col] = "."


def main():
    data = sys.stdin.read().split()
    grid = [[j for j in i] for i in data]

    f(0, 0, 9, grid)
    sys.stdout.write("\n".join("".join(row) for row in grid))


if __name__ == "__main__":
    main()
