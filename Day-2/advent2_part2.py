
from pathlib import Path
from collections import Counter
input_file = Path(__file__).with_name("inputadvent2.txt")
program = "".join(input_file.read_text().split())
if not program:
    raise ValueError("Puzzle input is empty!")
colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
if any(color not in colors for color in program):
    raise ValueError("Invalid character in puzzle input!")
remaining = Counter(program)
current = 0
total_distance = 0
rearranged = []
for _ in range(len(program)):
    for step in range(6):
        target = (current - step) % 6
        color = next(
            (c for c, position in colors.items()
             if position == target and remaining[c] > 0),
            None
        )
        if color is not None:
            distance = 6 - step
            total_distance += distance
            current = target
            remaining[color] -= 1
            rearranged.append(color)
            break
print("Original input length:", len(program))
print("Rearranged program:", "".join(rearranged))
print("Part 2 total distance:", total_distance)