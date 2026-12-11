
import re
from pathlib import Path
acc = 2026
for line in Path("inputadvent11.txt").read_text().splitlines():
    line = line.strip()
    if not line:
        continue
    match = re.fullmatch(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?", line)
    if not match:
        raise ValueError(f"Invalid instruction: {line}")
    add, base, operator, limit = match.groups()
    if operator:
        limit = int(limit)
        if operator == "<" and not acc < limit:
            continue
        if operator == ">" and not acc > limit:
            continue
    if add is not None:
        acc += int(add)
    else:
        acc = int(base) - acc
print("Location ID:", acc)