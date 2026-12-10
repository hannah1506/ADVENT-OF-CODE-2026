
from collections import deque
from functools import lru_cache
from heapq import heappush, heappop
from itertools import count
from pathlib import Path
def solve(region):
    grid = [list(line) for line in region]
    rows, cols = len(grid), len(grid[0])
    robots = tuple(sorted((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "@"))
    shelters = tuple((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "S")
    if len(robots) != len(shelters):
        raise ValueError("Robot and shelter counts do not match")
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    distance_maps = []
    for shelter in shelters:
        dist = {shelter: 0}
        queue = deque([shelter])
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
        distance_maps.append(dist)
    @lru_cache(maxsize=None)
    def heuristic(state):
        matrix = [[distance_maps[j].get(pos, float("inf")) for j in range(len(shelters))] for pos in state]
        if any(all(d == float("inf") for d in row) for row in matrix):
            return float("inf")
        values = sorted({d for row in matrix for d in row if d != float("inf")})
        def can_match(limit):
            order = sorted(range(len(state)), key=lambda i: sum(d <= limit for d in matrix[i]))
            matched = [-1] * len(shelters)
            def augment(i, seen):
                for j in range(len(shelters)):
                    if matrix[i][j] <= limit and j not in seen:
                        seen.add(j)
                        if matched[j] == -1 or augment(matched[j], seen):
                            matched[j] = i
                            return True
                return False
            return all(augment(i, set()) for i in order)
        low, high = 0, len(values) - 1
        answer = float("inf")
        while low <= high:
            mid = (low + high) // 2
            if can_match(values[mid]):
                answer = values[mid]
                high = mid - 1
            else:
                low = mid + 1
        return answer
    def move(state, dr, dc):
        occupied = set(state)
        order = sorted(state, key=lambda p: p[0] * dr + p[1] * dc, reverse=True)
        for r, c in order:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in occupied:
                occupied.remove((r, c))
                occupied.add((nr, nc))
        return tuple(sorted(occupied))
    if all(pos in shelters for pos in robots):
        return 0
    serial = count()
    heap = [(heuristic(robots), 0, next(serial), robots)]
    best = {robots: 0}
    while heap:
        _, steps, _, state = heappop(heap)
        if steps != best.get(state):
            continue
        if all(pos in shelters for pos in state):
            return steps
        for dr, dc in directions:
            nxt = move(state, dr, dc)
            new_steps = steps + 1
            if new_steps < best.get(nxt, float("inf")):
                h = heuristic(nxt)
                if h != float("inf"):
                    best[nxt] = new_steps
                    heappush(heap, (new_steps + h, new_steps, next(serial), nxt))
    raise ValueError("No solution found")
text = Path("inputadvent10.txt").read_text()
regions = []
current = []
for line in text.splitlines():
    line = line.replace("\\", "").strip()
    if line:
        current.append(line)
    elif current:
        regions.append(current)
        current = []
if current:
    regions.append(current)
answers = []
for i, region in enumerate(regions, 1):
    result = solve(region)
    answers.append(result)
    print(f"Region {i}: {result}")
product = 1
for answer in answers:
    product *= answer
print("Part 2:", product)