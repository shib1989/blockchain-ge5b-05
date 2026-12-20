# Riya's toy crypto sum under India's VDA rules (teaching example, not tax advice)
bought, sold = 50000, 60000      # rupees
other_coin_loss = 2000           # a loss on another coin

gain = sold - bought             # only the buying cost may be subtracted
tax = 0.30 * gain                # flat 30% (plus cess, not shown)
tds = 0.01 * sold                # 1% cut at the time of sale
print("Gain:", gain)
print("Tax at 30%:", round(tax))
print("TDS already cut:", round(tds))
print("Still to pay:", round(tax - tds))
print("Loss on other coin set off?", "No - not allowed")
