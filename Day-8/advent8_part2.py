
from pathlib import Path
import re
def solve(filename):
    with open(filename, "r") as file:
        data = file.read()
    seed = re.search(r"Seed:\s*(\w+)", data).group(1)
    start = int(re.search(r"Password start:\s*(\d+)", data).group(1))
    length = int(re.search(r"Password length:\s*(\d+)", data).group(1))
    start += 100000000000000
    seed_length = len(seed)
    def get_character(position):
        while position >= seed_length:
            low, high = 1, 1
            while seed_length + high * (high + 1) // 2 <= position:
                high *= 2
            while low < high:
                mid = (low + high) // 2
                if seed_length + mid * (mid + 1) // 2 > position:
                    high = mid
                else:
                    low = mid + 1
            step = low
            previous_length = (
                seed_length + (step - 1) * step // 2
            )
            position = (
                2 * step - 2 - (position - previous_length)
            )
        return seed[position]
    password = "".join(
        get_character(position)
        for position in range(start - 1, start - 1 + length)
    )
    print("Seed:", seed)
    print("New password start:", start)
    print("Password length:", length)
    print("Password:", password)
if __name__ == "__main__":
    filename = Path(__file__).with_name("inputadvent8.txt")
    solve(filename)