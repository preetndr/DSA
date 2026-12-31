import sys

SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
NOT_FOUND = "404"


def encode(link_id):
    """Return the id written in base 62. Example: encode(46777) = "cat"."""
    # TODO: take the digits of the id in base 62. The last digit is link_id % 62
    code = ""
    while link_id > 0:
        code = SYMBOLS[link_id % 62] + code
        link_id = link_id // 62
    return code


class UrlShortener:
    def __init__(self, last_id):
        self.last_id = last_id  # the last id that was used
        self.database = {}  # code -> long link

    def shorten(self, url):
        """Save the long link under a new code and return the code."""
        # TODO: take the next id, turn it into a code, save the link
        code = encode(self.last_id + 1)
        self.database[code] = url
        self.last_id += 1
        return code

    def open(self, code):
        """Return the long link saved under this code, or NOT_FOUND."""
        # TODO: look for the code in the database
        return self.database.get(code, NOT_FOUND)


def main():
    first_line, *lines = sys.stdin.read().splitlines()
    commands, last_id = map(int, first_line.split())
    shortener = UrlShortener(last_id)
    output = []

    for line in lines[:commands]:
        command, value = line.split()
        if command == "shorten":
            output.append(shortener.shorten(value))
        else:
            output.append(shortener.open(value))
    print("\n".join(output))


if __name__ == "__main__":
    main()
