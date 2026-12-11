
import re
from pathlib import Path

instructions = []

for line in Path(__file__).with_name("inputadvent11.txt").read_text().splitlines():
    line = line.strip()
    if not line:
        continue

    match = re.fullmatch(
        r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?",
        line
    )

    if not match:
        raise ValueError(f"Invalid instruction: {line}")

    add, base, operator, limit = match.groups()

    if add is not None:
        operation = ("add", int(add))
    else:
        operation = ("sub", int(base))

    condition = (operator, int(limit)) if operator else None
    instructions.append((operation, condition))


def intersect(interval, lower, upper):
    a = max(interval[0], lower)
    b = min(interval[1], upper)
    return (a, b) if a <= b else None


def merge(intervals):
    intervals.sort()
    result = []

    for a, b in intervals:
        if result and a <= result[-1][1] + 1:
            result[-1] = (result[-1][0], max(result[-1][1], b))
        else:
            result.append((a, b))

    return result


limit_value = 10**100
possible = [(2026, 2026)]

for (operation, value), condition in reversed(instructions):
    previous = []

    for a, b in possible:
        if condition is None:
            if operation == "add":
                previous.append((a - value, b - value))
            else:
                previous.append((value - b, value - a))
            continue

        operator, threshold = condition

        if operator == "<":
            active = (-limit_value, threshold - 1)
            inactive = (threshold, limit_value)
        else:
            active = (threshold + 1, limit_value)
            inactive = (-limit_value, threshold)

        unchanged = intersect((a, b), *inactive)
        if unchanged:
            previous.append(unchanged)

        if operation == "add":
            inverse = (a - value, b - value)
        else:
            inverse = (value - b, value - a)

        transformed = intersect(inverse, *active)
        if transformed:
            previous.append(transformed)

    possible = merge(previous)

answer = sum(b - a + 1 for a, b in possible)
print("Number of location IDs:", answer)