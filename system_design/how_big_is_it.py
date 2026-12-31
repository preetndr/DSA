SECONDS_PER_DAY = 86400


def requests_per_second(new_links, opens_per_link):
    """Return how many requests arrive every second, rounded UP.

    Making a link is one request, and so is opening it.
    """
    # TODO: count the requests in one day, then divide by SECONDS_PER_DAY
    return ((new_links * (1 + opens_per_link)) + SECONDS_PER_DAY - 1) // SECONDS_PER_DAY


def servers_to_buy(requests, capacity):
    """Return how many servers to buy, including the one spare server.

    One server can handle "capacity" requests per second.
    """
    # TODO: how many servers are needed? Round UP, then add the spare one
    return (requests + capacity - 1) // capacity + 1


def main():
    tests = int(input())
    for _ in range(tests):
        new_links, opens_per_link, capacity = map(int, input().split())
        requests = requests_per_second(new_links, opens_per_link)
        print(requests, servers_to_buy(requests, capacity))


if __name__ == "__main__":
    main()
