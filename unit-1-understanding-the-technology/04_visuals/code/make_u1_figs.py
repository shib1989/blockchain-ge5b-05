"""make_u1_figs.py — pictures for Blockchain (GE 5B-05) Unit I (Lectures 1-4), 1920x1080, SKF style.

Each picture: hook line on top (plain words, big), formal terms small underneath. Every number comes from
u1_numbers.json (made by u1_numbers.py): hashes are real SHA-256 values from Python hashlib; market numbers and
dates come from the FACTS table there (each with its source). Teaching examples (Riya, Arif, Mina, Tapan, the
Ganga Jute Co-op) are made up and the pictures say "example".
Run: python3 u1_numbers.py && python3 make_u1_figs.py
"""
import json, os, sys
import numpy as np
sys.path.insert(0, "/mnt/project-files/course-materials/blockchain/shared")
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle

S.setup()
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u1_numbers.json")))
AMBER = "#D97706"
MONO = "DejaVu Sans Mono"
CH = N["toy_chain"]["blocks"]
F = {f["key"]: f for f in N["facts"]}
ONLY = sys.argv[1:]          # optional: only make pictures whose name contains one of these words


def fig(title, sub, lec):
    f = plt.figure(figsize=S.FIGSIZE)
    S.title(f, title, sub)
    S.footer(f, f"Blockchain (GE 5B-05) · Unit I · Lecture {lec} · SKF")
    return f


def want(name): return not ONLY or any(w in name for w in ONLY)
def save(f, name): S.save(f, os.path.join(OUT, name)); print("wrote", name)


def box(f, x, y, w, h, text, fc=S.NAVY, tc="white", fs=20, bold=True, ec="none", lw=2, family=None, ls="-"):
    f.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015", transform=f.transFigure,
                                fc=fc, ec=ec, lw=lw, ls=ls))
    if text:
        f.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
               fontweight="bold" if bold else "normal", family=family, linespacing=1.25)


def arrow(f, x1, y1, x2, y2, col=S.RED, lw=4, ms=30):
    f.add_artist(FancyArrowPatch((x1, y1), (x2, y2), transform=f.transFigure, arrowstyle="-|>", mutation_scale=ms, lw=lw, color=col))


def legend(f, items, y=0.085, x=0.05, gap=0.3):
    for i, (col, lab) in enumerate(items):
        f.text(x + i * gap, y, "■", color=col, fontsize=22, va="center")
        f.text(x + i * gap + 0.025, y, lab, fontsize=16, color=col if col != S.LIGHT else S.GREY, va="center")


def short(h, n=8): return h[:n] + "…"


def inr(n):
    """Indian digit grouping: 3 digits, then 2s (11,38,124)."""
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    while len(head) > 2: tail = head[-2:] + "," + tail; head = head[:-2]
    return (head + "," + tail) if head else tail
assert inr(1138124) == "11,38,124" and inr(1000) == "1,000"


# ============================== Lecture 1 ==============================
if want("1-01-one-book"):
    f = fig("One bank keeps the book, or everyone keeps the same book",
            "centralised ledger (one record keeper) vs distributed ledger (shared copies)", 1)
    f.text(0.05, 0.78, "Today: UPI", fontsize=24, fontweight="bold", color=S.GREY)
    box(f, 0.17, 0.42, 0.16, 0.2, "Bank's\nledger", fc=S.NAVY, fs=22)
    for (x, y, nm) in [(0.04, 0.62, "Riya"), (0.37, 0.62, "Arif"), (0.04, 0.24, "Mina"), (0.37, 0.24, "Tapan")]:
        box(f, x, y, 0.1, 0.08, nm, fc=S.NAVY_T, tc=S.NAVY, fs=18)
        arrow(f, x + 0.05 + (0.07 if x < 0.2 else -0.07) * 0.6, y + (0 if y > 0.5 else 0.08),
              0.25 + (-0.05 if x < 0.2 else 0.05), 0.52 + (0.1 if y > 0.5 else -0.1), col=S.GREY, lw=2.5, ms=22)
    f.text(0.25, 0.15, "Fast. But one party keeps the only book.", ha="center", fontsize=17, color=S.NAVY)
    f.add_artist(plt.Line2D([0.5, 0.5], [0.12, 0.8], color=S.LIGHT, lw=2, transform=f.transFigure))
    f.text(0.54, 0.78, "Blockchain idea: a shared notebook", fontsize=22, fontweight="bold", color=S.RED)
    page = ["new coins to Riya 1000", "Riya pays Arif 500"]
    for k, (nm, edited) in enumerate([("Riya", False), ("Arif", False), ("Mina", True), ("Tapan", False)]):
        x, y = 0.515 + (k % 2) * 0.23, 0.47 - (k // 2) * 0.27
        box(f, x, y, 0.225, 0.22, "", fc="white", ec=S.RED if edited else S.NAVY, lw=3)
        f.text(x + 0.1125, y + 0.185, f"{nm}'s copy", ha="center", fontsize=17, fontweight="bold", color=S.RED if edited else S.NAVY)
        lines = [page[0], "Riya pays Arif 5000" if edited else page[1]]
        for j, ln in enumerate(lines):
            f.text(x + 0.012, y + 0.11 - j * 0.06, ln, fontsize=14, color=S.RED if (edited and j == 1) else S.NAVY, family=MONO)
    f.text(0.75, 0.15, "One copy edited: the other 3 copies outvote it.", ha="center", fontsize=17, color=S.NAVY)
    legend(f, [(S.NAVY, "copy agrees"), (S.RED, "copy edited, caught")], y=0.08, x=0.54, gap=0.18)
    f.text(0.05, 0.08, "Example names and amounts", fontsize=15, color=S.GREY)
    save(f, "1-01-one-book-vs-shared.png")

if want("1-01-nutshell"):
    f = fig("The whole subject on one line: how it works → where it pays → risks → future",
            "Blockchain (GE 5B-05): five units, 19 lectures, one chain", 1)
    steps = [("The\ntechnology", "how a shared,\nlocked record works", "Unit I · L1–4", "Riya pays Arif ₹500"),
             ("Fit a business", "when it is the\nright answer", "Unit II · L5–8", "Ganga Jute Co-op:\nneed one?"),
             ("New business\nmodels", "tokens, ICOs,\nsmart contracts", "Unit III · L9–12", "pay weavers\nautomatically"),
             ("Risks\nand rules", "risk, value, people,\ngovernance, law", "Unit IV · L13–16", "go or no-go?"),
             ("The future\n+ your plan", "where it goes;\nyour paper prototype", "Unit V · L17–19", "your own\nproject")]
    w, gap = 0.172, 0.02
    for i, (head, sub, unit, ex) in enumerate(steps):
        x = 0.04 + i * (w + gap)
        box(f, x, 0.52, w, 0.2, head, fc=S.RED if i == 0 else S.NAVY, fs=19)
        f.text(x + w / 2, 0.45, sub, ha="center", va="center", fontsize=16, color=S.NAVY)
        box(f, x + 0.02, 0.32, w - 0.04, 0.06, unit, fc=S.LIGHT, tc=S.NAVY, fs=15)
        f.text(x + w / 2, 0.22, ex, ha="center", va="center", fontsize=16, color=S.GREY, style="italic")
        if i < 4: arrow(f, x + w + 0.002, 0.62, x + w + gap - 0.002, 0.62, lw=3, ms=22)
    f.text(0.04, 0.80, "Tech first (one unit), then business (four units).", fontsize=19, color=S.NAVY, fontweight="bold")
    f.text(0.04, 0.10, "Grey italic: the running examples (made up for teaching).", fontsize=15, color=S.GREY)
    save(f, "1-01-nutshell.png")

if want("1-01-timeline"):
    f = fig("From one white paper (2008) to India's digital rupee (2022)",
            "origins of blockchain: Bitcoin → Ethereum → Hyperledger (business) → central bank pilots", 1)
    ax = f.add_axes((0.05, 0.12, 0.9, 0.66)); ax.axis("off"); ax.set_xlim(2006.9, 2024.1); ax.set_ylim(-1, 1)
    ax.plot([2008, 2023], [0, 0], color=S.NAVY, lw=4)
    ev = [(2008.83, F["whitepaper"]["number"], "Bitcoin white paper\n(Satoshi Nakamoto, pen-name)", 0.62, S.RED),
          (2009.01, F["genesis"]["number"], "first block of Bitcoin\n(the genesis block)", -0.55, S.NAVY),
          (2015.58, F["ethereum"]["number"], "Ethereum goes live:\nprograms on a chain", 0.62, S.NAVY),
          (2015.96, F["hyperledger"]["number"], "Hyperledger (Linux Foundation):\nchains for business", -0.55, S.NAVY),
          (2022.71, F["merge"]["number"], "Ethereum moves to\nproof of stake", 0.62, S.NAVY),
          (2022.92, "Nov–Dec 2022", "RBI digital rupee (e₹)\npilots begin", -0.55, S.RED)]
    # year scale: a small tick every year; a year label only where it is at least 0.5 year from every event,
    # so no dot or stem sits on a label (his review, 20 Dec: the 2015 dots sat on "2016")
    for yr in range(2008, 2024): ax.plot([yr, yr], [-0.035, 0.035], color=S.GREY, lw=1.5, zorder=2)
    labels = [yr for yr in range(2008, 2024) if all(abs(yr - e[0]) >= 0.5 for e in ev)]
    assert 2016 not in labels and 2009 not in labels and len(labels) >= 10
    for yr in labels: ax.text(yr, -0.06, str(yr), ha="center", va="top", fontsize=15, color=S.GREY)
    for x, d, lab, y, c in ev:
        ax.plot([x, x], [0, 0.2 if y > 0 else -0.16], color=c, lw=2); ax.scatter([x], [0], s=160, color=c, zorder=5)
        ax.text(x, y, d, ha="center", va="bottom" if y > 0 else "top", fontsize=17, fontweight="bold", color=c)
        ax.text(x, y - 0.1 if y > 0 else y - 0.17, lab, ha="center", va="top", fontsize=15, color=S.NAVY)
    save(f, "1-01-timeline.png")

if want("1-01-market"):
    M = N["market"]
    f = fig(f"How big is the market? Four firms, four answers: {M['ratio']}× apart",
            f"global blockchain market size, {M['year']}, in billion US dollars (USD bn) — estimates differ", 1)
    ax = f.add_axes((0.3, 0.24, 0.62, 0.56))
    names = [e[0] for e in M["est"]]; vals = [e[1] for e in M["est"]]
    ax.barh(names, vals, color=[S.NAVY_M, S.NAVY, S.NAVY, S.NAVY_M], height=0.6)
    for i, v in enumerate(vals): ax.text(v + 0.8, i, f"USD {v:.2f} bn".replace(".70 ", ".7 "), va="center", fontsize=18, color=S.NAVY, fontweight="bold")
    ax.set_xlim(0, 75); ax.tick_params(labelsize=17); ax.set_xlabel("USD billion, 2025", fontsize=16)
    ax.grid(axis="x", color=S.LIGHT)
    f.text(0.05, 0.08, f"Lowest {M['low']}, highest {M['high']}: firms count different things. Always name the firm and the year.",
           fontsize=16, color=S.RED)
    save(f, "1-01-market-estimates.png")

if want("1-01-geographies"):
    M = N["market"]
    f = fig("North America is the biggest market; Asia-Pacific grows fastest",
            "share of the 2025 blockchain market held by North America, by firm — key geographies", 1)
    ax = f.add_axes((0.3, 0.25, 0.42, 0.54))
    names = [e[0] for e in M["na_share"]]; vals = [e[1] for e in M["na_share"]]
    ax.barh(names, vals, color=S.NAVY, height=0.6)
    for i, v in enumerate(vals): ax.text(v + 1, i, f"{v:g}%", va="center", fontsize=18, color=S.NAVY, fontweight="bold")
    ax.set_xlim(0, 60); ax.tick_params(labelsize=16); ax.set_xlabel("North America share, %", fontsize=16); ax.grid(axis="x", color=S.LIGHT)
    box(f, 0.76, 0.48, 0.2, 0.3, "Asia-Pacific:\nfastest\ngrowing", fc=S.RED, fs=22)
    f.text(0.86, 0.42, "say Mordor Intelligence\nand Global Market Insights", ha="center", va="top", fontsize=15, color=S.NAVY)
    f.text(0.05, 0.08, "About one third to two fifths of the money is in North America. The firms differ here too.",
           fontsize=16, color=S.NAVY)
    save(f, "1-01-geographies.png")

if want("1-01-players"):
    P = N["players"]
    f = fig("IBM is on every list; cloud giants on most",
            "major players: companies named in the 'key players' lists of the four market reports", 1)
    ax = f.add_axes((0.18, 0.25, 0.45, 0.54))
    top = P["top"][::-1]; v = [P["count"][c] for c in top]
    ax.barh(top, v, color=[S.RED if x == 4 else S.NAVY for x in v], height=0.6)
    for i, x in enumerate(v): ax.text(x + 0.05, i, f"{x} of 4", va="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.set_xlim(0, 4.8); ax.set_xticks([0, 1, 2, 3, 4]); ax.tick_params(labelsize=17); ax.set_xlabel("number of reports naming it", fontsize=16)
    f.text(0.68, 0.74, "Indian IT firms named too", fontsize=20, fontweight="bold", color=S.NAVY)
    for j, c in enumerate(P["india_it"]):
        box(f, 0.68, 0.62 - j * 0.1, 0.25, 0.075, c, fc=S.NAVY_T, tc=S.NAVY, fs=18)
    f.text(0.68, 0.2, "(Fortune Business Insights list)", fontsize=15, color=S.GREY)
    f.text(0.05, 0.08, "AWS = Amazon Web Services. Players: big IT and cloud firms, plus blockchain specialists (Ripple, Consensys).",
           fontsize=15, color=S.NAVY)
    save(f, "1-01-players.png")

if want("1-01-india"):
    T = N["tax"]
    f = fig("India: the RBI tries its own digital rupee, and taxes crypto income at 30%",
            "central bank digital currency (CBDC) pilots and the tax on virtual digital assets (VDA)", 1)
    box(f, 0.05, 0.17, 0.42, 0.6, "", fc=S.LIGHT)
    f.text(0.07, 0.71, "Digital rupee (e₹) pilots", fontsize=23, fontweight="bold", color=S.NAVY)
    for j, (d, t) in enumerate([("1 Nov 2022", "wholesale (e₹-W): banks settle\ngovernment bonds; 9 banks"),
                                ("1 Dec 2022", "retail (e₹-R): a digital token\nfor people and shops; 4 cities first")]):
        f.text(0.07, 0.6 - j * 0.2, d, fontsize=19, fontweight="bold", color=S.RED)
        f.text(0.07, 0.555 - j * 0.2, t, fontsize=17, color=S.NAVY, va="top")
    f.text(0.07, 0.235, "Issued by the RBI: legal tender, not a private coin.", fontsize=15, color=S.GREY)
    box(f, 0.53, 0.17, 0.42, 0.6, "", fc=S.LIGHT)
    f.text(0.55, 0.71, "Tax on crypto income (2022)", fontsize=23, fontweight="bold", color=S.NAVY)
    rows = [("bought for", f"₹{inr(T['buy'])}"), ("sold for", f"₹{inr(T['sell'])}"), ("gain", f"₹{inr(T['gain'])}"),
            ("tax at 30%", f"₹{inr(T['tax'])}")]
    for j, (a, b) in enumerate(rows):
        f.text(0.56, 0.6 - j * 0.075, a, fontsize=19, color=S.NAVY)
        f.text(0.9, 0.6 - j * 0.075, b, fontsize=19, color=S.RED if j == 3 else S.NAVY, ha="right", family=MONO, fontweight="bold")
    f.text(0.56, 0.26, "+ surcharge and cess; no other cost cut;\na loss cannot cut other income. (example)",
           fontsize=15, color=S.GREY, va="center")
    save(f, "1-01-india.png")

# ============================== Lecture 2 ==============================
def nodes(ax, cx, cy, r, n, cols, ring=None, lw=2):
    pts = [(cx + r * np.cos(2 * np.pi * k / n + 0.3), cy + r * np.sin(2 * np.pi * k / n + 0.3)) for k in range(n)]
    for a in range(n):
        for b in range(a + 1, n): ax.plot([pts[a][0], pts[b][0]], [pts[a][1], pts[b][1]], color=S.LIGHT, lw=1.5, zorder=1)
    for k, (x, y) in enumerate(pts): ax.add_patch(Circle((x, y), 0.07, color=cols[k % len(cols)], zorder=3))
    return pts

if want("1-02-three-types"):
    f = fig("Who may join and who may read? Three kinds of chain",
            "public (permissionless) · private (one owner) · consortium (a group of firms) — permissioned = needs approval", 2)
    for i, (head, sub, read, ex) in enumerate([
            ("Public", "anyone can join\nand add blocks", "anyone can read", "Bitcoin, Ethereum"),
            ("Private", "one company says\nwho may join", "only its staff read", "one bank's own chain"),
            ("Consortium", "a group of firms;\neach runs a copy", "members read", "a Hyperledger Fabric\nnetwork of firms")]):
        ax = f.add_axes((0.04 + i * 0.32, 0.38, 0.28, 0.4)); ax.set_xlim(-0.6, 0.6); ax.set_ylim(-0.6, 0.6); ax.axis("off"); ax.set_aspect("equal")
        if i == 0:
            nodes(ax, 0, 0, 0.42, 9, [S.NAVY, S.NAVY_M, S.GREY])
            ax.text(0, 0, "open\ndoor", ha="center", va="center", fontsize=16, color=S.RED, fontweight="bold")
        elif i == 1:
            ax.add_patch(Rectangle((-0.55, -0.55), 1.1, 1.1, fill=False, ec=S.RED, lw=3, ls="--"))
            nodes(ax, 0, 0, 0.35, 5, [S.NAVY])
            ax.text(0, 0, "one\nowner", ha="center", va="center", fontsize=16, color=S.RED, fontweight="bold")
        else:
            ax.add_patch(Rectangle((-0.55, -0.55), 1.1, 1.1, fill=False, ec=S.NAVY, lw=3, ls="--"))
            nodes(ax, 0, 0, 0.38, 4, [S.NAVY, AMBER, S.NAVY_M, S.GREY])
            ax.text(0, 0, "4 firms", ha="center", va="center", fontsize=16, color=S.RED, fontweight="bold")
        x = 0.04 + i * 0.32 + 0.14
        f.text(x, 0.33, head, ha="center", fontsize=24, fontweight="bold", color=S.NAVY)
        f.text(x, 0.305, sub, ha="center", va="top", fontsize=16, color=S.NAVY)
        f.text(x, 0.205, read, ha="center", va="top", fontsize=16, color=S.RED)
        f.text(x, 0.155, ex, ha="center", va="top", fontsize=15, color=S.GREY, style="italic")
    save(f, "1-02-three-types.png")

if want("1-02-block-anatomy"):
    b0, b1, b2 = CH[0], CH[1], CH[2]
    f = fig("Inside one block: a header that points back, and a body of payments",
            "block anatomy: header (6 fields) + body (transactions) · block hash = SHA-256 of the header", 2)
    box(f, 0.25, 0.115, 0.5, 0.66, "", fc="white", ec=S.NAVY, lw=4)
    f.text(0.5, 0.73, f"Block {b1['i']}", ha="center", va="center", fontsize=24, fontweight="bold", color=S.NAVY)
    f.text(0.265, 0.685, "HEADER", fontsize=16, fontweight="bold", color=S.NAVY, va="center")
    rows = [("block number", str(b1["i"]), S.NAVY), ("previous hash", short(b1["prev"], 16), S.NAVY),
            ("time", b1["time"], S.NAVY), ("Merkle root", short(b1["root"], 16), S.NAVY),
            ("target", N["toy_chain"]["target"], S.NAVY), ("nonce", str(b1["nonce"]), S.RED)]
    Y = {}
    for j, (lab, val, c) in enumerate(rows):
        y = 0.635 - j * 0.056; Y[lab] = y
        f.text(0.265, y, lab, fontsize=16, color=S.GREY, va="center")
        box(f, 0.43, y - 0.025, 0.305, 0.05, val, fc=S.LIGHT, tc=c, fs=17, family=MONO)
    f.text(0.265, 0.3, "BODY (the payments; the root is their one fingerprint)", fontsize=16, fontweight="bold", color=S.NAVY)
    tx = b1["txs"]
    box(f, 0.265, 0.19, 0.47, 0.085, f"{tx[0]} · {tx[1]}\n{tx[2]} · {tx[3]}", fc=S.LIGHT, tc=S.NAVY, fs=15, family=MONO, bold=False)
    box(f, 0.265, 0.13, 0.47, 0.05, "this block's hash  " + short(b1["hash"], 16), fc=S.NAVY, fs=17, family=MONO)
    box(f, 0.025, Y["previous hash"] - 0.085, 0.18, 0.17, f"Block {b0['i']}\nhash\n{short(b0['hash'], 8)}", fc=S.NAVY_T, tc=S.NAVY, fs=16, family=MONO)
    arrow(f, 0.207, Y["previous hash"], 0.247, Y["previous hash"], col=S.RED, lw=3)     # into the card, beside its row
    box(f, 0.795, 0.33, 0.18, 0.17, f"Block {b2['i']}\nprev\n{short(b2['prev'], 8)}", fc=S.NAVY_T, tc=S.NAVY, fs=16, family=MONO)
    arrow(f, 0.737, 0.155, 0.83, 0.325, col=S.RED, lw=3)
    f.text(0.5, 0.06, "nonce: the number tried until the hash starts 000 · real SHA-256 values · example payments",
           ha="center", fontsize=15, color=S.GREY)
    save(f, "1-02-block-anatomy.png")

if want("1-02-transaction-flow"):
    f = fig("One payment's journey: from Riya's phone to a locked block",
            "transaction flow in a public chain such as Bitcoin (conceptual)", 2)
    st = [("Pay", "Riya signs:\nRiya → Arif\n₹500"), ("Broadcast", "sent to\nevery computer\n(node)"), ("Check", "signature OK?\ndoes Riya\nhave ₹500?"),
          ("Wait", "joins the\nwaiting pool"), ("Block", f"packed in\nblock {CH[1]['i']};\nnonce {CH[1]['nonce']}"),
          ("Verify", "others\ncheck with\none hash"), ("Link", "next blocks\npoint to it")]
    w, gap = 0.116, 0.016
    for i, (h, s) in enumerate(st):
        x = 0.04 + i * (w + gap)
        box(f, x, 0.48, w, 0.18, h, fc=S.RED if i == 4 else S.NAVY, fs=18)
        f.text(x + w / 2, 0.43, s, ha="center", va="top", fontsize=16, color=S.NAVY)
        if i < 6: arrow(f, x + w, 0.57, x + w + gap, 0.57, lw=2.5, ms=18)
    f.text(0.04, 0.76, "7 steps. Red: the costly step (proof of work).", fontsize=19, fontweight="bold", color=S.NAVY)
    f.text(0.04, 0.17, "After each new block on top, the payment is one more 'confirmation' deeper and harder to undo.",
           fontsize=17, color=S.NAVY)
    f.text(0.04, 0.1, "Example payment; the same numbers run through the animation.", fontsize=15, color=S.GREY)
    save(f, "1-02-transaction-flow.png")

if want("1-02-consensus"):
    P, V = N["pos"], N["vote"]
    f = fig("Who adds the next block? Work hardest, stake most, or vote",
            "consensus: proof of work (PoW) · proof of stake (PoS) · voting (PBFT-like, for consortium chains)", 2)
    ax = f.add_axes((0.07, 0.27, 0.24, 0.43))
    tries = [b["tries"] for b in CH]
    ax.bar([str(b['i']) for b in CH], tries, color=S.NAVY); ax.set_xlabel("block", fontsize=15)
    top = max(tries) * 1.18
    for k, t in enumerate(tries): ax.text(k, t + top * 0.015, inr(t), ha="center", fontsize=15, color=S.NAVY, fontweight="bold")
    ax.set_ylabel("tries", fontsize=15); ax.tick_params(labelsize=14); ax.set_ylim(0, top)
    f.text(0.18, 0.78, "Proof of work", ha="center", fontsize=22, fontweight="bold", color=S.NAVY)
    f.text(0.18, 0.1, "first to find a good\nnonce adds the block", ha="center", fontsize=16, color=S.NAVY)
    ax = f.add_axes((0.39, 0.27, 0.26, 0.43))
    ks = list(P["stakes"]); x = np.arange(3)
    ax.bar(x - 0.2, [P["stakes"][k] * 10 for k in ks], 0.38, color=S.NAVY_T, label="stake × 10")
    ax.bar(x + 0.2, [P["picks"][k] for k in ks], 0.38, color=S.NAVY, label=f"picked (of {inr(P['rounds'])})")
    for i, k in enumerate(ks): ax.text(i + 0.2, P["picks"][k] + 12, str(P["picks"][k]), ha="center", fontsize=15, color=S.NAVY, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels([k.replace("Validator ", "") + f" ({P['stakes'][k]}%)" for k in ks], fontsize=15)
    ax.legend(fontsize=14, frameon=False, loc="upper right"); ax.set_ylim(0, 760); ax.tick_params(labelsize=14)
    f.text(0.52, 0.78, "Proof of stake", ha="center", fontsize=22, fontweight="bold", color=S.NAVY)
    f.text(0.52, 0.1, "picked by lottery, more\nstake = more chances", ha="center", fontsize=16, color=S.NAVY)
    ax = f.add_axes((0.72, 0.22, 0.24, 0.48)); ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.axis("off"); ax.set_aspect("equal")
    for k in range(V["n"]):
        a = np.pi / 2 + 2 * np.pi * k / V["n"]; px, py = 0.6 * np.cos(a), 0.6 * np.sin(a)
        bad = k == V["n"] - 1
        ax.add_patch(Circle((px, py), 0.22, color=S.RED if bad else S.NAVY))
        ax.text(px, py, "no" if bad else "yes", ha="center", va="center", color="white", fontsize=16, fontweight="bold")
    ax.text(0, 0, f"{V['need']} of {V['n']}\n= agreed", ha="center", va="center", fontsize=16, color=S.NAVY, fontweight="bold")
    f.text(0.84, 0.78, "Voting", ha="center", fontsize=22, fontweight="bold", color=S.NAVY)
    f.text(0.84, 0.1, f"known members vote;\n{V['f']} faulty of {V['n']} is survived", ha="center", fontsize=16, color=S.NAVY)
    f.text(0.05, 0.06, "Example numbers", fontsize=14, color=S.GREY, va="bottom")
    save(f, "1-02-consensus.png")

# ============================== Lecture 3 ==============================
def hexline(f, x, y, h, cols=None, fs=19):
    """64 hex letters as two rows of 32, optional colour per letter."""
    for r in range(2):
        for c in range(32):
            k = r * 32 + c
            f.text(x + c * 0.0172, y - r * 0.055, h[k], fontsize=fs, family=MONO, color=(cols[k] if cols else S.NAVY),
                   fontweight="bold")

if want("1-03-hash-fingerprint"):
    A = N["avalanche"]
    f = fig("Any text in, always 64 letters out: a fingerprint of the data",
            "hash function SHA-256: input of any length → 256 bits, written as 64 hexadecimal letters (0–9, a–f)", 3)
    for j, (inp, h) in enumerate([("500", A["short"]), (A["a"], A["ha"]), (A["long_in"], A["long"])]):
        y = 0.72 - j * 0.2
        import textwrap
        f.text(0.04, y, textwrap.fill(f'"{inp}"', 30), fontsize=17 if len(inp) < 40 else 15, color=S.NAVY, fontweight="bold", va="center")
        f.text(0.04, y - (0.06 if len(inp) < 40 else 0.1), f"{len(inp)} characters in", fontsize=15, color=S.GREY, va="center")
        hexline(f, 0.4, y + 0.02, h, fs=18)
        arrow(f, 0.33, y - 0.02, 0.39, y - 0.02, lw=2.5, ms=18)
    f.text(0.04, 0.12, "Same input → same 64 letters, every time, on every computer.  You cannot run it backwards.",
           fontsize=17, color=S.NAVY, fontweight="bold")
    f.text(0.04, 0.075, "Real SHA-256 values from Python hashlib", fontsize=14, color=S.GREY)
    save(f, "1-03-hash-fingerprint.png")

if want("1-03-hash-avalanche"):
    A = N["avalanche"]
    f = fig(f"Change one letter (R → r): the fingerprint changes almost everywhere",
            "avalanche effect of SHA-256: a tiny input change flips about half of the 256 bits", 3)
    cols = [S.NAVY if a == b else S.RED for a, b in zip(A["ha"], A["hb"])]
    for j, (inp, h, cc) in enumerate([(A["a"], A["ha"], None), (A["b"], A["hb"], cols)]):
        y = 0.66 - j * 0.25
        f.text(0.04, y + 0.06, f'"{inp}"', fontsize=21, color=S.NAVY, fontweight="bold", family=MONO)
        if j == 1: f.text(0.04 + 0.0128 * 1, y + 0.06, "r", fontsize=21, color=S.RED, fontweight="bold", family=MONO, alpha=0)
        hexline(f, 0.4, y + 0.06, h, cc, fs=19)
    f.text(0.04, 0.2, f"Letters still the same: {A['same_ab']} of 64 (just chance).   Bits changed: {A['bits_ab']} of 256.",
           fontsize=21, color=S.NAVY, fontweight="bold")
    f.text(0.04, 0.14, f"500 → 5000 changes {A['bits_ac']} of 256 bits.  So any edit is caught.", fontsize=18, color=S.NAVY)
    legend(f, [(S.NAVY, "same letter"), (S.RED, "changed letter")], y=0.08, x=0.04, gap=0.2)
    save(f, "1-03-hash-avalanche.png")

if want("1-03-tamper"):
    T = N["tamper"]; e = T["block"]; assert e == 1
    f = fig("Edit ₹500 to ₹5000 and the chain breaks at once",
            "immutability: each block stores the previous block's hash, so an edit breaks every later link", 3)
    for k, b in enumerate(CH):
        x = 0.03 + k * 0.245; edited = k == e
        box(f, x, 0.4, 0.2, 0.36, "", fc="white", ec=S.RED if edited else S.NAVY, lw=4)
        f.text(x + 0.1, 0.715, f"Block {b['i']}", ha="center", fontsize=21, fontweight="bold", color=S.NAVY)
        f.text(x + 0.012, 0.655, "prev " + b["prev"][:6] + "…", fontsize=15, family=MONO, color=S.RED if k == e + 1 else S.NAVY)
        f.text(x + 0.012, 0.61, "root " + (T["root"] if edited else b["root"])[:6] + "…", fontsize=15, family=MONO,
               color=S.RED if edited else S.NAVY)
        tx = "Riya pays\nArif 5000\n+ 3 more" if edited else ("new coins\nto Riya 1000" if k == 0 else b["tx"])
        f.text(x + 0.012, 0.535, tx, fontsize=15, family=MONO, color=S.RED if edited else S.NAVY, va="center")
        h = T["hash"] if edited else b["hash"]
        box(f, x + 0.01, 0.415, 0.18, 0.055, "hash " + h[:6] + "…", fc=S.RED if edited else S.NAVY, fs=15, family=MONO)
        if k < 3:
            arrow(f, x + 0.2, 0.44, x + 0.245, 0.655, col=S.RED if k == e else S.NAVY, lw=3, ms=20)
    f.text(0.03, 0.33, f"New root, new hash {T['hash'][:6]}… (no 000). Block 2 still says prev {CH[2]['prev'][:6]}…  → mismatch.",
           fontsize=17, color=S.RED, fontweight="bold")
    f.text(0.03, 0.27, "Riya's signature was made for ₹500, so for ₹5000 the signature check fails.", fontsize=17, color=S.RED, fontweight="bold")
    f.text(0.03, 0.19, f"To hide it, the cheat must redo blocks 1, 2 and 3: {inr(T['redo_tries'])} tries, while others keep adding blocks.",
           fontsize=17, color=S.NAVY, fontweight="bold")
    f.text(0.03, 0.14, "Even after all that work, the signature check still says no.", fontsize=17, color=S.NAVY)
    legend(f, [(S.NAVY, "link holds"), (S.RED, "edited / broken")], y=0.075, x=0.03, gap=0.2)
    save(f, "1-03-tamper-chain.png")

if want("1-03-privacy"):
    AD = N["addresses"]
    f = fig("A public chain shows every payment, but not your name",
            "pseudonymous addresses (a code in place of a name) · public vs permissioned visibility", 3)
    box(f, 0.04, 0.17, 0.44, 0.6, "", fc=S.LIGHT)
    f.text(0.06, 0.71, "Public chain: what anyone sees", fontsize=21, fontweight="bold", color=S.NAVY)
    for j, (a, b, amt) in enumerate([("Riya", "Arif", 500), ("Arif", "Mina", 200)]):
        f.text(0.06, 0.6 - j * 0.1, f"{AD[a]} → {AD[b]}  {amt}", fontsize=19, family=MONO, color=S.NAVY, fontweight="bold")
    f.text(0.06, 0.37, "No names. But the same code\nrepeats: link it once to a person\n(say, a shop's KYC) and all\ntheir payments show.",
           fontsize=17, color=S.RED, va="center")
    box(f, 0.52, 0.17, 0.44, 0.6, "", fc=S.LIGHT)
    f.text(0.54, 0.71, "Permissioned chain", fontsize=21, fontweight="bold", color=S.NAVY)
    box(f, 0.55, 0.5, 0.18, 0.12, "member\nsees", fc=S.NAVY, fs=18)
    box(f, 0.76, 0.5, 0.18, 0.12, "outsider\nsees nothing", fc="white", tc=S.RED, ec=S.RED, fs=17, ls="--")
    f.text(0.54, 0.33, "Only approved members read\nthe records. Privacy by\nmembership, not by code.",
           fontsize=17, color=S.NAVY, va="center")
    f.text(0.04, 0.085, "Addresses: the demo addresses of the Lecture 2 animation (first 10 letters of SHA-256 of each demo public key)", fontsize=14, color=S.GREY)
    save(f, "1-03-privacy.png")

if want("1-03-keys"):
    f = fig("Who holds the key owns the coins; lose the key, lose the coins",
            "private key (a secret number that signs payments) · self-custody · no 'forgot password' button", 3)
    box(f, 0.05, 0.45, 0.2, 0.18, "private key\n(secret)", fc=S.NAVY, fs=21)
    arrow(f, 0.26, 0.54, 0.36, 0.54, col=S.NAVY)
    box(f, 0.37, 0.45, 0.2, 0.18, "signs\n'pay Arif 500'", fc=S.NAVY_T, tc=S.NAVY, fs=20)
    arrow(f, 0.58, 0.54, 0.68, 0.54, col=S.NAVY)
    box(f, 0.69, 0.45, 0.26, 0.18, "network accepts:\nonly the key\ncan move the coins", fc=S.NAVY, fs=18)
    box(f, 0.05, 0.16, 0.9, 0.18, "", fc=S.LIGHT)
    f.text(0.07, 0.28, "Lose the key: coins frozen forever.   Leak the key: coins can be taken.", fontsize=22, fontweight="bold", color=S.RED)
    f.text(0.07, 0.2, "Design answer: key backups, shared custody, or a custodian (then you trust someone again).", fontsize=16, color=S.NAVY)
    f.text(0.05, 0.75, "No bank to call, no branch to visit: the key is the ownership.", fontsize=19, color=S.NAVY, fontweight="bold")
    save(f, "1-03-keys.png")

if want("1-03-forget"):
    f = fig("A chain never forgets; the law says people may ask to be forgotten",
            "right to erasure (India's DPDP Act 2023, sec. 12) vs immutable records — design: keep data off the chain", 3)
    box(f, 0.05, 0.42, 0.25, 0.3, "Student's\nmark sheet\n(name, marks)", fc=S.NAVY_T, tc=S.NAVY, fs=20)
    f.text(0.175, 0.37, "kept on the college server:\ncan be corrected or erased", ha="center", va="top", fontsize=16, color=S.NAVY)
    arrow(f, 0.31, 0.57, 0.42, 0.57, col=S.NAVY)
    f.text(0.365, 0.6, "SHA-256", ha="center", fontsize=15, color=S.GREY)
    box(f, 0.43, 0.42, 0.24, 0.3, "only its hash\n(64 letters)\non the chain", fc=S.NAVY, fs=20)
    f.text(0.55, 0.37, "proves the sheet is unchanged;\nshows no personal data", ha="center", va="top", fontsize=16, color=S.NAVY)
    box(f, 0.72, 0.42, 0.24, 0.3, "Never:\nnames or marks\nwritten on the chain", fc="white", tc=S.RED, ec=S.RED, fs=19, ls="--")
    f.text(0.84, 0.37, "cannot be erased later", ha="center", va="top", fontsize=16, color=S.RED)
    f.text(0.05, 0.12, "Erase the sheet → the hash on the chain points to nothing and reveals nothing.", fontsize=18, color=S.NAVY, fontweight="bold")
    f.text(0.05, 0.075, "Example design: one chain shared by several colleges' mark-sheet offices", fontsize=14, color=S.GREY)
    save(f, "1-03-forget-vs-immutable.png")

if want("1-03-pow-ladder"):
    LD = N["ladder"]
    f = fig("One more zero → about 16 times more tries",
            "proof-of-work difficulty: tries needed for block 1 when its hash must start with 1, 2, 3, 4 or 5 zeros", 3)
    ax = f.add_axes((0.1, 0.16, 0.55, 0.6))
    z = [l["zeros"] for l in LD]; t = [l["tries"] for l in LD]
    ax.bar(z, t, color=[S.RED if k == 3 else S.NAVY for k in z], width=0.6, label="tries (real, this block)")
    ax.plot(z, [l["expected"] for l in LD], "o--", color=AMBER, lw=3, ms=10, label="16 × 16 × … (on average)")
    ax.set_yscale("log"); ax.set_ylim(1, 1e7); ax.set_xticks(z); ax.set_xlabel("leading zeros required", fontsize=16)
    ax.set_ylabel("tries (log scale)", fontsize=16); ax.tick_params(labelsize=15); ax.legend(fontsize=15, frameon=False, loc="upper left")
    for k, v, e in zip(z, t, [l["expected"] for l in LD]): ax.text(k + 0.33, v * 1.25, inr(v), ha="center", fontsize=15, color=S.NAVY, fontweight="bold")
    f.text(0.7, 0.68, "Try it yourself:", fontsize=21, fontweight="bold", color=S.NAVY)
    f.text(0.7, 0.62, "1-03-proof-of-work-\ninteractive.html", fontsize=17, family=MONO, color=S.RED, va="top")
    f.text(0.7, 0.5, "slider: number of zeros\nbox: the block text\nbutton: mine (counts tries)", fontsize=17, color=S.NAVY, va="top")
    f.text(0.7, 0.345, f"3 zeros = our toy chain:\nblock 1, nonce {LD[2]['nonce']}", fontsize=17, color=S.RED, va="top", fontweight="bold")
    if LD[3]["tries"] == LD[2]["tries"]:
        f.text(0.7, 0.235, f"Lucky: that hash already\nstarts {LD[2]['hash'][:4]}, so 4 zeros\nneeded no extra tries.",
               fontsize=15, color=S.NAVY, va="top")
    save(f, "1-03-pow-ladder.png")

# ============================== Lecture 4 ==============================
FRAME = [("1\nWho must join?", "partners will not\nshare one system", "start with one shared\npain; set rules together"),
         ("2\nConnect old books", "paper, Tally, Excel:\nlegacy systems", "connect, do not replace;\none format for data"),
         ("3\nCheck data at entry", "garbage in, locked\nforever", "check at source: count,\nphoto, second sign-off"),
         ("4\nPilot, then scale", "cost, speed, skills", "small pilot, measure,\ntrain people, then grow")]

if want("1-04-framework"):
    f = fig("Four questions before any business goes on a chain",
            "business application framework: integration and implementation challenges → solutions", 4)
    w, gap = 0.21, 0.03
    for i, (h, ch, so) in enumerate(FRAME):
        x = 0.04 + i * (w + gap)
        box(f, x, 0.58, w, 0.17, h, fc=S.NAVY, fs=18)
        if i < 3: arrow(f, x + w, 0.67, x + w + gap, 0.67, lw=3, ms=20)
        box(f, x, 0.36, w, 0.18, "", fc="white", ec=S.RED, lw=2.5)
        f.text(x + 0.012, 0.515, "challenge", fontsize=15, color=S.RED, fontweight="bold", va="top")
        f.text(x + w / 2, 0.42, ch, ha="center", va="center", fontsize=16, color=S.NAVY)
        box(f, x, 0.13, w, 0.18, "", fc=S.LIGHT)
        f.text(x + 0.012, 0.285, "solution", fontsize=15, color=S.NAVY, fontweight="bold", va="top")
        f.text(x + w / 2, 0.19, so, ha="center", va="center", fontsize=16, color=S.NAVY)
    legend(f, [(S.RED, "challenge"), (S.NAVY, "solution")], y=0.075, x=0.04, gap=0.15)
    save(f, "1-04-framework.png")

if want("1-04-ganga"):
    G = N["ganga"]
    f = fig(f"Example business: {G['weavers']} weavers, one co-op, one exporter, shops abroad",
            "Ganga Jute Co-op (a made-up example): who must share one record, and the books they keep today", 4)
    box(f, 0.04, 0.42, 0.17, 0.22, f"{G['weavers']} weavers\n(Hooghly)", fc=S.NAVY_T, tc=S.NAVY, fs=20)
    box(f, 0.28, 0.42, 0.17, 0.22, "Co-op", fc=S.NAVY, fs=22)
    box(f, 0.52, 0.42, 0.19, 0.22, "Exporter\n(Kolkata)", fc=S.NAVY, fs=21)
    box(f, 0.79, 0.55, 0.17, 0.1, "Shop A (abroad)", fc=S.NAVY_M, fs=17)
    box(f, 0.79, 0.41, 0.17, 0.1, "Shop B (abroad)", fc=S.NAVY_M, fs=17)
    arrow(f, 0.21, 0.53, 0.28, 0.53); arrow(f, 0.45, 0.53, 0.52, 0.53); arrow(f, 0.71, 0.55, 0.79, 0.6); arrow(f, 0.71, 0.5, 0.79, 0.46)
    for x, t in [(0.125, G["old_books"][0]), (0.365, G["old_books"][1]), (0.615, G["old_books"][2])]:
        f.text(x, 0.36, t, ha="center", va="top", fontsize=16, color=S.RED)
    f.text(0.875, 0.36, "want proof of origin\nand fair pay", ha="center", va="top", fontsize=16, color=S.NAVY)
    f.text(0.04, 0.74, f"One batch: {G['weavers']} × {G['bags_each']} bags = {G['bags_batch']} bags, "
                       f"{G['fields']} facts each = {inr(G['entries_batch'])} entries", fontsize=19, color=S.NAVY, fontweight="bold")
    f.text(0.04, 0.12, "Three different books today (red). The shops trust none of them.", fontsize=18, color=S.NAVY)
    save(f, "1-04-ganga-network.png")

if want("1-04-garbage"):
    G = N["ganga"]
    f = fig("The chain keeps a wrong number perfectly: garbage in, locked in",
            "data-entry (oracle) problem: a blockchain proves a record was not changed, not that it was true", 4)
    box(f, 0.05, 0.4, 0.25, 0.3, f"typed at the co-op\n'{G['typed']} bags'", fc=S.NAVY_T, tc=S.NAVY, fs=21)
    arrow(f, 0.31, 0.55, 0.39, 0.55, col=S.NAVY)
    box(f, 0.4, 0.4, 0.22, 0.3, "on the chain:\nhash matches\n✓ unchanged", fc=S.NAVY, fs=21)
    arrow(f, 0.63, 0.55, 0.71, 0.55, col=S.RED)
    box(f, 0.72, 0.4, 0.24, 0.3, f"in the truck:\n{G['counted']} bags", fc="white", tc=S.RED, ec=S.RED, fs=23)
    f.text(0.05, 0.25, f"The record is safe from editing, but it is wrong by {G['typed'] - G['counted']} bags.",
           fontsize=21, color=S.RED, fontweight="bold")
    f.text(0.05, 0.17, "Fix at entry: count twice, a photo of the batch, a second person signs before it goes on the chain.",
           fontsize=17, color=S.NAVY)
    f.text(0.05, 0.085, "Example numbers", fontsize=14, color=S.GREY)
    save(f, "1-04-garbage-in.png")

if want("1-04-summary"):
    f = fig("Unit I on one page: landscape → protocols → principles → framework",
            "Blockchain (GE 5B-05) Unit I summary · Lectures 1–4 · CO1", 4)
    parts = [("Landscape (L1)", f"2008 paper,\n2009 first block\nUSD {N['market']['low']}–{N['market']['high']} bn\n(estimates differ)\nIndia: e₹, 30% tax"),
             ("Protocols (L2)", "public, private,\nconsortium\npay → check → block\n→ verify → link\nPoW, PoS, voting"),
             ("Principles (L3)", "security: hash\n+ chain\nprivacy: codes,\nmembers\nrights: key = owner"),
             ("Framework (L4)", "who must join?\nconnect old books\ncheck data at entry\npilot, then scale")]
    w, gap = 0.21, 0.03
    for i, (h, b) in enumerate(parts):
        x = 0.04 + i * (w + gap)
        box(f, x, 0.62, w, 0.12, h, fc=S.RED if i == 3 else S.NAVY, fs=20)
        box(f, x, 0.18, w, 0.4, b, fc=S.LIGHT, tc=S.NAVY, fs=16, bold=False)
        if i < 3: arrow(f, x + w, 0.68, x + w + gap, 0.68, lw=3, ms=20)
    f.text(0.04, 0.1, "One example ran through it all: Riya pays Arif ₹500 (block 1, nonce "
           f"{CH[1]['nonce']}, hash {CH[1]['hash'][:6]}…).", fontsize=17, color=S.NAVY)
    save(f, "1-04-unit-summary.png")
