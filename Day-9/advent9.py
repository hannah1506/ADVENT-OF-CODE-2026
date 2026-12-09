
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
    "|": frozenset({"U", "D"}),
    "-": frozenset({"L", "R"}),
    "F": frozenset({"D", "R"}),
    "7": frozenset({"D", "L"}),
    "L": frozenset({"U", "R"}),
    "J": frozenset({"U", "L"})
}
directions = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1)
}
opposite = {
    "U": "D",
    "D": "U",
    "L": "R",
    "R": "L"
}
costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}
shape_to_tile = {v: k for k, v in shapes.items()}
domains = []
for r in range(rows):
    row_domains = []
    for c in range(cols):
        tile = grid[r][c]
        if tile == ".":
            possible = set(shapes.values())
        elif tile == "#":
            possible = {frozenset()}
        elif tile in shapes:
            possible = {shapes[tile]}
        else:
            raise ValueError(f"Invalid tile {tile} at row {r}, column {c}")
        possible = {
            shape for shape in possible
            if all(
                0 <= r + directions[d][0] < rows
                and 0 <= c + directions[d][1] < cols
                for d in shape
            )
        }
        if not possible:
            raise ValueError(f"No possible shape at row {r}, column {c}")
        row_domains.append(possible)
    domains.append(row_domains)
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
    new_current = {
        shape for shape in current
        if any(
            (direction in shape) == (opposite[direction] in other)
            for other in neighbor
        )
    }
    if new_current != current:
        if not new_current:
            raise ValueError(f"Contradiction at row {r}, column {c}")
        domains[r][c] = new_current
        for next_direction, (dr, dc) in directions.items():
            ar, ac = r + dr, c + dc
            if 0 <= ar < rows and 0 <= ac < cols:
                queue.append(
                    (ar, ac, r, c, opposite[next_direction])
                )
total_time = 0
repaired = []
for r in range(rows):
    repaired_row = []
    for c in range(cols):
        possible = domains[r][c]
        if len(possible) == 1:
            shape = next(iter(possible))
            if shape:
                tile = shape_to_tile[shape]
                position_factor = 1 + r + 1000 * c
                total_time += costs[tile] * position_factor
                repaired_row.append(tile)
            else:
                repaired_row.append("#")
        else:
            repaired_row.append(".")
    repaired.append("".join(repaired_row))
print("Repaired Mainboard:")
for row in repaired:
    print(row)
print("\nPart One Answer:", total_time)