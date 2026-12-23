import sys

from queue_using_linked_list import Queue


def solve(x):
    ans = []
    queue = Queue()
    for i in range(1, x + 1):
        queue.push(i)

    while queue.length > 1:
        ans.append(str(queue.pop()))
        move_back = queue.pop()
        queue.push(move_back)

    return [ans, queue.front()]


def main():
    x = int(sys.stdin.read().strip())

    dis_arr, rem = solve(x)

    sys.stdout.write(
        f"Discarded cards: {' '.join(dis_arr)}\nRemaining card: {str(rem)}"
    )


main()
