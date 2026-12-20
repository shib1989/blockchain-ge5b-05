"""make_u4_figs.py — pictures for Blockchain (GE 5B-05) Unit IV "Risks, return and regulation" (Lectures 13-16).

1920x1080 PNGs, SKF style. Each picture: hook line on top (plain words, big), formal term small under it.
Every number comes from u4_numbers.json (made by u4_numbers.py). Real-world facts carry their source on the picture.
The "Ganga Jute Co-op" is an example business: pictures that use it say "example numbers".
Run: python3 u4_numbers.py && python3 make_u4_figs.py [name ...]
"""
import json, os, sys
sys.path.insert(0, "/mnt/project-files/course-materials/blockchain/shared")
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

S.setup()
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u4_numbers.json")))
F = {f["key"]: f for f in N["facts"]}
AMBER = "#D97706"
EX = "example numbers"


def inr(x):
    """Indian digit grouping: 347697 -> 3,47,697."""
    x = int(round(x)); neg = x < 0; s = str(abs(x))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if neg else "") + s


def lakh(x):
    v = x / 100000
    return f"{v:g}" if abs(v - round(v, 2)) < 1e-9 else f"{v:.2f}"


def fig(title, sub, lec):
    f = plt.figure(figsize=S.FIGSIZE)
    S.title(f, title, sub)
    S.footer(f, f"Blockchain (GE 5B-05) · Unit IV · Lecture {lec} · SKF")
    return f


def save(f, name): S.save(f, os.path.join(OUT, name)); print("wrote", name)


def box(f, x, y, w, h, text, fc=S.NAVY, tc="white", fs=20, bold=True, ec="none", lw=0):
    f.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015", transform=f.transFigure,
                                fc=fc, ec=ec, lw=lw))
    f.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
           fontweight="bold" if bold else "normal", linespacing=1.3)


def arrow(f, x1, y1, x2, y2, col=S.RED, lw=4):
    f.add_artist(FancyArrowPatch((x1, y1), (x2, y2), transform=f.transFigure, arrowstyle="-|>", mutation_scale=34,
                                 lw=lw, color=col))


def note(f, text, y=0.075, col=S.GREY, fs=15, x=0.03, ha="left"):
    f.text(x, y, text, fontsize=fs, color=col, ha=ha, va="center")


BAND_COL = {"High": S.RED, "Medium": AMBER, "Low": S.NAVY}
DONE = []


def want(name):
    return len(sys.argv) == 1 or any(a in name for a in sys.argv[1:])


# ============================================ L13 ============================================
def risk_families():
    f = fig("Five kinds of trouble can sink a blockchain project", "risk families: technical, business, legal, people, security", 13)
    fam = [("Technical", "a bug in the\npayment rule\n(smart contract)"),
           ("Business", "partners\nwill not join"),
           ("Legal", "the rules on\ntokens change"),
           ("People", "wrong data\ntyped in"),
           ("Security", "lost keys,\n51% attack")]
    w, g = 0.172, 0.018
    for i, (h, b) in enumerate(fam):
        x = 0.03 + i * (w + g)
        box(f, x, 0.60, w, 0.14, h, fc=S.RED if i == 4 else S.NAVY, fs=24)
        box(f, x, 0.25, w, 0.31, b, fc="#F3F4F6", tc=S.NAVY, fs=19, bold=False)
    note(f, "The chain itself may run perfectly; most trouble comes from people, partners, rules and keys around it.",
         y=0.15, col=S.NAVY, fs=17)
    save(f, "4-13-risk-families.png")


def real_failures():
    f = fig("Real projects lost money in each of these ways", "four public cases, with the official or news source", 13)
    cases = [("Nov 2017", "Parity wallets", "Technical: wallet code bug", "5,13,774 ETH frozen\nin 587 wallets", "Parity postmortem"),
             ("Aug 2020", "Ethereum Classic", "Security: 51% attack", "about USD 5.6 million\ndouble-spent", "theblock.co"),
             ("Oct 2022", "Mango Markets", "Data: price feed pushed up", "over USD 110 million\ntaken", "CFTC, 9 Jan 2023"),
             ("OSC report\n2020", "QuadrigaCX", "People: insider fraud", "at least CAD 169 million\n76,000+ clients", "OSC, Ontario")]
    w, g = 0.22, 0.02
    f.add_artist(plt.Line2D([0.05, 0.95], [0.70, 0.70], color=S.GREY, lw=3, transform=f.transFigure))
    for i, (yr, name, kind, num, src) in enumerate(cases):
        x = 0.04 + i * (w + g)
        f.add_artist(plt.Circle((x + w / 2, 0.70), 0.012, color=S.RED, transform=f.transFigure))
        f.text(x + w / 2, 0.775, yr, ha="center", va="center", fontsize=18, color=S.NAVY, fontweight="bold")
        box(f, x, 0.53, w, 0.12, name, fc=S.NAVY, fs=22)
        f.text(x + w / 2, 0.47, kind, ha="center", va="center", fontsize=16, color=S.RED, fontweight="bold")
        f.text(x + w / 2, 0.36, num, ha="center", va="center", fontsize=19, color=S.NAVY, linespacing=1.3)
        f.text(x + w / 2, 0.25, "source: " + src, ha="center", va="center", fontsize=15, color=S.GREY)
    note(f, f"Amounts as reported by each source (read {N['read_on']} and {N['read_on2']}). Full links in 07_sources.md.", y=0.13)
    save(f, "4-13-real-failures.png")


def garbage_in():
    m = F["mango"]
    f = fig("The chain stores a wrong price as faithfully as a right one", "oracle (outside data feed): garbage in, garbage out", 13)
    box(f, 0.03, 0.42, 0.20, 0.22, "Real market\nprice of a token", fc="#F3F4F6", tc=S.NAVY, fs=20)
    arrow(f, 0.235, 0.53, 0.29, 0.53)
    box(f, 0.30, 0.42, 0.20, 0.22, "Price feed\npushed up\n13-fold in ~30 min", fc=S.RED, fs=19)
    arrow(f, 0.505, 0.53, 0.56, 0.53)
    box(f, 0.57, 0.42, 0.18, 0.22, "Smart contract\nbelieves it", fc=S.NAVY, fs=20)
    arrow(f, 0.755, 0.53, 0.81, 0.53)
    box(f, 0.82, 0.42, 0.15, 0.22, "Loans against\nfake value", fc=S.RED, fs=19)
    f.text(0.5, 0.29, "Mango Markets, October 2022: " + m["number"] + ".", ha="center", fontsize=20, color=S.NAVY,
           fontweight="bold")
    f.text(0.5, 0.21, "Every node agreed. The record was honest. The input was not.", ha="center", fontsize=19, color=S.NAVY)
    note(f, "Source: US CFTC press release 8647-23, 9 Jan 2023 (cftc.gov).", y=0.10)
    save(f, "4-13-garbage-in.png")


def risk_steps():
    f = fig("Four steps turn worry into a plan", "a risk-identification framework: identify, score, own and act, watch", 13)
    steps = [("1  Identify", "list what can go\nwrong, by family"), ("2  Score", "likelihood × impact\n(1 to 5 each)"),
             ("3  Own and act", "one owner, one\naction per risk"), ("4  Watch", "re-score every\nmonth; repeat")]
    w, g = 0.205, 0.04
    for i, (h, b) in enumerate(steps):
        x = 0.04 + i * (w + g)
        box(f, x, 0.56, w, 0.15, h, fc=S.RED if i == 1 else S.NAVY, fs=23)
        box(f, x, 0.30, w, 0.22, b, fc="#F3F4F6", tc=S.NAVY, fs=19, bold=False)
        if i < 3: arrow(f, x + w + 0.004, 0.635, x + w + g - 0.004, 0.635)
    note(f, "The written result is a risk register: one row per risk, with its score, owner and action.", y=0.17,
         col=S.NAVY, fs=18)
    save(f, "4-13-risk-steps.png")


def matrix(ax, risks, key_l="L", key_i="I"):
    for l in range(1, 6):
        for i in range(1, 6):
            s = l * i
            c = S.RED_T if s >= 15 else ("#FCE7C8" if s >= 5 else S.NAVY_T)
            ax.add_patch(Rectangle((i - 0.5, l - 0.5), 1, 1, fc=c, ec="white", lw=3))
            ax.text(i + 0.36, l - 0.36, str(s), fontsize=13, color=S.GREY, ha="right", va="bottom")
    ax.set_xlim(0.5, 5.5); ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6))
    ax.set_xlabel("impact: how bad if it happens (1 to 5)", fontsize=16)
    ax.set_ylabel("likelihood: how likely (1 to 5)", fontsize=16)
    ax.tick_params(labelsize=15)
    ax.set_aspect("equal")


def risk_matrix():
    L = N["L13"]
    f = fig("Two risks sit in the red corner", "risk matrix: score = likelihood × impact; 15+ high, 5-14 medium, below 5 low", 13)
    ax = f.add_axes([0.06, 0.17, 0.40, 0.64])
    matrix(ax, L["risks"])
    off = {"R1": (0, 0), "R2": (0, 0), "R3": (0, 0), "R4": (0, 0), "R5": (0, 0), "R6": (0, 0)}
    for r in L["risks"]:
        ax.scatter(r["I"], r["L"], s=900, color=BAND_COL[r["band"]], zorder=3, edgecolor="white", lw=2)
        ax.text(r["I"], r["L"], r["id"], ha="center", va="center", fontsize=15, color="white", fontweight="bold", zorder=4)
    y = 0.78
    for r in L["risks"]:
        f.text(0.53, y, f"{r['id']}", fontsize=18, color=BAND_COL[r["band"]], fontweight="bold", va="center")
        f.text(0.575, y, f"{r['name']}", fontsize=18, color=S.NAVY, va="center")
        f.text(0.85, y, f"{r['L']} × {r['I']} = {r['score']}", fontsize=18, color=S.NAVY, va="center")
        y -= 0.085
    f.text(0.53, 0.20, "Ganga Jute Co-op: " + EX, fontsize=15, color=S.GREY)
    save(f, "4-13-risk-matrix.png")


def risk_after():
    L = N["L13"]
    f = fig("One action per risk pulls every risk out of the red", "residual risk: the score after the action", 13)
    ax = f.add_axes([0.06, 0.17, 0.40, 0.64])
    matrix(ax, L["risks"])
    for r in L["risks"]:
        if (r["L"], r["I"]) != (r["L2"], r["I2"]):
            ax.annotate("", xy=(r["I2"], r["L2"] + 0.22), xytext=(r["I"], r["L"] - 0.22),
                        arrowprops=dict(arrowstyle="-|>", color=S.NAVY, lw=2.5, mutation_scale=22), zorder=2)
        ax.scatter(r["I2"], r["L2"], s=900, color=BAND_COL[r["band2"]], zorder=3, edgecolor="white", lw=2)
        ax.text(r["I2"], r["L2"], r["id"], ha="center", va="center", fontsize=15, color="white", fontweight="bold", zorder=4)
    f.text(0.53, 0.78, "Highest score", fontsize=18, color=S.NAVY, va="center")
    f.text(0.53, 0.70, f"before {L['max_before']}  →  after {L['max_after']}", fontsize=26, color=S.NAVY,
           fontweight="bold", va="center")
    f.text(0.53, 0.58, "High risks", fontsize=18, color=S.NAVY, va="center")
    f.text(0.53, 0.50, f"before {L['n_high']}  →  after {L['n_high_after']}", fontsize=26, color=S.NAVY,
           fontweight="bold", va="center")
    f.text(0.53, 0.38, "Actions lower the likelihood.\nThe impact of most risks stays the same.", fontsize=18,
           color=S.NAVY, va="center", linespacing=1.4)
    f.text(0.53, 0.20, "Ganga Jute Co-op: " + EX, fontsize=15, color=S.GREY)
    save(f, "4-13-risk-after.png")


# ============================================ L14 ============================================
def cost_benefit():
    L = N["L14"]
    f = fig(f"Each year the co-op gains ₹{lakh(L['benefit'])} lakh and spends ₹{lakh(L['run'])} lakh",
            "yearly benefit vs yearly running cost; net saving = benefit − running cost", 14)
    ax = f.add_axes([0.08, 0.14, 0.44, 0.66])
    bottom = 0; cols = [S.NAVY, S.NAVY_M, "#7C8AA6"]
    for (k, v), c in zip(L["benefits"].items(), cols):
        ax.bar(0, v / 1e5, bottom=bottom, color=c, width=0.55)
        ax.text(0, bottom + v / 2e5, f"₹{lakh(v)} lakh", ha="center", va="center", color="white", fontsize=17, fontweight="bold")
        bottom += v / 1e5
    ax.bar(1, L["run"] / 1e5, color=S.RED, width=0.55)
    ax.text(1, L["run"] / 2e5, f"₹{lakh(L['run'])} lakh", ha="center", va="center", color="white", fontsize=17, fontweight="bold")
    ax.set_xticks([0, 1]); ax.set_xticklabels(["benefit per year", "running cost per year"], fontsize=17)
    ax.set_ylabel("₹ lakh per year"); ax.set_ylim(0, 4.6)
    y = 0.74
    for (k, v), c in zip(L["benefits"].items(), cols):
        f.text(0.62, y, "■", color=c, fontsize=22, va="center")
        f.text(0.65, y, f"{k}: ₹{inr(v)}", fontsize=16, color=S.NAVY, va="center"); y -= 0.07
    f.text(0.62, y - 0.01, f"(premium = {inr(L['bags'])} bags × ₹{L['premium']})", fontsize=15, color=S.GREY, va="center")
    f.text(0.62, 0.41, f"Net saving per year", fontsize=18, color=S.NAVY)
    f.text(0.62, 0.335, f"₹{inr(L['benefit'])} − ₹{inr(L['run'])}", fontsize=20, color=S.NAVY)
    f.text(0.62, 0.265, f"= ₹{inr(L['net'])}", fontsize=24, color=S.NAVY, fontweight="bold")
    f.text(0.62, 0.19, f"One-time set-up cost: ₹{inr(L['setup'])}", fontsize=18, color=S.RED)
    f.text(0.62, 0.11, "Ganga Jute Co-op: " + EX, fontsize=15, color=S.GREY)
    save(f, "4-14-cost-benefit.png")


def payback():
    L = N["L14"]
    f = fig(f"The ₹{lakh(L['setup'])} lakh comes back in {L['payback']:g} years",
            "payback period = one-time cost ÷ net saving per year", 14)
    ax = f.add_axes([0.08, 0.14, 0.60, 0.66])
    yrs = list(range(len(L["cum"]))); cum = [c / 1e5 for c in L["cum"]]
    ax.axhline(0, color=S.GREY, lw=1.5)
    ax.plot(yrs, cum, color=S.NAVY, lw=4, marker="o", ms=10)
    for x, c in zip(yrs, cum):
        ax.text(x - 0.12, c + 0.4, f"{c:+g}", ha="right", fontsize=16, color=S.RED if c < 0 else S.NAVY)
    ax.axvline(L["payback"], color=S.RED, lw=2.5, ls="--")
    ax.text(L["payback"] + 0.08, -5.2, f"payback\n{L['payback']:g} years", color=S.RED, fontsize=17, fontweight="bold")
    ax.set_xlabel("years after start"); ax.set_ylabel("money back so far (₹ lakh)")
    ax.set_ylim(-7, 8); ax.set_xticks(yrs)
    f.text(0.72, 0.70, "Working", fontsize=18, color=S.NAVY, fontweight="bold")
    f.text(0.72, 0.62, f"₹{inr(L['setup'])}", fontsize=20, color=S.NAVY)
    f.text(0.72, 0.555, f"÷ ₹{inr(L['net'])} a year", fontsize=20, color=S.NAVY)
    f.text(0.72, 0.47, f"= {L['payback']:g} years", fontsize=26, color=S.RED, fontweight="bold")
    f.text(0.72, 0.36, "Shorter payback =\nless time at risk.", fontsize=18, color=S.NAVY, linespacing=1.4)
    f.text(0.72, 0.14, EX, fontsize=14, color=S.GREY)
    save(f, "4-14-payback.png")


def npv():
    L = N["L14"]
    f = fig("A rupee next year is worth less than a rupee today",
            f"NPV (net present value): today's value of future savings, at a stated rate of {int(L['rate']*100)}% a year", 14)
    ax = f.add_axes([0.08, 0.14, 0.55, 0.64])
    yrs = list(range(1, L["years"] + 1))
    ax.bar([y - 0.2 for y in yrs], [L["net"] / 1e5] * len(yrs), width=0.38, color=S.NAVY_T, label="saving that year")
    ax.bar([y + 0.2 for y in yrs], [p / 1e5 for p in L["pv"]], width=0.38, color=S.NAVY, label="worth today")
    for y, p, d in zip(yrs, L["pv"], L["df"]):
        ax.text(y + 0.2, p / 1e5 + 0.05, f"{p/1e5:.2f}", ha="center", fontsize=15, color=S.NAVY)
        ax.text(y, -0.35, f"× {d}", ha="center", fontsize=15, color=S.RED)
    ax.set_xticks(yrs); ax.set_xticklabels([f"year {y}" for y in yrs], fontsize=15)
    ax.set_ylabel("₹ lakh"); ax.set_ylim(-0.5, 3.6); ax.axhline(0, color=S.GREY, lw=1)
    ax.legend(fontsize=15, frameon=False, loc="upper center", ncol=2)
    f.text(0.67, 0.72, "Sum of 'worth today'", fontsize=18, color=S.NAVY)
    f.text(0.67, 0.64, f"₹{inr(sum(L['pv']))}", fontsize=22, color=S.NAVY, fontweight="bold")
    f.text(0.67, 0.56, f"minus set-up ₹{inr(L['setup'])}", fontsize=18, color=S.NAVY)
    f.text(0.67, 0.46, f"NPV = ₹{inr(L['npv'])}", fontsize=26, color=S.NAVY, fontweight="bold")
    f.text(0.67, 0.40, "NPV above 0: the project\ngives back more than it costs.", fontsize=17, color=S.NAVY, linespacing=1.4, va="top")
    f.text(0.67, 0.24, "red: discount factor = 1 ÷ 1.1^year", fontsize=15, color=S.RED)
    f.text(0.67, 0.14, EX, fontsize=14, color=S.GREY)
    save(f, "4-14-npv.png")


def scorecard():
    L = N["L14"]
    f = fig(f"Not everything is money: the value score is {L['value_score']:g} of 100",
            "value scorecard: weight × score (1 to 5), total scaled to 100", 14)
    ax = f.add_axes([0.30, 0.20, 0.36, 0.58])
    names = [s[0] for s in L["score"]][::-1]; ws = [s[1] for s in L["score"]][::-1]; sc = [s[2] for s in L["score"]][::-1]
    ax.barh(range(4), [5] * 4, color="#F3F4F6", height=0.6)
    ax.barh(range(4), sc, color=[S.RED if s <= 2 else S.NAVY for s in sc], height=0.6)
    ax.set_yticks(range(4)); ax.set_yticklabels([f"{n} (weight {w})" for n, w in zip(names, ws)], fontsize=17)
    ax.set_xlim(0, 5); ax.set_xticks(range(6)); ax.set_xlabel("score: 1 poor to 5 strong")
    for i, s in enumerate(sc): ax.text(s - 0.12, i, str(s), ha="right", va="center", color="white", fontsize=18, fontweight="bold")
    f.text(0.71, 0.70, "Working", fontsize=18, color=S.NAVY, fontweight="bold")
    terms = " + ".join(f"{w}×{s}" for _, w, s in L["score"])
    tot = sum(w * s for _, w, s in L["score"])
    f.text(0.71, 0.62, terms, fontsize=17, color=S.NAVY)
    f.text(0.71, 0.55, f"= {tot} out of 500", fontsize=19, color=S.NAVY)
    f.text(0.71, 0.47, f"÷ 5 = {L['value_score']:g} of 100", fontsize=24, color=S.NAVY, fontweight="bold")
    f.text(0.71, 0.36, "Weakest: partners ready (2).\nThat is Lecture 15.", fontsize=18, color=S.RED, linespacing=1.4)
    f.text(0.71, 0.14, EX, fontsize=14, color=S.GREY)
    save(f, "4-14-scorecard.png")


def risk_value_grid():
    L, R = N["L14"], N["L13"]
    f = fig("High value with a high risk means: pilot first", "go / no-go grid: value (NPV, payback, score) against the highest risk score", 14)
    ax = f.add_axes([0.06, 0.12, 0.50, 0.70]); ax.axis("off")
    cells = [((0, 1), "PILOT FIRST", S.NAVY_T), ((1, 1), "NO-GO", S.RED_T), ((0, 0), "GO", S.NAVY_T), ((1, 0), "WAIT", "#F3F4F6")]
    # x: 0 = value high (left col), 1 = value low ; y: 1 = risk high (top row)
    for (cx, cy), lab, col in cells:
        ax.add_patch(Rectangle((cx, cy), 0.98, 0.98, fc=col, ec="white"))
        ax.text(cx + 0.49, cy + 0.80, lab, ha="center", fontsize=24, fontweight="bold",
                color=S.RED if lab == "NO-GO" else S.NAVY)
    ax.text(0.49, 2.05, "value high", ha="center", fontsize=18, color=S.NAVY)
    ax.text(1.49, 2.05, "value low", ha="center", fontsize=18, color=S.NAVY)
    ax.text(-0.08, 1.49, "risk high\n(15+)", ha="right", va="center", fontsize=18, color=S.NAVY)
    ax.text(-0.08, 0.49, "risk not\nhigh", ha="right", va="center", fontsize=18, color=S.NAVY)
    ax.scatter([0.22], [1.38], s=600, color=S.RED, zorder=3)
    ax.text(0.34, 1.38, f"co-op before\n(max risk {R['max_before']})", va="center", fontsize=15, color=S.NAVY)
    ax.scatter([0.22], [0.38], s=600, color=S.NAVY, zorder=3)
    ax.text(0.34, 0.38, f"co-op after\n(max risk {R['max_after']})", va="center", fontsize=15, color=S.NAVY)
    ax.annotate("", xy=(0.22, 0.50), xytext=(0.22, 1.26), arrowprops=dict(arrowstyle="-|>", lw=3, color=S.NAVY, mutation_scale=26))
    ax.set_xlim(-0.6, 2.02); ax.set_ylim(-0.05, 2.2)
    f.text(0.60, 0.74, "Value is high when all three hold:", fontsize=18, color=S.NAVY, fontweight="bold")
    f.text(0.60, 0.66, f"NPV above 0  (₹{inr(L['npv'])})", fontsize=18, color=S.NAVY)
    f.text(0.60, 0.59, f"payback within {L['years']} years  ({L['payback']:g})", fontsize=18, color=S.NAVY)
    f.text(0.60, 0.52, f"value score 60 or more  ({L['value_score']:g})", fontsize=18, color=S.NAVY)
    f.text(0.60, 0.40, f"Before actions: {L['dec_before']}", fontsize=21, color=S.RED, fontweight="bold")
    f.text(0.60, 0.32, f"After actions: {L['dec_after']}", fontsize=21, color=S.NAVY, fontweight="bold")
    f.text(0.60, 0.14, "Rule and co-op numbers are examples for teaching.", fontsize=14, color=S.GREY)
    save(f, "4-14-risk-value-grid.png")


def interactive_pic():
    L = N["L14"]; c = L["cases"][0]; r = L["case_results"][0]
    f = fig("Try it: move a slider, watch the decision change", "4-14-risk-value-interactive.html (open in any browser, no internet needed)", 14)
    rows = [("One-time cost (₹)", inr(c["setup"])), ("Running cost per year (₹)", inr(c["run"])),
            ("Benefit per year (₹)", inr(c["benefit"])), ("Rate per year", f"{int(c['rate']*100)}%"), ("Years", str(c["years"]))]
    y = 0.74
    f.text(0.05, 0.80, "Value inputs", fontsize=19, color=S.NAVY, fontweight="bold")
    for k, v in rows:
        f.text(0.05, y, k, fontsize=17, color=S.NAVY, va="center")
        f.add_artist(Rectangle((0.31, y - 0.02), 0.11, 0.04, transform=f.transFigure, fc="#F3F4F6", ec=S.GREY))
        f.text(0.415, y, v, fontsize=17, color=S.NAVY, va="center", ha="right"); y -= 0.065
    f.text(0.05, 0.38, "Risk sliders (likelihood, impact)", fontsize=19, color=S.NAVY, fontweight="bold")
    for j, (lk, im) in enumerate(c["risks"]):
        yy = 0.31 - j * 0.06
        f.text(0.05, yy, f"Risk {j+1}", fontsize=17, color=S.NAVY, va="center")
        for k, val in enumerate((lk, im)):
            x0 = 0.112 + k * 0.183
            f.text(x0, yy, ("likelihood", "impact")[k], fontsize=15, color=S.GREY, va="center")
            x1 = x0 + (0.088 if k == 0 else 0.062)
            f.add_artist(plt.Line2D([x1, x1 + 0.06], [yy, yy], color=S.GREY, lw=3, transform=f.transFigure))
            f.add_artist(plt.Circle((x1 + 0.06 * (val - 1) / 4, yy), 0.009, color=S.RED, transform=f.transFigure))
            f.text(x1 + 0.07, yy, str(val), fontsize=16, color=S.NAVY, va="center")
    box(f, 0.50, 0.18, 0.46, 0.64, "", fc="#F3F4F6")
    out = [("Net saving per year", f"₹{inr(r['net'])}"), ("Payback", f"{r['payback']:g} years"), ("NPV", f"₹{inr(r['npv'])}"),
           ("Value score", f"{r['score']:g} of 100"), ("Highest risk", str(r["max_risk"]))]
    y = 0.75
    for k, v in out:
        f.text(0.53, y, k, fontsize=18, color=S.NAVY, va="center")
        f.text(0.93, y, v, fontsize=20, color=S.NAVY, va="center", ha="right", fontweight="bold"); y -= 0.08
    box(f, 0.58, 0.23, 0.30, 0.10, r["decision"], fc=S.NAVY, fs=30)
    f.text(0.05, 0.08, "Example co-op after actions. The page's maths was checked against Python for 3 cases.", fontsize=14, color=S.GREY)
    save(f, "4-14-interactive.png")


def no_premium():
    L = N["L14"]
    f = fig(f"If buyers pay no premium, payback takes {L['payback0']:g} years", "sensitivity: the method is only as good as its biggest guess", 14)
    ax = f.add_axes([0.08, 0.14, 0.58, 0.66])
    yrs = list(range(L["years"] + 1))
    ax.plot(yrs, [(-L["setup"] + L["net"] * t) / 1e5 for t in yrs], color=S.NAVY, lw=4, marker="o", ms=9, label=f"with ₹{L['premium']} premium a bag")
    ax.plot(yrs, [(-L["setup"] + L["net0"] * t) / 1e5 for t in yrs], color=S.RED, lw=4, marker="o", ms=9, label="no premium")
    ax.axhline(0, color=S.GREY, lw=1.5)
    ax.set_xlabel("years after start"); ax.set_ylabel("money back so far (₹ lakh)"); ax.set_xticks(yrs)
    ax.legend(fontsize=16, frameon=False, loc="upper left"); ax.set_ylim(-7, 8)
    f.text(0.70, 0.72, "No premium", fontsize=19, color=S.RED, fontweight="bold")
    f.text(0.70, 0.64, f"net saving ₹{inr(L['net0'])} a year", fontsize=17, color=S.NAVY)
    f.text(0.70, 0.57, f"payback {L['payback0']:g} years", fontsize=17, color=S.NAVY)
    f.text(0.70, 0.50, f"NPV ₹{inr(L['npv0'])}", fontsize=17, color=S.RED)
    f.text(0.70, 0.38, "Check the biggest guess\nwith real buyers first.", fontsize=18, color=S.NAVY, linespacing=1.4)
    f.text(0.70, 0.14, EX, fontsize=14, color=S.GREY)
    save(f, "4-14-no-premium.png")


# ============================================ L15 ============================================
def gain_lose():
    f = fig("Who gains, who loses? The middleman's price gap becomes visible", "stakeholders (everyone the change touches) gain or lose", 15)
    box(f, 0.04, 0.45, 0.20, 0.18, "40 weavers\n(Hooghly)", fc=S.NAVY, fs=21)
    arrow(f, 0.245, 0.54, 0.395, 0.54)
    box(f, 0.40, 0.45, 0.20, 0.18, "Kolkata\nexporter", fc=S.RED, fs=21)
    arrow(f, 0.605, 0.54, 0.755, 0.54)
    box(f, 0.76, 0.45, 0.20, 0.18, "Shops abroad", fc=S.NAVY, fs=21)
    f.add_artist(plt.Line2D([0.14, 0.86], [0.75, 0.75], color=S.NAVY, lw=3, ls="--", transform=f.transFigure))
    f.text(0.5, 0.78, "shared record: who made the bag, what was paid", ha="center", fontsize=18, color=S.NAVY)
    f.text(0.14, 0.38, "gain: fair pay seen", ha="center", fontsize=18, color=S.NAVY, fontweight="bold")
    f.text(0.50, 0.38, "may lose: hidden margin", ha="center", fontsize=18, color=S.RED, fontweight="bold")
    f.text(0.86, 0.38, "gain: proof of origin", ha="center", fontsize=18, color=S.NAVY, fontweight="bold")
    f.text(0.5, 0.25, "A person who may lose has the power to say no. Plan for them first.", ha="center", fontsize=20, color=S.NAVY)
    f.text(0.5, 0.12, "Ganga Jute Co-op: example business", ha="center", fontsize=15, color=S.GREY)
    save(f, "4-15-gain-lose.png")


def power_interest():
    L = N["L15"]
    f = fig("Spend most time on people with power", "stakeholder map: power × interest (1 to 10)", 15)
    ax = f.add_axes([0.07, 0.17, 0.50, 0.64])
    for (x0, y0, lab, c) in [(0.5, 5.5, "Keep informed", "#F3F4F6"), (5.5, 5.5, "Manage closely", S.RED_T),
                             (0.5, 0.5, "Monitor", "#F9FAFB"), (5.5, 0.5, "Keep satisfied", S.NAVY_T)]:
        ax.add_patch(Rectangle((x0, y0), 5, 5, fc=c, ec="white", lw=3))
        ax.text(x0 + 0.2, y0 + 4.7, lab, fontsize=17, color=S.NAVY, fontweight="bold", va="top")
    left = {"Co-op board", "Kolkata exporter", "Shops abroad"}
    for s in L["stake"]:
        col = S.RED if s["side"] == "loses" else S.NAVY
        ax.scatter(s["power"], s["interest"], s=420, color=col, zorder=3, edgecolor="white", lw=2)
        lf = s["name"] in left
        ax.text(s["power"] + (-0.35 if lf else 0.35), s["interest"], s["name"], ha="right" if lf else "left", va="center",
                fontsize=15, color=S.NAVY, zorder=4)
    ax.set_xlim(0.5, 10.5); ax.set_ylim(0.5, 10.5)
    ax.set_xlabel("power: can stop or start the project"); ax.set_ylabel("interest: how much it touches them")
    ax.set_xticks([1, 5, 10]); ax.set_yticks([1, 5, 10])
    f.text(0.63, 0.76, "●", color=S.NAVY, fontsize=20, va="center"); f.text(0.655, 0.76, "gains from the change", fontsize=17, color=S.NAVY, va="center")
    f.text(0.63, 0.69, "●", color=S.RED, fontsize=20, va="center"); f.text(0.655, 0.69, "may lose from the change", fontsize=17, color=S.RED, va="center")
    f.text(0.63, 0.56, "Danger: the exporter.\nHigh power, may lose.\nMeet early; show what\nthey keep.", fontsize=18, color=S.NAVY, linespacing=1.4, va="top")
    f.text(0.63, 0.14, "Scores are " + EX[:15] + ".", fontsize=14, color=S.GREY)
    save(f, "4-15-power-interest.png")


def pilot():
    P = N["L15"]["pilot"]
    f = fig("A 3-month pilot gives leaders proof, not promises", f"pilot: {P['weavers']} weavers, {P['months']} months, {P['bags']} bags; before vs after", 15)
    for k, (lab, b, a) in enumerate(P["rows"]):
        ax = f.add_axes([0.05 + k * 0.32, 0.20, 0.26, 0.52])
        better = a > b
        ax.bar([0, 1], [b, a], color=[S.RED, S.NAVY], width=0.6)
        for x, v in zip([0, 1], [b, a]):
            ax.text(x, v + max(b, a) * 0.03, f"{v:g}", ha="center", fontsize=20, color=S.NAVY, fontweight="bold")
        ax.set_xticks([0, 1]); ax.set_xticklabels(["before", "pilot"], fontsize=17)
        ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(b, a) * 1.2)
        ax.set_title(lab.replace("'where", "\n'where").replace("about a", "\nabout a").replace(" within", "\nwithin"), fontsize=16, color=S.NAVY, fontweight="normal")
    f.text(0.05, 0.075, EX + "; a real pilot measures its own.", fontsize=14, color=S.GREY)
    save(f, "4-15-pilot.png")


def pitch():
    L14, P = N["L14"], N["L15"]["pilot"]
    f = fig("A one-page pitch: five boxes a busy leader can read in two minutes", "pitch to senior leadership (the people who approve money)", 15)
    rows = [("Problem", "Shops abroad ask for proof of origin;\nanswering takes 3 days of paperwork."),
            ("Idea", "A shared record of each bag,\nseen by co-op, exporter and shops."),
            ("Proof", f"Pilot: {P['weavers']} weavers, {P['months']} months: answer in\n{P['rows'][0][2]:g} hour, not {P['rows'][0][1]} hours."),
            ("Money", f"₹{lakh(L14['setup'])} lakh once; payback {L14['payback']:g} years;\nNPV ₹{inr(L14['npv'])}."),
            ("Ask", "Approve phase 2: 40 weavers.\nDecide by the next board meeting.")]
    for i, (h, b) in enumerate(rows):
        y = 0.70 - i * 0.125
        box(f, 0.10, y, 0.18, 0.105, h, fc=S.RED if h == "Ask" else S.NAVY, fs=22)
        box(f, 0.30, y, 0.60, 0.105, b, fc="#F3F4F6", tc=S.NAVY, fs=18, bold=False)
    f.text(0.10, 0.10, EX, fontsize=14, color=S.GREY)
    save(f, "4-15-pitch.png")


def buyin_steps():
    f = fig("Buy-in is built step by step, not announced", "stakeholder buy-in and senior leadership support", 15)
    steps = [("Map", "who gains,\nwho loses"), ("Listen", "meet the ones\nwho may lose"), ("Pilot", "small, cheap,\nmeasured"),
             ("Pitch", "one page\nwith proof"), ("Sponsor", "one leader\nowns it")]
    w, g = 0.165, 0.03
    for i, (h, b) in enumerate(steps):
        x = 0.04 + i * (w + g); y = 0.24 + i * 0.06
        box(f, x, y + 0.16, w, 0.12, h, fc=S.RED if i == 4 else S.NAVY, fs=23)
        box(f, x, y, w, 0.15, b, fc="#F3F4F6", tc=S.NAVY, fs=18, bold=False)
        if i < 4: arrow(f, x + w + 0.003, y + 0.22, x + w + g - 0.003, y + 0.29)
    note(f, "Senior leadership support = a sponsor who gives money, time and cover when problems come.", y=0.13, col=S.NAVY, fs=18)
    save(f, "4-15-buyin-steps.png")


# ============================================ L16 ============================================
def three_questions():
    f = fig("Shared governance answers three questions before the first block", "governance: the agreed rules for deciding together", 16)
    qs = [("Who decides\nupgrades?", "changing the\nsoftware rules"), ("Who may\njoin?", "new members,\nnew nodes"),
          ("How are disputes\nsettled?", "when two members\ndisagree")]
    for i, (h, b) in enumerate(qs):
        x = 0.05 + i * 0.31
        box(f, x, 0.48, 0.28, 0.22, h, fc=S.NAVY, fs=24)
        box(f, x, 0.24, 0.28, 0.20, b, fc="#F3F4F6", tc=S.NAVY, fs=19, bold=False)
    note(f, "No answer written down = a fight later. Like a Puja committee: who spends, who joins, who settles quarrels.",
         y=0.15, col=S.NAVY, fs=17)
    save(f, "4-16-three-questions.png")


def board_vote():
    L = N["L16"]
    f = fig(f"In the co-op's consortium, an upgrade needs {L['upgrade_need']} of {L['seats']} yes votes",
            "consortium governance: a board of members with written voting rules", 16)
    for i, m in enumerate(L["board"]):
        x = 0.08 + i * 0.12
        yes = i < L["upgrade_need"]
        f.add_artist(plt.Circle((x, 0.62), 0.045, color=S.NAVY if yes else S.RED, transform=f.transFigure))
        f.text(x, 0.62, "yes" if yes else "no", ha="center", va="center", color="white", fontsize=18, fontweight="bold")
        f.text(x, 0.52, m, ha="center", fontsize=17, color=S.NAVY)
    f.text(0.08, 0.40, f"{L['upgrade_need']} yes of {L['seats']}: the upgrade passes.", fontsize=20, color=S.NAVY, fontweight="bold")
    rules = [("Upgrade the software", f"{L['upgrade_need']} of {L['seats']} votes"), ("Let a new member join", f"{L['join_need']} of {L['seats']} votes"),
             ("Settle a dispute", f"board decides within {L['dispute_days']} days")]
    y = 0.74
    f.text(0.66, 0.80, "The written rules", fontsize=20, color=S.NAVY, fontweight="bold")
    for a, b in rules:
        f.text(0.66, y - 0.01, a, fontsize=18, color=S.NAVY, va="center")
        f.text(0.66, y - 0.065, b, fontsize=18, color=S.RED, va="center", fontweight="bold"); y -= 0.15
    f.text(0.08, 0.12, "Board seats and votes are example numbers.", fontsize=14, color=S.GREY)
    save(f, "4-16-board-vote.png")


def bch_fork():
    d = F["bch"]
    f = fig("When a public chain could not agree, it split in two",
            "hard fork (a rule change old nodes reject): the Bitcoin block-size dispute, 2017", 16)
    xs = [0.06, 0.16, 0.26, 0.36]
    for x in xs: box(f, x, 0.50, 0.08, 0.09, "", fc=S.NAVY)
    for x in xs[:-1]: f.add_artist(plt.Line2D([x + 0.08, x + 0.10], [0.545, 0.545], color=S.NAVY, lw=3, transform=f.transFigure))
    f.text(0.25, 0.65, "Years of argument:\nraise the 1 MB block limit?", ha="center", fontsize=18, color=S.RED, fontweight="bold")
    f.text(0.40, 0.485, "1 Aug 2017", ha="center", va="top", fontsize=17, color=S.NAVY, fontweight="bold")
    for k, (y, lab, col) in enumerate([(0.68, "Bitcoin (BTC):\nkept 1 MB\nblocks", S.NAVY), (0.30, "Bitcoin Cash\n(BCH): new\n8 MB blocks", S.RED)]):
        f.add_artist(FancyArrowPatch((0.44, 0.545), (0.52, y + 0.045), transform=f.transFigure, arrowstyle="-", lw=3, color=col))
        for j in range(3):
            box(f, 0.53 + j * 0.10, y, 0.08, 0.09, "", fc=col)
        f.text(0.82, y + 0.045, lab, fontsize=17, color=col, va="center", fontweight="bold")
    f.text(0.06, 0.18, "No board, no judge: the side that wanted bigger blocks left with its own coin. Both chains still run.",
           fontsize=18, color=S.NAVY)
    f.text(0.06, 0.10, f"Sources: MIT Technology Review (article 1 Aug 2017) and Fox Business (article 8 Aug 2017), read {d['read']}.",
           fontsize=14, color=S.GREY)
    save(f, "4-16-bitcoin-cash-fork.png")


def india_timeline():
    f = fig("India's crypto rules came in steps, 2018 to 2026", f"regulatory environment in India, as read on 19-20 Dec 2026: rules change, check the latest", 16)
    ev = [("Apr 2018", "RBI tells banks:\nno service to\ncrypto firms", S.RED), ("Mar 2020", "Supreme Court\nsets that\ncircular aside", S.NAVY),
          ("2022", "30% tax on VDA\nincome; 1% TDS\nfrom 1 Jul 2022", S.NAVY), ("Nov-Dec 2022", "RBI digital rupee\n(e₹) pilots\nbegin", S.NAVY),
          ("Mar 2023", "Exchanges under\nPMLA; register\nwith FIU-IND", S.NAVY), ("Sep 2024", "MeitY National\nBlockchain\nFramework", S.NAVY),
          ("Apr 2026", "Income-tax Act\n2025 in force;\n30% and 1% kept", S.NAVY)]
    f.add_artist(plt.Line2D([0.04, 0.96], [0.58, 0.58], color=S.GREY, lw=3, transform=f.transFigure))
    w = 0.92 / len(ev)
    for i, (d, t, c) in enumerate(ev):
        x = 0.04 + i * w + w / 2
        f.add_artist(plt.Circle((x, 0.58), 0.011, color=c, transform=f.transFigure))
        if i % 2 == 0:
            f.text(x, 0.615, d, ha="center", va="bottom", fontsize=17, color=c, fontweight="bold")
            f.text(x, 0.665, t, ha="center", va="bottom", fontsize=16, color=S.NAVY, linespacing=1.35)
        else:
            f.text(x, 0.545, d, ha="center", va="top", fontsize=17, color=c, fontweight="bold")
            f.text(x, 0.495, t, ha="center", va="top", fontsize=16, color=S.NAVY, linespacing=1.35)
    f.text(0.04, 0.25, "VDA = virtual digital asset (crypto, NFTs).   TDS = tax deducted at source.", fontsize=15, color=S.NAVY)
    f.text(0.04, 0.205, "PMLA = anti-money-laundering law.   FIU-IND = Financial Intelligence Unit-India.", fontsize=15, color=S.NAVY)
    f.text(0.04, 0.145, "As of Dec 2026: still no full crypto law. Crypto is taxed and watched, not banned.",
           fontsize=16, color=S.RED, fontweight="bold")
    f.text(0.04, 0.08, "Sources: RBI, Supreme Court, Income Tax Dept, PIB; The Crypto Times (article 17 Dec 2026, "
           f"read {F['nolaw']['read']}).", fontsize=14, color=S.GREY)
    save(f, "4-16-india-timeline.png")


def unit_chain():
    R, V, P, G = N["L13"], N["L14"], N["L15"]["pilot"], N["L16"]
    f = fig("Unit IV in one line: a project must survive four tests", "risk → value → buy-in → governance and rules → decision", 16)
    st = [("Risk", f"top score\n{R['max_before']} → {R['max_after']}", 13), ("Value", f"payback {V['payback']:g} y\nNPV ₹{lakh(V['npv'])} lakh", 14),
          ("Buy-in", f"pilot: {P['weavers']} weavers\n{P['months']} months", 15), ("Rules", f"board vote\n{G['upgrade_need']} of {G['seats']}; pay in ₹", 16)]
    w, g = 0.17, 0.03
    for i, (h, b, lec) in enumerate(st):
        x = 0.03 + i * (w + g)
        box(f, x, 0.55, w, 0.13, h, fc=S.NAVY, fs=24)
        box(f, x, 0.32, w, 0.19, b, fc="#F3F4F6", tc=S.NAVY, fs=18, bold=False)
        f.text(x + w / 2, 0.26, f"Lecture {lec}", ha="center", fontsize=15, color=S.GREY)
        arrow(f, x + w + 0.003, 0.615, x + w + g - 0.003, 0.615)
    box(f, 0.03 + 4 * (w + g), 0.47, 0.11, 0.21, V["dec_after"], fc=S.RED, fs=26)
    f.text(0.5, 0.15, "Ganga Jute Co-op: example business. Fail any test and the answer is wait, pilot or no-go.",
           ha="center", fontsize=17, color=S.NAVY)
    save(f, "4-16-unit-chain.png")


ALL = [risk_families, real_failures, garbage_in, risk_steps, risk_matrix, risk_after, cost_benefit, payback, npv,
       scorecard, risk_value_grid, interactive_pic, no_premium, gain_lose, power_interest, pilot, pitch, buyin_steps,
       three_questions, board_vote, bch_fork, india_timeline, unit_chain]
if __name__ == "__main__":
    for fn in ALL:
        if want(fn.__name__): fn()
