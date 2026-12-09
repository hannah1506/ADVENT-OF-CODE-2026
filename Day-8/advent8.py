
from pathlib import Path
import re
def solve(filename):
    with open(filename, "r") as file:
        data = file.read()
    seed = re.search(r"Seed:\s*(\w+)", data).group(1)
    start = int(re.search(r"Password start:\s*(\d+)", data).group(1))
    length = int(re.search(r"Password length:\s*(\d+)", data).group(1))
    result = seed
    step = 1
    required_length = start - 1 + length
    while len(result) < required_length:
        letters = result[step - 1:step - 1 + step]
        result += letters[::-1]
        step += 1
    password = result[start - 1:start - 1 + length]
    print("Seed:", seed)
    print("Generated string length:", len(result))
    print("Password:", password)
if __name__ == "__main__":
    filename = Path(__file__).with_name("inputadvent8.txt")
    solve(filename)