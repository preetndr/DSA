import sys


def solve(arr):
    stack = []
    ans = 0
    for i in range(len(arr) + 1):
        curr = arr[i] if i < len(arr) else float("-inf")
        while stack and arr[stack[-1]] >= curr:
            j = stack.pop()
            prev = stack[-1] if stack else -1
            total += a[]\    
            

    return ans


def main():
    data = map(int, sys.stdin.read().split())

    ans = []
    for _ in range(next(data)):
        ans.append(str(solve([next(data) for _ in range(next(data))])))

    sys.stdout.write("\n".join(ans))


main()
