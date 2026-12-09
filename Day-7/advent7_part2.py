
import re
from pathlib import Path
from fractions import Fraction

def solve(filename):
    rules = []
    names = set()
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
                names.add(name)
                continue
            match = re.fullmatch(
                r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)",
                line
            )
            if match:
                name, dx, dy, ref = match.groups()
                rules.append(("offset", name, int(dx), int(dy), ref))
                names.update((name, ref))
                continue
            match = re.fullmatch(
                r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
            )
            if match:
                name, a, b = match.groups()
                rules.append(("between", name, a, b))
                names.update((name, a, b))
                continue
            raise ValueError(f"Invalid instruction: {line}")
    def add_equation(equations, coefficients, value):
        coefficients = {
            name: Fraction(coef)
            for name, coef in coefficients.items()
            if coef != 0
        }
        equations.append((coefficients, Fraction(value)))
    def reduce_system(equations):
        basis = {}
        for coefficients, value in equations:
            row = coefficients.copy()
            rhs = value
            for pivot in sorted(basis):
                factor = row.get(pivot, Fraction(0))
                if factor:
                    pivot_row, pivot_rhs = basis[pivot]
                    for name, coef in pivot_row.items():
                        row[name] = row.get(name, Fraction(0)) - factor * coef
                        if row[name] == 0:
                            del row[name]
                    rhs -= factor * pivot_rhs
            if not row:
                if rhs != 0:
                    raise ValueError("The input contains conflicting equations.")
                continue
            pivot = min(row)
            factor = row[pivot]
            row = {
                name: coef / factor
                for name, coef in row.items()
            }
            rhs /= factor
            for old_pivot in list(basis):
                old_row, old_rhs = basis[old_pivot]
                factor = old_row.get(pivot, Fraction(0))
                if factor:
                    updated = old_row.copy()
                    for name, coef in row.items():
                        updated[name] = (
                            updated.get(name, Fraction(0)) - factor * coef
                        )
                        if updated[name] == 0:
                            del updated[name]
                    basis[old_pivot] = (
                        updated,
                        old_rhs - factor * rhs
                    )
            basis[pivot] = (row, rhs)
        return basis
    def get_value(basis, name):
        if name not in basis:
            return None
        row, rhs = basis[name]
        if any(variable != name for variable in row):
            return None
        return rhs
    equations_x = []
    equations_y = []
    for rule in rules:
        if rule[0] == "at":
            _, name, x, y = rule
            add_equation(equations_x, {name: 1}, x)
            add_equation(equations_y, {name: 1}, y)
        elif rule[0] == "offset":
            _, name, dx, dy, ref = rule
            add_equation(equations_x, {name: 1, ref: -1}, dx)
            add_equation(equations_y, {name: 1, ref: -1}, dy)
        elif rule[0] == "between":
            _, name, a, b = rule
            add_equation(equations_x, {name: 2, a: -1, b: -1}, 0)
            add_equation(equations_y, {name: 2, a: -1, b: -1}, 0)
    basis_x = reduce_system(equations_x)
    basis_y = reduce_system(equations_y)
    x = get_value(basis_x, "X")
    y = get_value(basis_y, "X")
    print("Total instructions:", len(rules))
    print("Total locations:", len(names))
    if x is None or y is None:
        print("X coordinates are not uniquely determined.")
        print("X coordinate:", x)
        print("Y coordinate:", y)
        return
    print("\nX coordinates:", f"{x},{y}")
if __name__ == "__main__":
    filename = Path(__file__).with_name("inputadvent7.txt")
    solve(filename)