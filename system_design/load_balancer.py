import sys

NONE = -1


class LoadBalancer:
    """Inside this class, the servers have the numbers 0 .. n-1."""

    def __init__(self, server_count):
        self.working = [True] * server_count  # working[i] = is server i working?
        self.turn = 0  # the server whose turn it is

    def set_working(self, server, is_working):
        self.working[server] = is_working

    def next_server(self):
        """Return the server that gets this request, or NONE if no server is working."""
        # TODO: start from self.turn and skip the servers that are not working.
        #       Do not forget to change self.turn for the next request
        n = len(self.working)
        for _ in range(n):
            server = self.turn
            self.turn = (self.turn + 1) % n
            if self.working[server]:
                return server
        return NONE


def main():
    first_line, *lines = sys.stdin.read().splitlines()
    server_count, events = map(int, first_line.split())
    balancer = LoadBalancer(server_count)
    output = []

    for line in lines[:events]:
        event, *values = line.split()
        if event == "request":
            server = balancer.next_server()
            output.append(-1 if server == NONE else server + 1)
        else:
            balancer.set_working(int(values[0]) - 1, event == "up")
    print("\n".join(map(str, output)))


if __name__ == "__main__":
    main()
