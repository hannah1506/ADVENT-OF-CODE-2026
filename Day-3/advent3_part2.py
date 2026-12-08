
from pathlib import Path
input_file = Path(__file__).with_name("inputadvent3.txt")
grid = input_file.read_text().splitlines()
if not grid:
    raise ValueError("Puzzle input is empty!")
if any(len(row) != len(grid[0]) for row in grid):
    raise ValueError("Grid rows have different lengths!")
trees = {
    (i, j)
    for i, row in enumerate(grid)
    for j, char in enumerate(row)
    if char == '#'
}
count = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        dr = r2 - r1
        dc = c2 - c1
        if dr == 0 and dc == 0:
            continue
        rr = -dc
        cc = dr
        corner3 = (r2 + rr, c2 + cc)
        corner4 = (r1 + rr, c1 + cc)
        if corner3 in trees and corner4 in trees:
            count += 1
total_squares = count // 4
print("Grid size:", len(grid), "x", len(grid[0]))
print("Total squares:", total_squares)