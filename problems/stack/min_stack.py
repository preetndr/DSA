import sys


# Implement only the class below.
class MinStack:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append([x, min(x, self.stack[-1][1]) if self.stack else x])

    def pop(self):
        return self.stack.pop() if self.stack else -1

    def top(self):
        return self.stack[-1][0] if self.stack else -1

    def getMin(self):
        return self.stack[-1][1] if self.stack else -1


def main():
    data = sys.stdin.buffer.read().split()
    ptr = 0

    Q = int(data[ptr])
    ptr += 1

    st = MinStack()

    out = []

    for _ in range(Q):
        type_ = int(data[ptr])
        ptr += 1

        if type_ == 1:
            x = int(data[ptr])
            ptr += 1
            st.push(x)
        elif type_ == 2:
            st.pop()
        elif type_ == 3:
            out.append(str(st.top()))
        else:
            out.append(str(st.getMin()))

    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
