import sys

from queue_using_linked_list import Queue


def solve(x):
    if x <= 2:
        return str(x)
    queue = Queue()
    queue.push("1")
    queue.push("2")
    count = 2
    while count < x:
        pass
    return str(queue.back())


def main():
    x = int(sys.stdin.read().strip())

    sys.stdout.write(str(solve(x)))


main()
