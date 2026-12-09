
buttons = [
    "bksp", "9", "oct", "*6", "8",
    "/2", "*7", "1->9", "0->5"
]
def press(value, button):
    if button == "bksp":
        return value // 10
    if button == "oct":
        return int(oct(value)[2:]) if value else 0
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    digit = int(button)
    return value * 10 + digit if value else digit
reachable = {0}
current = {0}
for _ in range(3):
    next_values = set()
    for value in current:
        for button in buttons:
            next_values.add(press(value, button))
    current = next_values - reachable
    reachable.update(current)
print("Distinct reachable numbers:", len(reachable))
print("Sum of reachable numbers:", sum(reachable))