
from pathlib import Path
input_file = Path(__file__).with_name("inputadvent3.txt")
grid = input_file.read_text().splitlines()
if not grid:
    raise ValueError("Puzzle input is empty!")
if any(len(row) != len(grid[0]) for row in grid):
    raise ValueError("Grid rows have different lengths!")
if any(char not in ".#" for row in grid for char in row):
    raise ValueError("Invalid character in grid!")
rows = len(grid)
cols = len(grid[0])
trees = [
    {j for j, char in enumerate(row) if char == '#'}
    for row in grid
]
total_squares = 0
for i in range(rows):
    for j in trees[i]:
        max_size = min(rows - 1 - i, cols - 1 - j)
        for size in range(1, max_size + 1):
            if (
                j + size in trees[i]
                and j in trees[i + size]
                and j + size in trees[i + size]
            ):
                total_squares += 1
print("Grid size:", rows, "x", cols)
print("Total squares:", total_squares)