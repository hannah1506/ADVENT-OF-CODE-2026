
from collections import deque
graph = {}
with open("inputadvent6.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        light, connections = line.split("-")
        light = int(light)
        graph.setdefault(light, set())
        for item in connections.split(","):
            neighbour = int(item)
            graph.setdefault(neighbour, set())
            graph[light].add(neighbour)
            graph[neighbour].add(light)
def bfs(start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbour in graph[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)
    return distances
best_id = None
best_distance = float("inf")
for light in graph:
    distances = bfs(light)
    eccentricity = max(distances.values())
    if eccentricity < best_distance:
        best_distance = eccentricity
        best_id = light
print("Middle light ID:", best_id)
print("Maximum distance from middle:", best_distance)