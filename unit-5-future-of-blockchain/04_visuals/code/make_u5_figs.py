"""make_u5_figs.py — pictures for Blockchain (GE 5B-05) Unit V (Lectures 17-19), 1920x1080, SKF style.

Each picture: a hook line on top (plain words, big), formal terms small underneath. Every number comes from
u5_numbers.json (made by u5_numbers.py). Ganga Jute Co-op pictures are labelled "example numbers".
Run: python3 u5_numbers.py && python3 make_u5_figs.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "../../../shared")))
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle

S.setup()
OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u5_numbers.json")))
AMBER = "#D97706"
BAND_COL = {"High": S.RED, "Medium": AMBER, "Low": S.NAVY}     # Unit IV, Lecture 13 colours


def inr(x, dec=0):
    """Indian digit grouping: 1016.5 -> 1,016.50; 104857 -> 1,04,857."""
    neg = x < 0; x = abs(x)
    whole = int(round(x, dec)) if dec == 0 else int(x)
    frac = f"{x:.{dec}f}".split(".")[1] if dec else ""
    s = str(whole)
    if len(s) > 3:
        head, tail, parts = s[:-3], s[-3:], []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if neg else "") + s + ("." + frac if dec else "")


assert inr(1048576) == "10,48,576" and inr(1016.5, 2) == "1,016.50" and inr(9537) == "9,537"
STATUS_COL = {"live pilot": S.NAVY, "in use": S.NAVY, "growing": S.NAVY_M, "risky": S.RED,
              "shrank": S.RED, "early idea": S.GREY}


def fig(title, sub, lec):
    f = plt.figure(figsize=S.FIGSIZE)
    S.title(f, title, sub)
    S.footer(f, f"Blockchain (GE 5B-05) · Unit V · Lecture {lec} · SKF")
    return f


def save(f, name):
    S.save(f, os.path.join(OUT, name)); print("wrote", name)


def box(f, x, y, w, h, text, fc=S.NAVY, tc="white", fs=20, bold=True, ec="none", ls="-", lw=1.5, ha="center"):
    f.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015", transform=f.transFigure,
                                fc=fc, ec=ec, ls=ls, lw=lw))
    tx = x + w / 2 if ha == "center" else x + 0.012
    f.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal",
           linespacing=1.25)


def arrow(f, x1, y1, x2, y2, col=S.RED, lw=4):
    f.add_artist(FancyArrowPatch((x1, y1), (x2, y2), transform=f.transFigure, arrowstyle="-|>", mutation_scale=30,
                                 lw=lw, color=col))


def example_tag(f, text="example numbers", x=0.97, y=0.89):
    f.text(x, y, text, ha="right", fontsize=15, color=S.RED, fontweight="bold",
           bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=S.RED))


def legend_nr(f, y=0.085, x=0.04, ok="navy: kept / correct", bad="red: risk / rejected"):
    f.text(x, y, "■", color=S.NAVY, fontsize=20, va="center"); f.text(x + 0.022, y, ok, fontsize=16, color=S.NAVY, va="center")
    f.text(x + 0.27, y, "■", color=S.RED, fontsize=20, va="center"); f.text(x + 0.292, y, bad, fontsize=16, color=S.RED, va="center")


# ================================ L17 ================================
# eight emerging areas, two rows of four tiles
f = fig("Eight places blockchain is heading: some grow, some shrank",
        "emerging core uses, each with its status and the earlier unit it builds on (as read Dec 2026)", 17)
for i, a in enumerate(N["areas"]):
    r, c = divmod(i, 4)
    x, y, w, h = 0.035 + c * 0.24, 0.47 - r * 0.36, 0.22, 0.32
    col = STATUS_COL[a["status"]]
    f.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015", transform=f.transFigure,
                                fc="#F3F4F6", ec=col, lw=3))
    f.text(x + 0.012, y + h - 0.05, a["name"], fontsize=18, fontweight="bold", color=S.NAVY, va="center")
    box(f, x + 0.012, y + h - 0.14, 0.11, 0.06, a["status"], fc=col, fs=16)
    f.text(x + 0.012, y + 0.115, a["note"], fontsize=16, color="#111827", va="center", linespacing=1.2)
    f.text(x + 0.012, y + 0.045, "builds on " + a["unit"], fontsize=15, color=S.GREY, va="center", style="italic")
save(f, "5-17-emerging-map.png")

# the digital rupee: up 4.3x, then down 24%
E = N["erupee"]
f = fig(f"Where this is used today: RBI's retail e₹ grew {E['growth_x']}× in a year, then fell {E['fall_pct']}%",
        "retail e₹ (e₹-R, central bank digital currency for people) in circulation, ₹ crore, end of March; "
        "RBI Handbook of Statistics, Table 152", 17)
ax = f.add_axes([0.08, 0.15, 0.55, 0.62])
cols = [S.NAVY_M, S.NAVY, S.RED]
bars = ax.bar(E["years"], E["crore"], color=cols, width=0.6)
for b, v in zip(bars, E["crore"]):
    ax.text(b.get_x() + b.get_width() / 2, v + 25, f"₹{inr(v, 2)} cr", ha="center", fontsize=20, fontweight="bold", color=S.NAVY)
ax.set_ylabel("retail e₹ in circulation (₹ crore)")
ax.set_ylim(0, 1200); ax.tick_params(labelsize=17)
f.text(0.68, 0.70, "Pilot dates", fontsize=21, fontweight="bold", color=S.NAVY)
f.text(0.68, 0.62, "1 Nov 2022: wholesale (banks)", fontsize=18, color="#111827")
f.text(0.68, 0.56, "1 Dec 2022: retail (people)", fontsize=18, color="#111827")
f.text(0.68, 0.46, "Mar 2025: 17 banks,", fontsize=18, color="#111827")
f.text(0.68, 0.41, "60 lakh users", fontsize=18, color="#111827")
f.text(0.68, 0.30, "New money rails need", fontsize=19, color=S.RED, fontweight="bold")
f.text(0.68, 0.25, "everyday reasons to use them.", fontsize=19, color=S.RED, fontweight="bold")
save(f, "5-17-erupee.png")

# tokenising one stock of bags (example numbers)
T = N["tok"]
f = fig("One big asset becomes many small tokens anyone can hold",
        "tokenisation of a real-world asset (RWA): a digital share recorded on a blockchain", 17)
example_tag(f)
box(f, 0.04, 0.42, 0.25, 0.22, "Warehouse stock\nof jute bags\n₹10 lakh", fc=S.NAVY, fs=22)
arrow(f, 0.30, 0.53, 0.38, 0.53)
f.text(0.34, 0.60, "split", ha="center", fontsize=17, color=S.RED, fontweight="bold")
for k in range(40):
    r, c = divmod(k, 10)
    on = k < 2
    f.add_artist(Rectangle((0.40 + c * 0.032, 0.66 - r * 0.07), 0.026, 0.055, transform=f.transFigure,
                           fc=S.RED if on else S.NAVY_T, ec="none"))
f.text(0.40, 0.31, f"{inr(T['tokens'])} tokens × ₹{inr(T['per'])} each (40 shown)", fontsize=18, color=S.NAVY)
f.text(0.40, 0.25, f"A buyer takes {T['buy']} tokens = ₹{inr(T['buy_value'])}", fontsize=18, color=S.RED, fontweight="bold")
box(f, 0.79, 0.42, 0.18, 0.22, "Real example\nBlackRock\nBUIDL fund\n20 Mar 2024", fc=S.LIGHT, tc=S.NAVY, fs=19)
f.text(0.79, 0.39, "cash and US Treasury\nbills, on Ethereum", fontsize=15, color=S.GREY, va="top")
f.text(0.04, 0.14, "The token is only a record. The warehouse, the law and the custodian still decide what it is worth.",
       fontsize=17, color=S.NAVY)
save(f, "5-17-tokenise.png")

# checking a certificate by its fingerprint
f = fig("An employer checks a mark sheet in seconds, without calling the college",
        "verifiable credential: issuer signs, holder keeps it, verifier checks the fingerprint (hash) on a ledger", 17)
example_tag(f, "example record")
box(f, 0.04, 0.50, 0.24, 0.20, "College exam office\n(issuer)", fc=S.NAVY, fs=21)
box(f, 0.38, 0.50, 0.24, 0.20, "Student's phone\n(holder)", fc=S.NAVY_M, fs=21)
box(f, 0.72, 0.50, 0.24, 0.20, "Employer\n(verifier)", fc=S.NAVY, fs=21)
arrow(f, 0.29, 0.60, 0.37, 0.60); arrow(f, 0.63, 0.60, 0.71, 0.60)
f.text(0.33, 0.64, "certificate", ha="center", fontsize=15, color=S.RED)
f.text(0.67, 0.64, "shows it", ha="center", fontsize=15, color=S.RED)
box(f, 0.20, 0.20, 0.60, 0.13, "Shared ledger keeps only the fingerprint: 984fdf6a…  (no name, no marks)",
    fc=S.LIGHT, tc=S.NAVY, fs=19)
arrow(f, 0.16, 0.49, 0.30, 0.34, col=S.NAVY, lw=3); arrow(f, 0.84, 0.49, 0.70, 0.34, col=S.NAVY, lw=3)
f.text(0.04, 0.40, "stores fingerprint", fontsize=15, color=S.NAVY)
f.text(0.80, 0.40, "compares", fontsize=15, color=S.NAVY)
f.text(0.04, 0.115, "Standard: W3C Verifiable Credentials 2.0 (15 May 2025).", fontsize=16, color=S.GREY)
f.text(0.04, 0.07, "India: over 34 crore documents verified on MeitY's National Blockchain Framework (Oct 2025).", fontsize=16, color=S.GREY)
save(f, "5-17-credential-check.png")

# layer-2 batching
L2 = N["l2"]
f = fig(f"Bundle {inr(L2['payments'])} payments, write one line on the main chain",
        "layer-2 scaling (a rollup): many payments off the main chain, one summary on it", 17)
example_tag(f)
for k in range(30):
    r, c = divmod(k, 6)
    box(f, 0.04 + c * 0.06, 0.66 - r * 0.09, 0.05, 0.07, "₹", fc=S.NAVY_T, tc=S.NAVY, fs=15)
f.text(0.04, 0.17, f"{inr(L2['payments'])} small payments (30 shown)", fontsize=18, color=S.NAVY)
arrow(f, 0.42, 0.50, 0.55, 0.50)
f.text(0.485, 0.56, "bundle", ha="center", fontsize=17, color=S.RED, fontweight="bold")
box(f, 0.57, 0.42, 0.18, 0.16, "1 summary\nline", fc=S.RED, fs=22)
arrow(f, 0.76, 0.50, 0.82, 0.50)
box(f, 0.83, 0.38, 0.14, 0.24, "Main\nchain", fc=S.NAVY, fs=22)
f.text(0.57, 0.30, f"Fee ₹{L2['fee_main']} for the line ÷ {inr(L2['payments'])} = ₹{L2['fee_each']:.2f} each",
       fontsize=19, color=S.NAVY, fontweight="bold")
f.text(0.57, 0.22, "Real: Ethereum's Dencun upgrade (13 Mar 2024)\nmade this summary data cheaper.", fontsize=16,
       color=S.GREY, va="top")
save(f, "5-17-layer2.png")

# Ganga fit scores
F = N["fit"]
f = fig("For the jute co-op, supply chain fits best; NFTs fit least",
        "each future area scored 1-5 on three questions; total out of 15", 17)
example_tag(f, "example business, example numbers")
ax = f.add_axes([0.24, 0.17, 0.68, 0.62])
rows = F["rows"][::-1]
left = [0] * len(rows)
shades = [S.NAVY, S.NAVY_M, S.NAVY_T]
for j, crit in enumerate(F["criteria"]):
    vals = [r["s"][j] for r in rows]
    ax.barh([r["name"] for r in rows], vals, left=left, color=shades[j], label=crit, height=0.6)
    left = [a + b for a, b in zip(left, vals)]
for i, r in enumerate(rows):
    ax.text(r["total"] + 0.2, i, f"{r['total']}", va="center", fontsize=20, fontweight="bold",
            color=S.RED if r["total"] <= 5 else S.NAVY)
ax.set_xlim(0, 16); ax.set_xlabel("score (out of 15)"); ax.tick_params(labelsize=18)
ax.legend(loc="lower right", fontsize=15, frameon=False)
save(f, "5-17-ganga-fit.png")

# ================================ L18 ================================
R = N["risks"]
f = fig("Six risks on one map: only scams reach High; rule changes come next",
        "risk matrix (Unit IV, Lecture 13): score = likelihood × impact, before any fix", 18)
example_tag(f, "example business, example numbers")
ax = f.add_axes([0.06, 0.17, 0.40, 0.64])
for l in range(1, 6):                       # same grid as Unit IV, Lecture 13: impact across, likelihood up
    for i in range(1, 6):
        sc = l * i
        c = S.RED_T if sc >= 15 else ("#FCE7C8" if sc >= 5 else S.NAVY_T)
        ax.add_patch(Rectangle((i - 0.5, l - 0.5), 1, 1, fc=c, ec="white", lw=3))
        ax.text(i + 0.36, l - 0.36, str(sc), fontsize=13, color=S.GREY, ha="right", va="bottom")
for k, r in enumerate(R):
    L, I = r["before"]
    ax.scatter(I, L, s=900, color=BAND_COL[r["band"]], zorder=3, edgecolor="white", lw=2)
    ax.text(I, L, str(k + 1), ha="center", va="center", color="white", fontsize=17, fontweight="bold", zorder=4)
ax.set_xlim(0.5, 5.5); ax.set_ylim(0.5, 5.5); ax.set_aspect("equal")
ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6))
ax.set_xlabel("impact: how bad if it happens (1 to 5)", fontsize=16)
ax.set_ylabel("likelihood: how likely (1 to 5)", fontsize=16)
ax.tick_params(labelsize=15)
f.text(0.52, 0.80, "risk", fontsize=15, color=S.GREY)
f.text(0.95, 0.80, "L × I = score", fontsize=15, color=S.GREY, ha="right")
for k, r in enumerate(R):
    y = 0.73 - k * 0.075
    col = BAND_COL[r["band"]]
    f.text(0.52, y, f"{k + 1}  {r['name']}", fontsize=19, fontweight="bold", color=col, va="center")
    f.text(0.95, y, f"{r['before'][0]} × {r['before'][1]} = {r['sb']}", fontsize=19, ha="right", color=col, va="center")
f.text(0.52, 0.22, "■ High: 15 or more, act now", fontsize=17, color=S.RED, fontweight="bold")
f.text(0.52, 0.17, "■ Medium: 5 to 14, plan a fix", fontsize=17, color=AMBER, fontweight="bold")
f.text(0.52, 0.12, "■ Low: below 5, watch", fontsize=17, color=S.NAVY, fontweight="bold")
save(f, "5-18-risk-map.png")

# energy: Ethereum before/after; Bitcoin today
EN = N["energy"]
f = fig("Switching to proof of stake cut Ethereum's energy by 99.95%",
        "PoW (proof of work: mining race) vs PoS (proof of stake: chosen by deposit); The Merge, 15 Sep 2022", 18)
ax = f.add_axes([0.10, 0.19, 0.34, 0.58])
ax.bar(["before\n(PoW)", "after\n(PoS)"], [EN["eth_before"], EN["eth_after"]], color=[S.RED, S.NAVY], width=0.55)
ax.text(0, EN["eth_before"] + 2, "100", ha="center", fontsize=22, fontweight="bold", color=S.RED)
ax.text(1, 4, f"{EN['eth_after']}", ha="center", fontsize=22, fontweight="bold", color=S.NAVY)
ax.set_ylim(0, 115); ax.set_ylabel("Ethereum energy use (before = 100)"); ax.tick_params(labelsize=17)
ax.set_title("Ethereum", fontsize=21)
ax2 = f.add_axes([0.55, 0.18, 0.28, 0.5])
ax2.pie([EN["btc_green"], 100 - EN["btc_green"]], colors=[S.NAVY, S.RED_T], startangle=90,
        wedgeprops=dict(width=0.38))
ax2.text(0, 0, f"{EN['btc_twh']}\nTWh/yr", ha="center", va="center", fontsize=22, fontweight="bold", color=S.RED)
ax2.set_title("Bitcoin still mines (PoW)", fontsize=21, color=S.NAVY, fontweight="bold")
f.text(0.53, 0.14, f"about {EN['btc_share']}% of world electricity;", fontsize=17, color=S.NAVY)
f.text(0.53, 0.10, f"{EN['btc_green']}% sustainable sources (Cambridge, Apr 2025)", fontsize=15, color=S.GREY)
f.text(0.86, 0.55, "■ sustainable", fontsize=16, color=S.NAVY)
f.text(0.86, 0.50, "■ other", fontsize=16, color=S.RED_M)
save(f, "5-18-energy.png")

# scaling: UPI vs Bitcoin per second (log scale)
SC = N["scale"]
f = fig(f"UPI averages about {inr(SC['upi_per_sec'])} payments a second; Bitcoin about {SC['btc_per_sec']}",
        "throughput (payments per second); the gap is the scaling problem", 18)
ax = f.add_axes([0.22, 0.24, 0.70, 0.52])
ax.barh(["Bitcoin\n(main chain)", "UPI\n(Nov 2026 average)"], [SC["btc_per_sec"], SC["upi_per_sec"]],
        color=[S.RED, S.NAVY], height=0.55)
ax.set_xscale("log"); ax.set_xlim(1, 100000)
ax.set_xlabel("payments per second (log scale: each step is ×10)")
ax.text(SC["btc_per_sec"] * 1.3, 0, f"about {SC['btc_per_sec']}", va="center", fontsize=22, fontweight="bold", color=S.RED)
ax.text(SC["upi_per_sec"] * 1.3, 1, f"{inr(SC['upi_per_sec'])}", va="center", fontsize=22, fontweight="bold", color=S.NAVY)
ax.tick_params(labelsize=17)
f.text(0.22, 0.075, f"UPI: {SC['upi_month_bn']} billion payments in Nov 2026 ÷ 30 days ÷ 86,400 s.  Gap: about {inr(SC['ratio'])}×.",
       fontsize=16, color=S.GREY)
save(f, "5-18-scaling.png")

# the Ronin bridge: 5 of 9 keys
f = fig("Steal 5 of 9 keys and the bridge pays out: about $625 million gone",
        "interoperability failure: Ronin bridge hack, 23 Mar 2022 (found 29 Mar); multi-signature threshold 5 of 9", 18)
box(f, 0.04, 0.42, 0.20, 0.22, "Ethereum\nchain", fc=S.NAVY, fs=24)
box(f, 0.76, 0.42, 0.20, 0.22, "Ronin\ngame chain", fc=S.NAVY, fs=24)
f.add_artist(Rectangle((0.25, 0.505), 0.50, 0.05, transform=f.transFigure, fc=S.NAVY_T, ec="none"))
f.text(0.50, 0.60, "bridge: needs 5 of 9 key signatures to release funds", ha="center", fontsize=18, color=S.NAVY,
       fontweight="bold")
for k in range(9):
    stolen = k < 5
    f.add_artist(Circle((0.29 + k * 0.053, 0.40), 0.022, transform=f.transFigure, fc=S.RED if stolen else S.NAVY, ec="none"))
    f.text(0.29 + k * 0.053, 0.40, str(k + 1), ha="center", va="center", color="white", fontsize=15, fontweight="bold",
           transform=f.transFigure)
f.text(0.29, 0.31, "5 keys stolen: 4 held by one company, plus 1 more", fontsize=17, color=S.RED)
f.text(0.04, 0.17, "Fix: more keys, held by truly separate groups; alerts on big withdrawals; fewer bridges.",
       fontsize=19, color=S.NAVY, fontweight="bold")
legend_nr(f, y=0.08, ok="navy: key safe", bad="red: key stolen")
save(f, "5-18-bridge-hack.png")

# before / after mitigation scores
f = fig(f"The fixes cut the co-op's total risk score from {N['risk_total']['before']} to {N['risk_total']['after']}",
        "risk score = likelihood × impact, before and after each mitigation (Unit IV method)", 18)
example_tag(f, "example business, example numbers")
ax = f.add_axes([0.25, 0.17, 0.68, 0.62])
names = [r["name"] for r in R][::-1]
yb = range(len(names))
ax.barh([y + 0.2 for y in yb], [r["sb"] for r in R][::-1], height=0.38, color=S.RED, label="before")
ax.barh([y - 0.2 for y in yb], [r["sa"] for r in R][::-1], height=0.38, color=S.NAVY, label="after the fix")
ax.set_yticks(list(yb)); ax.set_yticklabels(names); ax.tick_params(labelsize=18)
for y, r in zip(yb, R[::-1]):
    ax.text(r["sb"] + 0.2, y + 0.2, str(r["sb"]), va="center", fontsize=16, color=S.RED)
    ax.text(r["sa"] + 0.2, y - 0.2, str(r["sa"]), va="center", fontsize=16, color=S.NAVY)
ax.set_xlim(0, 18); ax.set_xlabel("risk score (max 25)")
ax.legend(loc="lower right", fontsize=16, frameon=False)
save(f, "5-18-ganga-before-after.png")

# ================================ L19 ================================
f = fig("Five units, one design: everything you learned lands on one page",
        "course wrap-up: each unit gives one part of your paper prototype", 19)
U = [("Unit I", "Technology", "blocks, hashes,\npublic / private,\nprivacy"),
     ("Unit II", "When to use it", "6 criteria,\nvalue, action\nprinciples"),
     ("Unit III", "New models", "tokens, smart\ncontracts,\nplatforms"),
     ("Unit IV", "Risk & rules", "risk score,\nvalue, buy-in,\nlaw, governance"),
     ("Unit V", "Future & plan", "trends, fixes,\nprototype")]
for i, (u, t, b) in enumerate(U):
    x = 0.035 + i * 0.19
    box(f, x, 0.62, 0.17, 0.10, u, fc=S.RED if i == 4 else S.NAVY, fs=22)
    box(f, x, 0.36, 0.17, 0.25, f"{t}\n\n{b}", fc="#F3F4F6", tc=S.NAVY, fs=17)
    arrow(f, x + 0.085, 0.35, 0.50, 0.25, col=S.GREY, lw=2)
box(f, 0.30, 0.10, 0.40, 0.14, "Your one-page prototype", fc=S.RED, fs=26)
save(f, "5-19-course-wrap.png")

f = fig("Eight steps turn an idea into a design others can review",
        "blockchain design canvas: fill each box in order; the unit that taught it is in grey", 19)
STEPS = [("1 Problem", "whose pain?\nhow big?", "Unit II"), ("2 Users", "who writes,\nwho reads", "Unit II"),
         ("3 Need it?", "6 questions test", "Unit II"), ("4 Chain type", "public / private /\nconsortium", "Unit I"),
         ("5 On chain", "fingerprints, not\npersonal data", "Unit I"), ("6 Who checks", "validators,\nn = 3f + 1", "Unit I"),
         ("7 Token?", "only if it adds value;\ntax rules apply", "Unit III, IV"), ("8 Risks", "risk → fix table", "Unit IV, L18")]
for i, (h, b, u) in enumerate(STEPS):
    r, c = divmod(i, 4)
    x, y = 0.035 + c * 0.24, 0.47 - r * 0.33
    f.add_artist(FancyBboxPatch((x, y), 0.22, 0.29, boxstyle="round,pad=0,rounding_size=0.015", transform=f.transFigure,
                                fc="#F3F4F6", ec=S.RED if i == 2 else S.NAVY, lw=3))
    f.text(x + 0.012, y + 0.235, h, fontsize=22, fontweight="bold", color=S.RED if i == 2 else S.NAVY, va="center")
    f.text(x + 0.012, y + 0.13, b, fontsize=18, color="#111827", va="center", linespacing=1.2)
    f.text(x + 0.012, y + 0.035, u, fontsize=15, color=S.GREY, va="center", style="italic")
    if c < 3: arrow(f, x + 0.222, y + 0.145, x + 0.238, y + 0.145, lw=2.5)
save(f, "5-19-design-canvas.png")

B = N["batch"]
f = fig("Three paper screens show the whole idea before any code",
        "paper prototype: hand-drawn screens for each user; dashed boxes = drawn on paper", 19)
example_tag(f, "example business, example numbers")
SCR = [("Weaver's phone", [f"Batch {B['batch']}", f"My bags: {B['bags_each']}", f"Paid: ₹{inr(B['pay_weaver'])}",
                           f"Floor ₹{B['floor']}/bag: ok", "[ Confirm ]"]),
       ("Co-op office", [f"Batch {B['batch']}: {B['bags']} bags", f"{B['weavers']} weavers", f"Total ₹{inr(B['pay_total'])}",
                         "Validators: 4 of 4", "[ Send to exporter ]"]),
       ("Shop abroad (QR)", ["Origin: Hooghly", f"Batch {B['batch']}", "Fair pay: checked", "Record unchanged",
                                  "[ Show buyer ]"])]
for i, (h, lines) in enumerate(SCR):
    x = 0.06 + i * 0.32
    f.add_artist(FancyBboxPatch((x, 0.12), 0.24, 0.68, boxstyle="round,pad=0,rounding_size=0.03", transform=f.transFigure,
                                fc="white", ec=S.NAVY, lw=3, ls="--"))
    f.text(x + 0.12, 0.75, h, ha="center", fontsize=19, fontweight="bold", color=S.RED)
    for k, ln in enumerate(lines):
        f.text(x + 0.12, 0.64 - k * 0.1, ln, ha="center", fontsize=19, color=S.NAVY,
               fontweight="bold" if ln.startswith("[") else "normal")
    if i < 2: arrow(f, x + 0.25, 0.46, x + 0.31, 0.46)
save(f, "5-19-paper-screens.png")
