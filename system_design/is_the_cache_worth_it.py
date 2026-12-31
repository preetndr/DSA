_DUMMY_URL = None


class Cache:
    def __init__(self, capacity):
        self.capacity = capacity  # how many links fit in the cache
        self.codes = {}  # codes[0] = opened most recently, codes[-1] = least recently

    def open(self, code):
        """Open a code. Return True for a hit and False for a miss.

        After this call, the code is at the front of the cache.
        """
        if code in self.codes:
            val = self.codes.pop(code)
            self.codes[code] = val
            return True

        self.codes.setdefault(code, _DUMMY_URL)
        if len(self.codes) > self.capacity:
            rm_code = next(iter(self.codes))
            self.codes.pop(rm_code)

        # TODO: is the code in the cache? If not, is the cache full?
        #       The cache is small, so searching it is fast enough
        return False


def time_with_cache(hits, misses, cache_time, database_time):
    """Return the total time with the cache, in milliseconds."""
    # TODO: a hit checks only the cache. A miss checks the cache AND reads the database
    return misses * database_time + (hits + misses) * cache_time


def time_without_cache(opens, database_time):
    """Return the total time without the cache, in milliseconds."""
    # TODO: every open reads the database
    return opens * database_time


def main():
    capacity, opens, cache_time, database_time = map(int, input().split())
    codes = input().split()
    cache = Cache(capacity)

    history = [
        "H" if cache.open(code) else "M" for code in codes
    ]  # one letter for each open
    hits = history.count("H")
    misses = opens - hits
    with_cache = time_with_cache(hits, misses, cache_time, database_time)
    without_cache = time_without_cache(opens, database_time)

    print("".join(history))
    print(hits, misses)
    print(with_cache)
    print("YES" if with_cache < without_cache else "NO")


if __name__ == "__main__":
    main()
