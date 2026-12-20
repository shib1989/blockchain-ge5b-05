"""make_u2_figs.py — pictures for Blockchain (GE 5B-05) Unit II (Lectures 5-8), 1920x1080, SKF style.

Each picture: hook line on top (plain words, big), formal terms small underneath. Every number comes from
u2_numbers.json (made by u2_numbers.py). Co-op numbers are example numbers and the pictures say so.
Run: python3 u2_numbers.py && python3 make_u2_figs.py
"""
import json, os, sys, textwrap
import numpy as np
sys.path.insert(0, "/mnt/project-files/course-materials/blockchain/shared")
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

S.setup()
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u2_numbers.json")))
AMBER = "#D97706"


def inr(v):
    """Indian digit grouping, as on the slides: 120000 -> 1,20,000."""
    t = str(int(v))
    if len(t) <= 3: return t
    head, tail = t[:-3], t[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join(([head] if head else []) + parts) + "," + tail


def fig(title, sub, lec):
    f = plt.figure(figsize=S.FIGSIZE)
    S.title(f, title, sub)
    S.footer(f, f"Blockchain (GE 5B-05) · Unit II · Lecture {lec} · SKF")
    return f


def save(f, name): S.save(f, os.path.join(OUT, name)); print("wrote", name)


def box(f, x, y, w, h, text, fc=S.NAVY, tc="white", fs=20, bold=True, ec="none", lw=0, ls="-"):
    f.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012", transform=f.transFigure,
                                fc=fc, ec=ec, lw=lw, ls=ls))
    f.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
           fontweight="bold" if bold else "normal", linespacing=1.25)


def arrow(f, x1, y1, x2, y2, col=S.RED, lw=4, ms=30):
    f.add_artist(FancyArrowPatch((x1, y1), (x2, y2), transform=f.transFigure, arrowstyle="-|>",
                                 mutation_scale=ms, lw=lw, color=col))


def note(f, text, y=0.075, x=0.03, col=S.GREY, fs=15):
    f.text(x, y, text, fontsize=fs, color=col, ha="left", va="center")


# ============================ L5 ============================
L5 = N["L5"]
P = L5["coop"]["parties"]

# 1. sustaining vs disruptive on the co-op's chain
f = fig("Same chain, faster proof, or a new way to sell?",
        "sustaining innovation (top) vs disruptive innovation (bottom) · Ganga Jute Co-op, example business", 5)
f.text(0.03, 0.77, "Sustaining", fontsize=24, fontweight="bold", color=S.NAVY)
f.text(0.03, 0.725, "same players, same model; the record gets better", fontsize=16, color=S.GREY)
xs = [0.04, 0.28, 0.52, 0.76]
for i, p in enumerate(P):
    box(f, xs[i], 0.52, 0.2, 0.14, p, fs=21)
    if i < 3: arrow(f, xs[i] + 0.205, 0.59, xs[i + 1] - 0.005, 0.59, col=S.NAVY)
box(f, 0.04, 0.43, 0.92, 0.065, f"one shared record of every hand-over  ·  answer to 'where was it made?': {L5['trace_before_days']} days → minutes",
    fc=S.NAVY_T, tc=S.NAVY, fs=17)
f.text(0.03, 0.35, "Disruptive", fontsize=24, fontweight="bold", color=S.RED)
f.text(0.03, 0.305, "a middle step changes; the business model is new", fontsize=16, color=S.GREY)
xs2 = [0.04, 0.28, 0.76]
for i, p in zip(range(3), [P[0], P[1], P[3]]):
    box(f, xs2[i], 0.12, 0.2, 0.14, p, fs=21, fc=S.RED if i == 1 else S.NAVY)
arrow(f, 0.245, 0.19, 0.275, 0.19, col=S.NAVY)
arrow(f, 0.485, 0.19, 0.755, 0.19, col=S.RED)
box(f, 0.52, 0.215, 0.2, 0.06, "Exporter: optional", fc="white", tc=S.GREY, fs=15, ec=S.GREY, lw=1.5, ls="--")
f.text(0.62, 0.145, "co-op sells direct, proof attached", fontsize=16, color=S.RED, ha="center")
save(f, "2-05-sustain-vs-disrupt.png")

# 2. Iansiti & Lakhani 2x2
f = fig("Most blockchain uses start small and simple",
        "Iansiti & Lakhani (HBR, 2017): novelty × coordination · their examples", 5)
ax = f.add_axes([0.12, 0.17, 0.8, 0.63])
ax.set_xlim(0, 2); ax.set_ylim(0, 2); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(True); sp.set_color(S.GREY)
ax.axvline(1, color=S.GREY, lw=1.5); ax.axhline(1, color=S.GREY, lw=1.5)
quad = [(0.5, 0.5, "Single use", "bitcoin payments", S.NAVY_T),
        (1.5, 0.5, "Localization", "a private ledger for\nfinancial deals", S.NAVY_T),
        (0.5, 1.5, "Substitution", "shop gift cards\nbased on bitcoin", S.NAVY_T),
        (1.5, 1.5, "Transformation", "self-executing\nsmart contracts", S.RED_T)]
for x, y, h, e, c in quad:
    ax.add_patch(plt.Rectangle((x - 0.5, y - 0.5), 1, 1, color=c, alpha=0.6, lw=0))
    ax.text(x, y + 0.2, h, ha="center", va="center", fontsize=24, fontweight="bold", color=S.RED if h == "Transformation" else S.NAVY)
    ax.text(x, y - 0.17, e, ha="center", va="center", fontsize=18, color=S.INK if hasattr(S, "INK") else "#111827")
ax.set_xlabel("Novelty: how new to the world  →", fontsize=18)
ax.set_ylabel("Coordination: how many parties must agree  →", fontsize=17)
note(f, "Their point: blockchain is a foundational technology (like TCP/IP), so change comes slowly, from bottom-left to top-right.", y=0.085)
save(f, "2-05-novelty-coordination-2x2.png")

# 3. Where this is used today: Broadridge DLR, banks settle short loans (repo) on a shared ledger
D = N["dlr"]
f = fig(f"Banks now settle ${D['adv_2025_bn']} billion a day on one shared ledger",
        f"Broadridge DLR (Distributed Ledger Repo) · repo = a short loan backed by bonds · source: Broadridge, {D['release']}", 5)
ax = f.add_axes([0.2, 0.24, 0.72, 0.52])
ax.barh([1, 0], [D["adv_2024_bn"], D["adv_2025_bn"]], color=[S.RED, S.NAVY], height=0.55)
ax.set_xlim(0, 450)
ax.set_yticks([1, 0]); ax.set_yticklabels([f"{D['month']} 2024", f"{D['month']} 2025"], fontsize=20)
ax.text(D["adv_2024_bn"] + 6, 1, f"${D['adv_2024_bn']} billion a day", va="center", fontsize=20, color=S.RED, fontweight="bold")
ax.text(D["adv_2025_bn"] - 6, 0, f"${D['adv_2025_bn']} billion a day", va="center", ha="right", fontsize=20, color="white", fontweight="bold")
ax.set_xlabel("US dollars settled on the shared ledger, average per day (billion)", fontsize=17)
ax.text(0.98, 0.62, f"up {D['growth_pct']}% in one year", transform=ax.transAxes, ha="right", fontsize=19, color=S.NAVY)
note(f, "Sustaining value: the same banks and the same short loans, settled faster on one shared record.", y=0.085, col=S.NAVY, fs=17)
save(f, "2-05-shared-ledger-repo.png")

# 4. the co-op's two kinds of value (example numbers)
f = fig("Two kinds of value for the Ganga Jute Co-op",
        "example business, example numbers · left: sustaining (faster proof) · right: disruptive (new way to sell)", 5)
a1 = f.add_axes([0.08, 0.16, 0.38, 0.58]); a2 = f.add_axes([0.58, 0.16, 0.38, 0.58])
a1.bar([0, 1], [L5["trace_before_days"] * 24 * 60, L5["trace_after_min"]], color=[S.RED, S.NAVY], width=0.55)
a1.set_yscale("log"); a1.set_ylim(0.5, 4e5)
a1.set_xticks([0, 1]); a1.set_xticklabels(["phone + paper", "shared record"], fontsize=17)
a1.set_ylabel("minutes to answer (log scale)", fontsize=16)
a1.text(0, L5["trace_before_days"] * 1440 * 1.3, f"{L5['trace_before_days']} days\n{L5['trace_calls']} calls", ha="center", fontsize=18, color=S.RED, fontweight="bold")
a1.text(1, L5["trace_after_min"] * 1.3, f"{L5['trace_after_min']} min", ha="center", fontsize=18, color=S.NAVY, fontweight="bold")
a1.set_title("'Where was this bag made?'", fontsize=19)
a2.bar([0, 1], [L5["weaver_now"], L5["weaver_direct"]], color=[S.RED, S.NAVY], width=0.55)
a2.set_ylim(0, 330); a2.set_xticks([0, 1]); a2.set_xticklabels(["via exporter", "direct, with proof"], fontsize=17)
a2.set_ylabel(f"weaver's ₹ from a ₹{inr(L5['shop_price'])} bag", fontsize=16)
for i, v, s in ((0, L5["weaver_now"], L5["share_now"]), (1, L5["weaver_direct"], L5["share_direct"])):
    a2.text(i, v + 10, f"₹{v} ({s}%)", ha="center", fontsize=18, fontweight="bold", color=S.RED if i == 0 else S.NAVY)
a2.set_title("Weaver's share of the shop price", fontsize=19)
save(f, "2-05-coop-value.png")

# ============================ L6 ============================
L6 = N["L6"]
Q = L6["questions"]
STOP_LABEL = {"state": "no", "writers": "no", "ttp": "yes", "trusted": "yes"}


def flowchart(case, fname, title, sub, lec=6, extra=None):
    c = L6["cases"][case]
    asked, res, ans = c["asked"], c["result"], c["answers"]
    f = fig(title, sub, lec)
    ys = [0.74, 0.635, 0.53, 0.425, 0.32, 0.215]
    for i, (k, q) in enumerate(Q):
        on = k in asked
        box(f, 0.04, ys[i], 0.5, 0.075, f"Q{i + 1}. {q}", fc=S.NAVY if on else S.LIGHT, tc="white" if on else S.GREY, fs=17)
        if i < 5:
            go = on and (Q[i + 1][0] in asked)
            arrow(f, 0.29, ys[i] - 0.002, 0.29, ys[i + 1] + 0.077, col=S.NAVY if go else S.LIGHT, lw=3, ms=20)
            f.text(0.305, (ys[i] + ys[i + 1] + 0.075) / 2, {"state": "yes", "writers": "yes", "ttp": "no", "known": "yes", "trusted": "no"}[k],
                   fontsize=15, color=S.NAVY if go else S.GREY, va="center")
        # the side exits
        if k in STOP_LABEL:
            col = S.RED if (on and k == asked[-1] and res.startswith("Use")) else S.LIGHT
            arrow(f, 0.545, ys[i] + 0.037, 0.605, ys[i] + 0.037, col=col if col != S.LIGHT else "#D1D5DB", lw=3, ms=20)
            f.text(0.56, ys[i] + 0.05, STOP_LABEL[k], fontsize=15, color=S.RED if col == S.RED else S.GREY)
        if k == "known":
            col = S.NAVY if (on and k == asked[-1]) else "#D1D5DB"
            arrow(f, 0.545, ys[i] + 0.037, 0.605, ys[i] + 0.037, col=col, lw=3, ms=20)
            f.text(0.56, ys[i] + 0.05, "no", fontsize=15, color=S.NAVY if col == S.NAVY else S.GREY)
    # result boxes
    def rb(y, text, hit, good):
        box(f, 0.61, y, 0.35, 0.075, text, fc=(S.NAVY if good else S.RED) if hit else "white",
            tc="white" if hit else S.GREY, fs=17, ec="none" if hit else "#D1D5DB", lw=1.5)
    db_hit = res.startswith("Use")
    stop_k = asked[-1]
    for k in STOP_LABEL:
        i = [q[0] for q in Q].index(k)
        rb(ys[i], "Use a normal database", db_hit and stop_k == k, False)
    rb(ys[3], "Permissionless blockchain", res.startswith("Permissionless"), True)
    pub, prv = res.startswith("Public"), res.startswith("Private")
    arrow(f, 0.17, 0.213, 0.17, 0.185, col=S.NAVY if pub else "#D1D5DB", lw=3, ms=18)
    arrow(f, 0.41, 0.213, 0.41, 0.185, col=S.NAVY if prv else "#D1D5DB", lw=3, ms=18)
    arrow(f, 0.545, 0.147, 0.605, 0.147, col=S.NAVY if (pub or prv) else "#D1D5DB", lw=3, ms=20)
    box(f, 0.07, 0.11, 0.2, 0.07, "yes: public", fc=S.NAVY if res.startswith("Public") else "white",
        tc="white" if res.startswith("Public") else S.GREY, fs=15, ec="#D1D5DB", lw=1.5)
    box(f, 0.31, 0.11, 0.2, 0.07, "no: private", fc=S.NAVY if res.startswith("Private") else "white",
        tc="white" if res.startswith("Private") else S.GREY, fs=15, ec="#D1D5DB", lw=1.5)
    rb(0.11, res if not db_hit and not res.startswith("Permissionless") else "Permissioned blockchain",
       (not db_hit) and not res.startswith("Permissionless"), True)
    if extra:  # one plain line in the free space right of Q6
        f.text(0.612, 0.252, extra, fontsize=15, color=S.NAVY, va="center", ha="left", linespacing=1.2)
    f.text(0.04, 0.07, "navy = the path taken  ·  red = stop: a normal database is enough  ·  grey = not reached", fontsize=15, color=S.GREY)
    save(f, fname)


flowchart("Ganga Jute Co-op proof of origin", "2-06-flow-coop.png",
          "The jute co-op passes all six questions",
          "Wüst & Gervais (2018) 'Do you need a blockchain?' flow · Ganga Jute Co-op, example business",
          extra="Public permissioned here = a consortium\nchain (Lecture 2) that anyone can read.")
flowchart("College library register", "2-06-flow-library.png",
          "The library register stops at question 2",
          "Wüst & Gervais (2018) flow · one clerk writes, so a normal database is enough")
flowchart("UPI payment (Riya pays Arif Rs 500)", "2-06-flow-upi.png",
          "UPI stops at question 3: a trusted party exists",
          "Wüst & Gervais (2018) flow · banks and NPCI (National Payments Corporation of India) keep the record")

# criteria score sheet
f = fig(f"Co-op scores {L6['tot_coop']} of {L6['max']}; the library scores {L6['tot_lib']}",
        "a quick criteria check built from Wüst & Gervais (2018) · 0 = no, 1 = partly, 2 = yes · example numbers", 6)
ax = f.add_axes([0.34, 0.2, 0.6, 0.55])
y = np.arange(len(L6["criteria"]))[::-1]
ax.barh(y + 0.2, L6["score_coop"], height=0.38, color=S.NAVY, label=f"Ganga Jute Co-op ({L6['tot_coop']})")
ax.barh(y - 0.2, L6["score_lib"], height=0.38, color=S.RED, label=f"College library ({L6['tot_lib']})")
ax.set_yticks(y); ax.set_yticklabels(L6["criteria"], fontsize=18)
ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["0 no", "1 partly", "2 yes"], fontsize=16); ax.set_xlim(0, 2.2)
ax.legend(loc="lower right", fontsize=16, frameon=False, bbox_to_anchor=(1.0, 1.0), ncol=2)
for yy, a, b in zip(y, L6["score_coop"], L6["score_lib"]):
    ax.text(a + 0.03, yy + 0.2, str(a), va="center", fontsize=15, color=S.NAVY, fontweight="bold")
    ax.text(b + 0.03, yy - 0.2, str(b), va="center", fontsize=15, color=S.RED, fontweight="bold")
note(f, f"Rule of thumb (example): {L6['rule_hi']} or more, look at blockchain; {L6['rule_lo']} or less, use a database; in between, walk the flow.", y=0.085, col=S.NAVY, fs=16)
save(f, "2-06-criteria-score.png")

# picture of the interactive (same questions, same answers as the HTML)
f = fig("Try it: six yes/no questions give an answer",
        "2-06-do-you-need-a-blockchain-interactive.html · works offline in any browser · same logic as the Python slide", 6)
c = L6["cases"]["Ganga Jute Co-op proof of origin"]
for i, (k, q) in enumerate(Q):
    yy = 0.7 - i * 0.085
    f.text(0.06, yy, f"{i + 1}. {q}", fontsize=18, color=S.INK if hasattr(S, "INK") else "#111827", va="center")
    v = c["answers"][k]
    box(f, 0.52, yy - 0.03, 0.08, 0.06, "Yes", fc=S.NAVY if v else "white", tc="white" if v else S.GREY, fs=16, ec="#D1D5DB", lw=1.5)
    box(f, 0.61, yy - 0.03, 0.08, 0.06, "No", fc=S.NAVY if not v else "white", tc="white" if not v else S.GREY, fs=16, ec="#D1D5DB", lw=1.5)
box(f, 0.73, 0.33, 0.24, 0.3, "Answer:\n" + textwrap.fill(c["result"], 16), fc=S.NAVY, fs=21)
f.text(0.85, 0.30, "= a consortium chain\nthat anyone can read", ha="center", va="top", fontsize=16, color=S.NAVY)
note(f, "Shown: the Ganga Jute Co-op's answers. Students change one answer and watch the result change.", y=0.13, col=S.NAVY, fs=17)
save(f, "2-06-interactive-preview.png")

# ============================ L7 ============================
L7 = N["L7"]
f = fig("Six action principles, in the order you use them",
        "managing blockchain for business value · built from Furlonger & Uzureau (2019) and this course's Lectures 4-6", 7)
for i, (h, b) in enumerate(L7["principles"]):
    x = 0.04 + i * 0.155; yb = 0.15 + i * 0.055
    box(f, x, yb, 0.145, 0.22, f"{i + 1}\n{textwrap.fill(h, 14)}", fc=S.RED if i == 0 else S.NAVY, fs=16)
    f.text(x + 0.0725, yb + 0.235, textwrap.fill(b, 15), ha="center", va="bottom", fontsize=15, color=S.GREY)
note(f, "Each step climbs on the one before: skip one and the later steps wobble.", y=0.08, col=S.NAVY, fs=17)
save(f, "2-07-action-principles.png")

f = fig("Know which kind you are building",
        "Furlonger & Uzureau (2019): five elements of blockchain and the spectrum built from them", 7)
els = ["Distribution", "Encryption", "Immutability", "Tokenization", "Decentralization"]
rows = [("Blockchain-inspired", 3, "mostly one firm in charge;\nmost enterprise pilots"),
        ("Blockchain-complete", 5, "all five, incl. tokens and\nsmart contracts"),
        ("Enhanced", 5, "all five + AI, IoT\n(sensors), identity")]
for j, e in enumerate(els):
    f.text(0.3025 + j * 0.1, 0.715 if j % 2 == 0 else 0.67, e, ha="center", fontsize=15, color=S.NAVY, fontweight="bold")
for i, (name, k, d) in enumerate(rows):
    yy = 0.56 - i * 0.17
    f.text(0.03, yy + 0.04, name, fontsize=20, fontweight="bold", color=S.RED if i == 0 else S.NAVY, va="center")
    for j in range(5):
        box(f, 0.26 + j * 0.1, yy, 0.085, 0.08, "✓" if j < k else "–", fc=S.NAVY if j < k else S.LIGHT,
            tc="white" if j < k else S.GREY, fs=22)
    if i == 2: box(f, 0.77, yy + 0.005, 0.15, 0.07, "+ AI, IoT, ID", fc=AMBER, fs=16)
    f.text(0.77, yy + 0.04, d if i < 2 else "", fontsize=14, color=S.GREY, va="center")
note(f, "The co-op's pilot is blockchain-inspired: shared, sealed records, no tokens yet. That is a fine place to start.", y=0.08, col=S.NAVY, fs=17)
save(f, "2-07-spectrum.png")

f = fig(f"The co-op's pilot pays back in month {L7['payback_months']}",
        f"example numbers · pilot cost ₹{inr(L7['pilot_cost'])} · gain ₹{inr(L7['monthly_gain'])} a month", 7)
ax = f.add_axes([0.14, 0.17, 0.8, 0.58])
m = np.arange(len(L7["cum"]))
ax.plot(m, L7["cum"], color=S.NAVY, lw=4, marker="o", ms=8, label="money saved or earned so far")
ax.axhline(L7["pilot_cost"], color=S.RED, lw=3, ls="--", label="pilot cost")
ax.scatter([L7["payback_months"]], [L7["pilot_cost"]], s=350, color=S.RED, zorder=5)
ax.annotate(f"month {L7['payback_months']}: paid back", (L7["payback_months"], L7["pilot_cost"]), xytext=(L7["payback_months"] + 0.4, L7["pilot_cost"] - 45000),
            fontsize=18, color=S.RED, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=2))
ax.set_xlabel("months after the pilot starts", fontsize=17); ax.set_ylabel("rupees", fontsize=17)
ax.set_xticks(m); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"₹{inr(v)}"))
ax.legend(loc="upper left", fontsize=16, frameon=False)
save(f, "2-07-pilot-payback.png")

# ============================ L8 ============================
L8 = N["L8"]


def plan_fig(plan, fname, title, sub):
    f = fig(title, sub, 8)
    for i, fld in enumerate(L8["fields"]):
        col, row = i % 2, i // 2
        x = 0.04 + col * 0.475; yy = 0.64 - row * 0.165
        f.add_artist(FancyBboxPatch((x, yy), 0.455, 0.145, boxstyle="round,pad=0,rounding_size=0.01", transform=f.transFigure,
                                    fc=S.LIGHT if plan else "white", ec=S.NAVY_T, lw=2))
        f.text(x + 0.015, yy + 0.108, f"{i + 1}. {fld}", fontsize=18, fontweight="bold", color=S.RED if i == 3 else S.NAVY, va="center")
        if plan:
            f.text(x + 0.015, yy + 0.045, plan[fld], fontsize=17, color="#111827", va="center")
        else:
            f.add_artist(plt.Line2D([x + 0.015, x + 0.44], [yy + 0.035, yy + 0.035], color="#9CA3AF", lw=1.5, ls=":", transform=f.transFigure))
    save(f, fname)


plan_fig(L8["plan_coop"], "2-08-plan-coop.png", "One page: the Ganga Jute Co-op's action plan",
         "example business · eight boxes · box 4 (why not a database) is the one most plans skip")
plan_fig(None, "2-08-plan-blank.png", "Your turn: one business, eight boxes",
         "action plan, first draft · fill in pairs in 20 minutes · keep each box to one line")

f = fig("Today's hour: half of it is yours", "workshop plan for Lecture 8 (60 minutes)", 8)
x = 0.04; tot = 60
for i, (name, mins) in enumerate(L8["workshop"]):
    w = 0.92 * mins / tot
    box(f, x + 0.003, 0.42, w - 0.006, 0.2, f"{mins} min", fc=S.RED if "Draft" in name else S.NAVY, fs=20)
    if i % 2 == 0: f.text(x + w / 2, 0.38, textwrap.fill(name, 14), ha="center", va="top", fontsize=16, color="#111827")
    else: f.text(x + w / 2, 0.66, textwrap.fill(name, 14), ha="center", va="bottom", fontsize=16, color="#111827")
    x += w
note(f, "Students write; the teacher walks around, then reviews three plans with the whole class.", y=0.15, col=S.NAVY, fs=17)
save(f, "2-08-workshop-timeline.png")

f = fig("Unit II in one line: from 'why' to 'your plan'", "Lectures 5-8 · the Ganga Jute Co-op's answer at each step (example business)", 8)
steps = [("L5", "Disrupt or sustain?", "Sustain first:\nfaster proof"), ("L6", "Is it the answer?", "Yes: consortium\nchain"),
         ("L7", "Action principles", "Pilot: 5 weavers,\n8 weeks"), ("L8", "Action plan", "One page,\neight boxes")]
for i, (l, h, a) in enumerate(steps):
    x = 0.04 + i * 0.24
    box(f, x, 0.5, 0.2, 0.2, f"{l}\n{h}", fc=S.RED if i == 3 else S.NAVY, fs=19)
    box(f, x, 0.25, 0.2, 0.17, a, fc=S.LIGHT, tc=S.NAVY, fs=17)
    if i < 3: arrow(f, x + 0.205, 0.6, x + 0.235, 0.6, col=S.RED)
note(f, "Next: revise Units I and II, then Unit III asks how blockchain builds new business models.", y=0.13, col=S.NAVY, fs=18)
save(f, "2-08-unit2-summary.png")
