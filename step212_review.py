
def busiest(log):
    servers = {}

    for server, errors, hours in log:
        if hours <= 0:
            raise ValueError("Hours must be positive")

        if server not in servers:
            servers[server] = [4, 2]

        alpha, beta = servers[server]

        alpha += errors
        beta += hours

        servers[server] = [alpha, beta]

    if not servers:
        return None

    means = {
        server: alpha / beta
        for server, (alpha, beta) in servers.items()
    }

    winner = max(means, key=means.get)

    return winner, means[winner]


# Tests
print("Empty:", busiest([]))

try:
    print(busiest([("X", 6, 0)]))
except ValueError as error:
    print("Error:", error)

log = [
    ("X", 6, 0.5),
    ("Y", 12, 2),
    ("Z", 3, 2),
    ("Y", 13, 3)
]

print("Main:", busiest(log))
