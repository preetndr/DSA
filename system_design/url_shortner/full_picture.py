# You have already built almost every part of this system.
# Each part says which problem it comes from: copy your code from there.
import sys

SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
SYMBOLS_DICT = {ch: i for i, ch in enumerate(SYMBOLS)}
CIRCLE_SIZE = 100
NONE = -1


# ---------- Codes ----------


def encode(link_id):
    """Problem B. Return the code of this id."""
    # TODO: copy it from Problem B
    if link_id == 0:
        return SYMBOLS[0]

    code = ""
    base = len(SYMBOLS)
    while link_id > 0:
        code = SYMBOLS[link_id % base] + code
        link_id = link_id // base
    return code


def decode(code):
    """New. Return the id of this code. Example: decode("cat") = 46777."""
    # TODO: do the opposite of encode
    base = len(SYMBOLS)
    id = 0
    for ch in code:
        id = id * base + SYMBOLS_DICT[ch]
    return id


# ---------- Load balancer (Problem C) ----------


class LoadBalancer:
    def __init__(self, server_count):
        self.working = [True] * server_count  # working[i] = is server i working?
        self.turn = 0  # the server whose turn it is

    def set_working(self, server, is_working):
        self.working[server] = is_working

    def next_server(self):
        """Return the server that gets this request, or NONE if no server is working."""
        # TODO: copy it from Problem C
        n = len(self.working)
        for _ in range(n):
            server = self.turn
            self.turn = (self.turn + 1) % n
            if self.working[server]:
                return server
        return NONE


# ---------- Ids (Problem D) ----------


class IdSet:
    """The ids that one server holds in its memory."""

    def __init__(self):
        self.next_id = 0  # the smallest id that is not used yet
        self.left = 0  # how many ids are left


class IdGenerator:
    def __init__(self, server_count, set_size):
        self.set_size = set_size  # how many ids are in one set
        self.sets_given = 0  # how many sets the database has given out
        self.servers = [
            IdSet() for _ in range(server_count)
        ]  # servers[i] = the ids that server i holds

    def new_id(self, server):
        """Return the id of the new link that this server makes."""
        # TODO: copy it from Problem D
        s = self.servers[server]
        if s.left == 0:
            s.next_id = (self.set_size * self.sets_given) + 1
            s.left = self.set_size
            self.sets_given += 1

        id = s.next_id
        s.left -= 1
        s.next_id += 1
        return id

    def forget_ids(self, server):
        """The server goes down and forgets the ids it had left."""
        self.servers[server].left = 0


# ---------- Shared cache (Problem E) ----------


class Cache:
    def __init__(self, capacity):
        self.capacity = capacity  # how many links fit in the cache
        self.links = {}  # each one is (code, url). links[0] = opened most recently

    def get(self, code):
        """Return the long link and move it to the front, or return None for a miss."""
        # TODO: this is the "hit" part of Problem E
        url = None
        if code in self.links:
            url = self.links.pop(code)
            self.links[code] = url

        return url

    def put(self, code, url):
        """Put a new link at the front. The link is not in the cache yet."""
        # TODO: this is the "miss" part of Problem E. Is the cache full?
        self.links[code] = url
        if len(self.links) > self.capacity:
            self.links.pop(next(iter(self.links)))


# ---------- Databases on a circle (Problem F) ----------


class Database:
    def __init__(self, place):
        self.place = place  # its place on the circle
        self.working = True
        self.links = {}  # code -> long link


class DatabaseCircle:
    def __init__(self, places):
        self.databases = [Database(place) for place in sorted(places)]

    def pick_database(self, link_id):
        """Return the first database at the place of this link or after it."""
        # TODO: copy it from Problem F

        place = link_id % CIRCLE_SIZE
        lo = 0
        hi = len(self.databases) - 1
        db_idx = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if self.databases[mid].place >= place:
                db_idx = mid
                hi = mid - 1
            else:
                lo = mid + 1

        return db_idx

    def save(self, link_id, code, url):
        """Save the link on its database and on the next one."""
        # TODO: copy it from Problem F, but now save the long link under its code
        db_idx = self.pick_database(link_id)
        n = len(self.databases)
        for idx in range(db_idx, db_idx + 2):
            db = self.databases[idx % n]
            if db.working:
                db.links[code] = url

    def find(self, link_id, code):
        """Return the database that gives this link, or NONE if nobody has it."""
        # TODO: copy it from Problem F, but now look for the code
        db_idx = self.pick_database(link_id)
        n = len(self.databases)
        for idx in range(db_idx, db_idx + 2):
            db = self.databases[idx % n]
            if db.working and db.links.get(code, None):
                return idx % n
        return NONE

    def kill(self, place):
        """The database at this place stops working and loses all its links."""
        database = self.databases[self.index_of(place)]
        database.working = False
        database.links.clear()

    def revive(self, place):
        """The database at this place works again. It is empty."""
        self.databases[self.index_of(place)].working = True

    def place_of(self, index):
        return self.databases[index].place

    def link_on(self, index, code):
        return self.databases[index].links[code]

    def index_of(self, place):
        return next(
            i for i, database in enumerate(self.databases) if database.place == place
        )


# ---------- The whole system ----------
# This part is ready. Read it to see how your parts work together.


def server_name(server):
    """Inside the program the servers are 0 .. n-1, but we print 1 .. n."""
    return f"S{server + 1}"


class UrlShortener:
    def __init__(self, server_count, set_size, cache_capacity, places):
        self.balancer = LoadBalancer(server_count)
        self.generator = IdGenerator(server_count, set_size)
        self.cache = Cache(cache_capacity)
        self.circle = DatabaseCircle(places)

    def shorten(self, url):
        server = self.balancer.next_server()
        if server == NONE:
            return "DOWN"

        link_id = self.generator.new_id(server)
        code = encode(link_id)
        self.circle.save(link_id, code, url)
        return f"{server_name(server)} {code}"

    def open(self, code):
        server = self.balancer.next_server()
        if server == NONE:
            return "DOWN"

        url = self.cache.get(code)
        if url is not None:
            return f"{server_name(server)} CACHE {url}"

        database = self.circle.find(decode(code), code)
        if database == NONE:
            return f"{server_name(server)} 404"

        url = self.circle.link_on(database, code)
        self.cache.put(code, url)
        return f"{server_name(server)} DB{self.circle.place_of(database)} {url}"

    def server_down(self, server):
        self.balancer.set_working(server, False)
        self.generator.forget_ids(server)

    def server_up(self, server):
        self.balancer.set_working(server, True)

    def kill_database(self, place):
        self.circle.kill(place)

    def revive_database(self, place):
        self.circle.revive(place)


def main():
    first_line, places_line, *lines = sys.stdin.read().splitlines()
    server_count, set_size, cache_capacity, _, events = map(int, first_line.split())
    places = map(int, places_line.split())
    shortener = UrlShortener(server_count, set_size, cache_capacity, places)
    output = []

    for line in lines[:events]:
        event, value = line.split()
        if event == "shorten":
            output.append(shortener.shorten(value))
        elif event == "open":
            output.append(shortener.open(value))
        elif event == "down":
            shortener.server_down(int(value) - 1)
        elif event == "up":
            shortener.server_up(int(value) - 1)
        elif event == "kill":
            shortener.kill_database(int(value))
        else:
            shortener.revive_database(int(value))
    print("\n".join(output))


if __name__ == "__main__":
    main()
