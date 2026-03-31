import json
import random

parking = {
    "B1": [random.choice([0, 1]) for _ in range(99)],
    "B2": [random.choice([0, 1]) for _ in range(99)],
    "B3": [random.choice([0, 1]) for _ in range(99)]
}

def get_nearest():
    for b, slots in parking.items():
        for i, s in enumerate(slots):
            if s == 0:
                return f"{b} - Slot {i+1}"
    return "No Slot Available"

occupied = []
for b, slots in parking.items():
    for i, s in enumerate(slots):
        if s == 1:
            occupied.append(f"{b}-{i+1}")

data = {
    "parking": parking,
    "occupied": occupied,
    "nearest": get_nearest()
}

with open("data.json", "w") as f:
    json.dump(data, f)

print("✅ Data generated! Open index.html")