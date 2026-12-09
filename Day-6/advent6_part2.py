
from collections import defaultdict, deque
graph = defaultdict(set)
with open("inputadvent6.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        light, connections = line.split("-")
        light = int(light)
        graph[light]
        for connected in connections.split(","):
            connected = int(connected)
            graph[light].add(connected)
            graph[connected].add(light)
def bfs(start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    return distances
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}
all_distances = {
    light: bfs(light)
    for light in graph
}
if (
    all_distances[1][2] != 47
    or all_distances[1][3] != 14
    or all_distances[2][3] != 51
):
    raise ValueError("Anchor distances do not match the given coordinates.")
domains = {}
for light in graph:
    d1 = all_distances[1][light]
    d2 = all_distances[2][light]
    d3 = all_distances[3][light]
    candidates = set()
    x1, y1 = anchors[1]
    for dx in range(-d1, d1 + 1):
        remaining = d1 - abs(dx)
        for dy in set((remaining, -remaining)):
            point = (x1 + dx, y1 + dy)
            if manhattan(point, anchors[2]) != d2:
                continue
            if manhattan(point, anchors[3]) != d3:
                continue
            candidates.add(point)
    domains[light] = candidates
assigned = dict(anchors)
for light, point in assigned.items():
    domains[light] = {point}
while True:
    changed = False
    used = set(assigned.values())
    for light in graph:
        if light in assigned:
            continue
        valid = {
            point
            for point in domains[light]
            if point not in used
            and all(
                manhattan(point, assigned[anchor])
                == all_distances[light][anchor]
                for anchor in assigned
            )
        }
        if not valid:
            raise ValueError(
                f"No possible coordinate for light {light}"
            )
        if valid != domains[light]:
            domains[light] = valid
            changed = True
    new_assignments = {}
    for light in graph:
        if light not in assigned and len(domains[light]) == 1:
            point = next(iter(domains[light]))
            if point in new_assignments.values():
                raise ValueError("Coordinate collision detected.")
            new_assignments[light] = point
    if new_assignments:
        assigned.update(new_assignments)
        changed = True
    if not changed:
        break
target = 2026
print("Total lights:", len(graph))
print("Uniquely positioned lights:", len(assigned))
if target in assigned:
    print("Light ID:", target)
    print("Coordinates:", assigned[target])
else:
    print("Target still has multiple possible coordinates:")
    print(sorted(domains[target]))