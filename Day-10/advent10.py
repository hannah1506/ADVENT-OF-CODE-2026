
from collections import deque
from pathlib import Path
def solve(region):
    grid = [list(line) for line in region]
    rows = len(grid)
    cols = len(grid[0])
    robots = []
    shelters = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.append((r, c))
    if len(robots) != len(shelters):
        raise ValueError("Robot and shelter counts do not match")
    distances = []
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for start in robots:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] in ".@S" and (nr, nc) not in dist:
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        queue.append((nr, nc))
        distances.append([dist.get(s, float("inf")) for s in shelters])
    dp = {0: 0}
    for i in range(len(robots)):
        new_dp = {}
        for mask, cost in dp.items():
            for j in range(len(shelters)):
                if not mask & (1 << j):
                    new_mask = mask | (1 << j)
                    new_cost = cost + distances[i][j]
                    new_dp[new_mask] = min(new_dp.get(new_mask, float("inf")), new_cost)
        dp = new_dp
    answer = dp.get((1 << len(robots)) - 1, float("inf"))
    if answer == float("inf"):
        raise ValueError("No valid robot-to-shelter assignment")
    return answer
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
print("Part 1:", product)