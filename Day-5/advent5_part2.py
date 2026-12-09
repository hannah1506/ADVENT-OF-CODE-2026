
buttons = [
    "bksp", "9", "oct", "*6", "8",
    "/2", "*7", "1->9", "0->5"
]
def press(value, button):
    if button == "bksp":
        result = value // 10
    elif button == "oct":
        result = int(oct(value)[2:]) if value else 0
    elif button.startswith("*"):
        result = value * int(button[1:])
    elif button.startswith("/"):
        result = value // int(button[1:])
    elif "->" in button:
        old, new = button.split("->")
        result = int(str(value).replace(old, new))
    else:
        digit = int(button)
        result = value * 10 + digit if value else digit
    if result > 9999:
        return value
    return result
reachable = {0}
stack = [0]
while stack:
    value = stack.pop()
    for button in buttons:
        new_value = press(value, button)
        if new_value not in reachable:
            reachable.add(new_value)
            stack.append(new_value)
print("Distinct reachable numbers:", len(reachable))
print("Sum of reachable numbers:", sum(reachable))