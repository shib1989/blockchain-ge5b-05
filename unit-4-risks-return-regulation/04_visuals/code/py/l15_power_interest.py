# Power-interest map: where does each example stakeholder sit? (1 to 10)
people = {"Co-op board": (8, 9), "Kolkata exporter": (9, 4),
          "Shops abroad": (8, 3), "40 weavers": (3, 8),
          "Co-op secretary": (4, 7), "Local bank": (3, 3)}

def box(power, interest):
    if power >= 6 and interest >= 6: return "Manage closely"
    if power >= 6: return "Keep satisfied"
    if interest >= 6: return "Keep informed"
    return "Monitor"

for name, (p, i) in people.items():
    print(f"{name:17s} power {p}, interest {i} -> {box(p, i)}")
