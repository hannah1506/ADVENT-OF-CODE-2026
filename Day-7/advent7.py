
import re
import sys
from pathlib import Path
from fractions import Fraction

def solve(filename):
    coordinates = {}
    rules = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            match = re.fullmatch(
                r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)", line
            )
            if match:
                name, x, y = match.groups()
                rules.append(("at", name, int(x), int(y)))
                continue
            match = re.fullmatch(
                r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)",
                line
            )
            if match:
                name, dx, dy, reference = match.groups()
                rules.append(("offset", name, int(dx), int(dy), reference))
                continue
            match = re.fullmatch(
                r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
            )
            if match:
                name, a, b = match.groups()
                rules.append(("between", name, a, b))
                continue
            raise ValueError(f"Invalid instruction: {line}")
    def assign(name, point):
        point = tuple(Fraction(v) for v in point)
        if name in coordinates:
            if coordinates[name] != point:
                raise ValueError(
                    f"Conflicting coordinates for {name}: "
                    f"{coordinates[name]} and {point}"
                )
            return False
        coordinates[name] = point
        return True
    for rule in rules:
        if rule[0] == "at":
            _, name, x, y = rule
            assign(name, (x, y))
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule[0] == "offset":
                _, name, dx, dy, reference = rule
                if reference in coordinates:
                    x, y = coordinates[reference]
                    changed |= assign(name, (x + dx, y + dy))
                if name in coordinates:
                    x, y = coordinates[name]
                    changed |= assign(reference, (x - dx, y - dy))
            elif rule[0] == "between":
                _, name, a, b = rule
                if a in coordinates and b in coordinates:
                    ax, ay = coordinates[a]
                    bx, by = coordinates[b]
                    changed |= assign(
                        name,
                        ((ax + bx) / 2, (ay + by) / 2)
                    )
                if name in coordinates and a in coordinates:
                    nx, ny = coordinates[name]
                    ax, ay = coordinates[a]
                    changed |= assign(
                        b,
                        (2 * nx - ax, 2 * ny - ay)
                    )
                if name in coordinates and b in coordinates:
                    nx, ny = coordinates[name]
                    bx, by = coordinates[b]
                    changed |= assign(
                        a,
                        (2 * nx - bx, 2 * ny - by)
                    )
    unknown = set()
    for rule in rules:
        if rule[0] == "offset":
            unknown.update((rule[1], rule[4]))
        elif rule[0] == "between":
            unknown.update((rule[1], rule[2], rule[3]))
        else:
            unknown.add(rule[1])
    print("Total instructions:", len(rules))
    print("Known locations:", len(coordinates))
    print("Unknown locations:", len(unknown - coordinates.keys()))
    if "SHOVEL" not in coordinates:
        print("SHOVEL coordinates could not be determined.")
        return
    x, y = coordinates["SHOVEL"]
    def display(value):
        return str(value.numerator) if value.denominator == 1 else str(value)
    print("\nSHOVEL coordinates:", f"{display(x)},{display(y)}")
if __name__ == "__main__":
    filename = Path(__file__).with_name("inputadvent7.txt")
    solve(filename)