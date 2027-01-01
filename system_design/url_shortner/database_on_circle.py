import sys

CIRCLE_SIZE = 100
NONE = -1


class Database:
    def __init__(self, place):
        self.place = place  # its place on the circle
        self.working = True
        self.links = set()  # the ids of the links saved here


class DatabaseCircle:
    """All the databases on the circle, sorted by place.

    Inside this class, the databases have the numbers 0 .. n-1 in this order.
    """

    def __init__(self, places):
        self.databases = [Database(place) for place in sorted(places)]

    def pick_database(self, link_id):
        """Return the first database at the place of this link or after it."""
        # TODO: the place of the link is link_id % CIRCLE_SIZE.
        place = link_id % CIRCLE_SIZE
        left = 0
        right = len(self.databases) - 1
        db_idx = 0

        while left <= right:
            mid = (left + right) // 2

            if self.databases[mid].place >= place:
                db_idx = mid
                right = mid - 1
            else:
                left = mid + 1
        #       If there is no database after it, go around to the first one
        return db_idx

    def save(self, link_id):
        """Save the link on its database and on the next one."""
        # TODO: a database that is not working saves nothing
        chosen_db_idx = self.pick_database(link_id)
        n = len(self.databases)
        for idx in range(chosen_db_idx, chosen_db_idx + 2):
            if self.databases[idx % n].working:
                self.databases[idx % n].links.add(link_id)

    def find(self, link_id):
        """Return the database that gives this link, or NONE if the link is lost."""
        # TODO: ask the database of the link first, then the next one
        db_idx = self.pick_database(link_id)
        n = len(self.databases)
        for idx in range(db_idx, db_idx + 2):
            if link_id in self.databases[idx % n].links:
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

    def index_of(self, place):
        return next(
            i for i, database in enumerate(self.databases) if database.place == place
        )


def main():
    first_line, places_line, *lines = sys.stdin.read().splitlines()
    _, events = map(int, first_line.split())
    circle = DatabaseCircle(map(int, places_line.split()))
    output = []

    for line in lines[:events]:
        event, text = line.split()
        value = int(text)  # a link id for save and open, a place for kill and revive
        if event == "save":
            circle.save(value)
        elif event == "open":
            index = circle.find(value)
            output.append("LOST" if index == NONE else str(circle.place_of(index)))
        elif event == "kill":
            circle.kill(value)
        else:
            circle.revive(value)
    print("\n".join(output))


if __name__ == "__main__":
    main()
