import sys


def if_min_heap(arr):
    n = len(arr)

    for p in range(n):
        lc = p * 2 + 1
        rc = p * 2 + 2

        if (lc < n and arr[lc] < arr[p]) or (rc < n and arr[rc] < arr[p]):
            return False

    return True


def main():
    data = list(map(int, sys.stdin.read().split()))

    sys.stdout.write("YES" if if_min_heap(data[1:]) else "NO")


main()
