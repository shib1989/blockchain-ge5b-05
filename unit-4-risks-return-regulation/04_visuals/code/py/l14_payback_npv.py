# Payback and NPV for the example co-op (all amounts in rupees)
setup, running = 600000, 150000           # one-time cost, cost every year
benefit = 240000 + 60000 + 100000         # premium + paperwork + disputes
net = benefit - running                   # money saved each year
print("Net saving per year (lakh):", net / 100000)
print("Payback (years):", setup / net)

rate, npv = 0.10, -setup                  # 10% a year, a stated rate
for year in range(1, 6):                  # five years
    npv += net / (1 + rate) ** year       # later money is worth less today
print("NPV at 10% over 5 years (lakh):", round(npv / 100000, 2))
