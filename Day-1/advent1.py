from collections import Counter
from math import prod
with open("Day-1/inputadvent1.txt", "r") as file:
    ids = [int(line.strip()) for line in file if line.strip()]
frequency = Counter(ids)
top_three = frequency.most_common(3)
print("Three most common IDs:")
for id, count in top_three:
    print(f"ID: {id}, Frequency: {count}")
answer = prod(id for id, count in top_three)
print("Final Answer:", answer)