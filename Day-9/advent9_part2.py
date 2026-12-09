
from pathlib import Path
from collections import deque
grid = [
    list(line.strip().replace("\\#", "#").rstrip("\\"))
    for line in Path(__file__).with_name("inputadvent9.txt").read_text().splitlines()
    if line.strip()
]
rows = len(grid)
cols = len(grid[0])
if any(len(row) != cols for row in grid):
    raise ValueError("Grid rows have different lengths")
shapes = {
    "|": frozenset("UD"),
    "-": frozenset("LR"),
    "F": frozenset("DR"),
    "7": frozenset("DL"),
    "L": frozenset("UR"),
    "J": frozenset("UL")
}
shape_to_tile = {v: k for k, v in shapes.items()}
directions = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1)
}
opposite = {"U": "D", "D": "U", "L": "R", "R": "L"}
costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
domains = []
for r in range(rows):
    row_domains = []
    for c in range(cols):
        tile = grid[r][c]
        if tile == "#":
            possible = {frozenset()}
        elif tile == ".":
            possible = set(shapes.values())
        elif tile in shapes:
            possible = {shapes[tile]}
        else:
            raise ValueError(f"Invalid tile {tile} at {r},{c}")
        possible = {
            shape for shape in possible
            if all(
                0 <= r + directions[d][0] < rows
                and 0 <= c + directions[d][1] < cols
                for d in shape
            )
        }
        if not possible:
            raise ValueError(f"No valid shape at {r},{c}")
        row_domains.append(possible)
    domains.append(row_domains)
def propagate(domains):
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            for direction, (dr, dc) in directions.items():
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    queue.append((r, c, nr, nc, direction))
    while queue:
        r, c, nr, nc, direction = queue.popleft()
        current = domains[r][c]
        neighbor = domains[nr][nc]
        updated = {
            shape for shape in current
            if any(
                (direction in shape) == (opposite[direction] in other)
                for other in neighbor
            )
        }
        if updated != current:
            if not updated:
                return False
            domains[r][c] = updated
            for next_direction, (dr, dc) in directions.items():
                ar, ac = r + dr, c + dc
                if 0 <= ar < rows and 0 <= ac < cols:
                    if (ar, ac) != (nr, nc):
                        queue.append(
                            (ar, ac, r, c, opposite[next_direction])
                        )
    return True
def check_connectivity(domains):
    nodes = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] != "#"
    }
    if not nodes:
        return False
    possible_graph = {node: set() for node in nodes}
    forced_graph = {node: set() for node in nodes}
    for r, c in nodes:
        for direction in ("R", "D"):
            dr, dc = directions[direction]
            nr, nc = r + dr, c + dc
            if (nr, nc) not in nodes:
                continue
            a = domains[r][c]
            b = domains[nr][nc]
            if any(direction in s for s in a) and any(opposite[direction] in s for s in b):
                possible_graph[(r, c)].add((nr, nc))
                possible_graph[(nr, nc)].add((r, c))
            if all(direction in s for s in a) and all(opposite[direction] in s for s in b):
                forced_graph[(r, c)].add((nr, nc))
                forced_graph[(nr, nc)].add((r, c))
    visited = set()
    stack = [next(iter(nodes))]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        stack.extend(possible_graph[node] - visited)
    if visited != nodes:
        return False
    if any(len(forced_graph[node]) > 2 for node in nodes):
        return False
    visited = set()
    for start in nodes:
        if start in visited:
            continue
        component = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node in component:
                continue
            component.add(node)
            stack.extend(forced_graph[node] - component)
        visited.update(component)
        if len(component) < len(nodes) and all(len(forced_graph[node]) == 2 for node in component):
            return False
    return True
def solve(domains):
    if not propagate(domains):
        return None
    if not check_connectivity(domains):
        return None
    choice = None
    best = 7
    best_degree = -1
    for r in range(rows):
        for c in range(cols):
            size = len(domains[r][c])
            if 1 < size < best:
                degree = sum(
                    1
                    for dr, dc in directions.values()
                    if 0 <= r + dr < rows
                    and 0 <= c + dc < cols
                    and len(domains[r + dr][c + dc]) > 1
                )
                if size < best or degree > best_degree:
                    best = size
                    best_degree = degree
                    choice = (r, c)
    if choice is None:
        return domains
    r, c = choice
    for shape in sorted(domains[r][c], key=lambda s: sorted(s)):
        new_domains = [row[:] for row in domains]
        new_domains[r][c] = {shape}
        result = solve(new_domains)
        if result is not None:
            return result
    return None
solution = solve(domains)
if solution is None:
    raise ValueError("No single connected circuit could be found")
total_time = 0
repaired = []
for r in range(rows):
    repaired_row = []
    for c in range(cols):
        shape = next(iter(solution[r][c]))
        if not shape:
            repaired_row.append("#")
        else:
            tile = shape_to_tile[shape]
            repaired_row.append(tile)
            position_factor = 1 + r + 1000 * c
            total_time += costs[tile] * position_factor
    repaired.append("".join(repaired_row))
print("Fully Repaired Mainboard:")
for row in repaired:
    print(row)
print("\nPart Two Answer:", total_time)