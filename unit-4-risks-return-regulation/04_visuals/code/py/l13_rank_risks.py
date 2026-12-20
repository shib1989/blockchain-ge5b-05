# Risk register for the example co-op: score = likelihood x impact (1 to 5 each)
risks = {"Wrong data typed in": (4, 4), "Exporter will not join": (3, 5),
         "Payment-rule bug": (2, 5), "Weaver loses phone key": (4, 2),
         "Token rules change": (2, 3), "51% attack on chain": (1, 4)}

def band(score):                      # the colour on the risk matrix
    return "High" if score >= 15 else "Medium" if score >= 5 else "Low"

ranked = sorted(risks.items(), key=lambda kv: -kv[1][0] * kv[1][1])
for name, (lik, imp) in ranked:
    s = lik * imp
    print(f"{name:24s} {lik} x {imp} = {s:2d}  {band(s)}")
