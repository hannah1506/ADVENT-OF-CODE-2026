
def min_instructions(barcode):
    n = len(barcode)
    for length in range(1, n + 1):
        pattern = [None] * length
        valid = True
        for i, color in enumerate(barcode):
            if color == "?":
                continue
            position = i % length
            if pattern[position] is None:
                pattern[position] = color
            elif pattern[position] != color:
                valid = False
                break
        if valid:
            return length
with open("inputadvent4.txt", "r") as file:
    barcode = "".join(
        line.strip()
        for line in file
        if line.strip() and line.strip() != "```"
    )
print("Barcode length:", len(barcode))
print("Minimum instructions required:", min_instructions(barcode))