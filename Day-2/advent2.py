
from pathlib import Path
colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
input_file = Path(__file__).with_name("inputadvent2.txt")
program = "".join(input_file.read_text().split())
if not program:
    raise ValueError("Puzzle input is empty!")
if any(color not in colors for color in program):
    raise ValueError("Invalid character in puzzle input!")
current = 0
total_distance = 0
for color in program:
    next_position = colors[color]
    distance = (next_position - current) % 6
    if distance == 0:
        distance = 6
    total_distance += distance
    current = next_position
print("Input length:", len(program))
print("Total distance travelled:", total_distance)