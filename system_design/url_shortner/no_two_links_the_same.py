import sys


class IdSet:
    """The ids that one server holds in its memory."""

    def __init__(self):
        self.next_id = 0  # the smallest id that is not used yet
        self.left = 0  # how many ids are left


class IdGenerator:
    """Inside this class, the servers have the numbers 0 .. n-1."""

    def __init__(self, server_count, set_size):
        self.set_size = set_size  # how many ids are in one set
        self.sets_given = 0  # how many sets the database has given out
        self.lost_ids = 0  # how many ids were lost in restarts
        self.servers = [
            IdSet() for _ in range(server_count)
        ]  # servers[i] = the ids that server i holds

    def new_id(self, server):
        """Return the id of the new link that this server makes."""
        # TODO: if the server has no ids left, give it the next set.
        #       Then use its smallest id
        s = self.servers[server]

        if s.left == 0:
            s.next_id = self.set_size * self.sets_given + 1
            s.left = self.set_size

            self.sets_given += 1

        id = s.next_id
        s.next_id += 1
        s.left -= 1
        return id

    def restart(self, server):
        """The server restarts and forgets the ids it had left."""
        # TODO: count the lost ids, then clear the server's set
        s = self.servers[server]
        self.lost_ids += s.left
        s.next_id = 0
        s.left = 0


def main():
    first_line, *lines = sys.stdin.read().splitlines()
    server_count, set_size, events = map(int, first_line.split())
    generator = IdGenerator(server_count, set_size)
    output = []

    for line in lines[:events]:
        event, value = line.split()
        server = int(value) - 1
        if event == "new":
            output.append(generator.new_id(server))
        else:
            generator.restart(server)
    output.append(generator.lost_ids)
    print("\n".join(map(str, output)))


if __name__ == "__main__":
    main()
