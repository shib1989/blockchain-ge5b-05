"""make_u3_figs.py — every picture for Blockchain (GE 5B-05) Unit III (Lectures 9-12), 1920x1080 PNG.
Numbers come from u3_numbers.json (run u3_numbers.py first). Drawn with matplotlib only (no photos, no logos).
Run: python3 make_u3_figs.py            (writes into ../, i.e. 04_visuals/)
"""
import os, sys, json
sys.path.insert(0, "/mnt/project-files/course-materials/blockchain/shared")
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

S.setup()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u3_numbers.json")))
L9, L10, L11, L12 = N["L9"], N["L10"], N["L11"], N["L12"]
AMBER = "#D97706"
LEC = {"n": 9}   # lecture number for the footer; set by the run list at the bottom


def foot():
    return f"Blockchain (GE 5B-05) · Unit III · Lecture {LEC['n']} · SKF"


def rs(x):
    """Indian digit grouping: 1600000 -> 16,00,000"""
    s = str(int(x))
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ",".join(parts) + "," + tail


def canvas(hook, sub):
    fig = plt.figure(figsize=S.FIGSIZE)
    S.title(fig, hook, sub)
    S.footer(fig, foot())
    ax = fig.add_axes((0, 0, 1, 1)); ax.set_xlim(0, 128); ax.set_ylim(0, 72); ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc=S.LIGHT, tc=S.NAVY, fs=17, bold=False, ec=None, lw=0, r=1.2, ha="center", va="center", **k):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec or fc, lw=lw))
    if text:
        tx = x + w / 2 if ha == "center" else x + 1.2
        ax.text(tx, y + h / 2 if va == "center" else y + h - 1.2, text, ha=ha, va=va, fontsize=fs, color=tc,
                fontweight="bold" if bold else "normal", linespacing=1.3, **k)


def arrow(ax, x1, y1, x2, y2, col=S.NAVY, lw=3, ms=22, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, color=col, lw=lw, linestyle=ls))


def save(fig, name):
    S.save(fig, os.path.join(OUT, name)); print("wrote", name)


# ============================================================ Lecture 9
def three_ways():
    fig, ax = canvas("Three ways to get a blockchain: rent it, build on it, share it",
                     "service (blockchain as a service, BaaS) · platform · shared infrastructure")
    cols = [("Rent it", "SERVICE", "A cloud firm runs the\nnetwork for you.\nYou pay each month.",
             "Amazon Managed Blockchain\n(on sale since 30 Apr 2019)"),
            ("Build on it", "PLATFORM", "Write your app on a\nready chain.\nPublic or permissioned.",
             "Ethereum (public, 2015)\nHyperledger Fabric\n(permissioned)"),
            ("Share it", "INFRASTRUCTURE", "Rival firms run one\nnetwork together.\nEach pays a share.",
             "e.g. three exporters,\none tracking ledger\n(example)")]
    for i, (big, small, body, eg) in enumerate(cols):
        x = 4 + i * 41
        box(ax, x, 8, 38, 46, fc=S.LIGHT)
        box(ax, x + 2, 45, 34, 7, big, fc=S.RED if i == 0 else S.NAVY, tc="white", fs=24, bold=True)
        ax.text(x + 19, 42, small, ha="center", va="center", fontsize=15, color=S.GREY, fontweight="bold")
        ax.text(x + 19, 33, body, ha="center", va="center", fontsize=19, color=S.NAVY, linespacing=1.35)
        box(ax, x + 2, 10, 34, 13, eg, fc="white", tc=S.NAVY, fs=16, ec=S.NAVY_T, lw=1.5)
    save(fig, "3-09-three-ways.png")


def pipeline_vs_platform():
    fig, ax = canvas("A pipeline passes papers along; a platform shares one record",
                     "linear (pipeline) model vs platform (ecosystem) model · Ganga Jute Co-op, example business")
    ax.text(4, 55, "Pipeline: each keeps its own register", fontsize=20, color=S.RED, fontweight="bold")
    names = ["40 weavers", "Kolkata\nexporter", "Shop\nabroad", "Bank"]
    for i, n in enumerate(names):
        x = 6 + i * 30
        box(ax, x, 38, 20, 12, n, fc=S.NAVY_T, fs=18, bold=True)
        ax.text(x + 10, 35, "own paper copy", ha="center", fontsize=15, color=S.RED)
        if i < 3: arrow(ax, x + 21, 44, x + 29, 44, col=S.RED)
    ax.text(4, 30, "Platform: all write to one shared ledger", fontsize=20, color=S.NAVY, fontweight="bold")
    box(ax, 50, 9, 28, 14, "one shared\nledger", fc=S.NAVY, tc="white", fs=21, bold=True)
    for i, n in enumerate(["40 weavers", "Kolkata exporter", "Shop abroad", "Bank"]):
        x, y = [(6, 17), (6, 5), (100, 17), (100, 5)][i]
        box(ax, x, y, 24, 7, n, fc=S.NAVY_T, fs=17, bold=True)
        if x < 50: arrow(ax, x + 24.3, y + 3.5, 49.7, 16, col=S.NAVY, style="<|-|>")
        else: arrow(ax, 78.3, 16, x - 0.3, y + 3.5, col=S.NAVY, style="<|-|>")
    save(fig, "3-09-pipeline-vs-platform.png")


def ganga_cost():
    fig, ax0 = canvas(f"A shared record cuts the co-op's checking cost by ₹{rs(L9['saving_year'])} a year",
                      f"example numbers · {L9['weavers']} weavers, {L9['shipments_per_year']} shipments a year")
    ax = fig.add_axes((0.11, 0.17, 0.45, 0.6))
    vals = [L9["conv_year"], L9["plat_year"]]
    b = ax.bar(["Paper checks", "Shared ledger"], vals, color=[S.RED, S.NAVY], width=0.55)
    for r, v in zip(b, vals):
        ax.text(r.get_x() + r.get_width() / 2, v + 1500, "₹" + rs(v), ha="center", fontsize=20, fontweight="bold", color=S.NAVY)
    ax.set_ylabel("cost per year (₹)"); ax.set_ylim(0, 85000); ax.tick_params(labelsize=16)
    ax.set_yticks([0, 20000, 40000, 60000, 80000]); ax.set_yticklabels(["0", "20,000", "40,000", "60,000", "80,000"])
    t = [("Paper checks", f"{L9['weavers']} × ₹{L9['paper_cost_each']} × {L9['shipments_per_year']}", f"{L9['paper_days']} days to check"),
         ("Shared ledger", f"{L9['weavers']} × ₹{L9['entry_fee']} × {L9['shipments_per_year']} + 12 × ₹{rs(L9['baas_month'])}",
          f"{L9['plat_days']} day to check")]
    for i, (h, f, d) in enumerate(t):
        y = 50 - i * 20
        ax0.text(82, y, h, fontsize=20, fontweight="bold", color=S.RED if i == 0 else S.NAVY)
        ax0.text(82, y - 5, f, fontsize=17, color=S.NAVY, family="DejaVu Sans Mono")
        ax0.text(82, y - 10, d, fontsize=17, color=S.GREY)
    save(fig, "3-09-ganga-cost.png")


def shared_cost():
    fig, ax0 = canvas(f"Three rival exporters share one network: ₹{rs(L9['shared_each'])} each, not ₹{rs(L9['own_system_year'])}",
                      "shared infrastructure among competitors (co-opetition) · example numbers, cost per year")
    ax = fig.add_axes((0.11, 0.12, 0.83, 0.62))
    labels = ["Exporter 1", "Exporter 2", "Exporter 3"]
    import numpy as np
    x = np.arange(3)
    ax.bar(x - 0.2, [L9["own_system_year"]] * 3, 0.38, color=S.RED, label="each runs its own system")
    ax.bar(x + 0.2, [L9["shared_each"]] * 3, 0.38, color=S.NAVY, label="one shared network, cost split 3 ways")
    for i in range(3):
        ax.text(i - 0.2, L9["own_system_year"] + 2000, "₹" + rs(L9["own_system_year"]), ha="center", fontsize=17, color=S.RED, fontweight="bold")
        ax.text(i + 0.2, L9["shared_each"] + 2000, "₹" + rs(L9["shared_each"]), ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=17); ax.set_ylim(0, 110000)
    ax.set_yticks([0, 30000, 60000, 90000]); ax.set_yticklabels(["0", "30,000", "60,000", "90,000"]); ax.set_ylabel("₹ per year")
    ax.legend(fontsize=16, frameon=False, loc="upper right", ncol=2, bbox_to_anchor=(1.0, 1.08))
    save(fig, "3-09-shared-cost.png")


def breakeven():
    import numpy as np
    fig, ax0 = canvas(f"Below about {round(L9['breakeven_shipments'])} shipments a year, paper checks stay cheaper",
                      "break-even point (where two cost lines cross) · example numbers")
    ax = fig.add_axes((0.1, 0.17, 0.6, 0.6))
    s = np.arange(0, 13)
    conv = s * L9["conv_per_shipment"]; plat = 12 * L9["baas_month"] + s * L9["plat_per_shipment"]
    ax.plot(s, conv, color=S.RED, lw=4, label="paper checks")
    ax.plot(s, plat, color=S.NAVY, lw=4, label="shared ledger")
    be = L9["breakeven_shipments"]
    ax.axvline(be, color=S.GREY, ls="--", lw=2)
    ax.text(be + 0.2, 64000, f"cross at {be} shipments", fontsize=17, color=S.GREY)
    ax.set_xlabel("shipments per year"); ax.set_ylabel("cost per year (₹)"); ax.set_xlim(0, 12); ax.set_ylim(0, 76000)
    ax.set_yticks([0, 20000, 40000, 60000]); ax.set_yticklabels(["0", "20,000", "40,000", "60,000"]); ax.tick_params(labelsize=15)
    ax.legend(fontsize=17, frameon=False, loc="upper left")
    ax0.text(95, 50, "Paper:", fontsize=19, color=S.RED, fontweight="bold")
    ax0.text(95, 45, f"₹{rs(L9['conv_per_shipment'])} × shipments", fontsize=17, color=S.NAVY)
    ax0.text(95, 36, "Ledger:", fontsize=19, color=S.NAVY, fontweight="bold")
    ax0.text(95, 31, f"₹{rs(12 * L9['baas_month'])} rent", fontsize=17, color=S.NAVY)
    ax0.text(95, 27, f"+ ₹{L9['plat_per_shipment']} × shipments", fontsize=17, color=S.NAVY)
    ax0.text(95, 9, "Few shipments:\nthe fixed rent\nis not worth it.", fontsize=17, color=S.GREY, linespacing=1.3)
    save(fig, "3-09-breakeven.png")


def when_it_beats():
    fig, ax0 = canvas("Blockchain wins only when many parties share a record and trust is low",
                      "conditions where a distributed model beats a conventional one")
    ax = fig.add_axes((0.1, 0.17, 0.55, 0.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.fill_between([5, 10], 5, 10, color=S.NAVY_T)
    ax.axvline(5, color=S.GREY, lw=1.5); ax.axhline(5, color=S.GREY, lw=1.5)
    ax.set_xticks([2.5, 7.5]); ax.set_xticklabels(["few", "many"], fontsize=17)
    ax.set_yticks([2.5, 7.5]); ax.set_yticklabels(["high", "low"], fontsize=17)
    ax.set_xlabel("parties who write to the record"); ax.set_ylabel("trust between them")
    ax.text(7.5, 9.3, "blockchain can win", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.text(2.5, 9.3, "normal database", ha="center", fontsize=17, color=S.GREY, fontweight="bold")
    ax.text(5, 4.4, "normal database is enough", ha="center", fontsize=17, color=S.GREY, fontweight="bold", bbox=dict(fc="white", ec="none", pad=2))
    pts = [(7.8, 7.6, "Jute origin\n(40 weavers + buyers)", S.NAVY), (3.7, 1.7, "One shop's\nbilling", S.RED),
           (1.6, 3.1, "SKF certificates\n(one trusted issuer)", S.RED), (7.5, 2.8, "One firm's\nbranches", S.RED)
           , (2.5, 7.4, "Two firms,\none paper deal", S.RED)]
    for x, y, t, c in pts:
        ax.scatter([x], [y], s=260, color=c, zorder=3)
        ax.text(x, y - 0.55, t, ha="center", va="top", fontsize=15, color=c)
    for i, line in enumerate(["Also needed:", "• rules that can be written", "  as if-then", "• partners willing to join",
                              "• enough volume to pay", "  the fixed cost"]):
        ax0.text(92, 52 - i * 5.2, line, fontsize=18 if i else 20, color=S.NAVY, fontweight="bold" if i == 0 else "normal")
    save(fig, "3-09-when-it-beats.png")


# ============================================================ Lecture 10
def token_types():
    fig, ax = canvas("A token is a digital coupon: what it lets you do decides its type",
                     "payment token · utility token · security (asset) token — FINMA, Switzerland, 16 Feb 2018")
    items = [("Pay with it", "PAYMENT TOKEN", "Works like money.\nNo other right.", "e.g. bitcoin, ether"),
             ("Use a service", "UTILITY TOKEN", "A ticket to use an\napp or platform.", "e.g. platform credits"),
             ("Own a share", "SECURITY (ASSET) TOKEN", "A claim on profit,\ninterest or assets.", "share and bond laws\napply")]
    for i, (big, small, body, eg) in enumerate(items):
        x = 4 + i * 41
        box(ax, x, 8, 38, 46, fc=S.LIGHT)
        box(ax, x + 2, 45, 34, 7, big, fc=S.RED if i == 2 else S.NAVY, tc="white", fs=24, bold=True)
        ax.text(x + 19, 41.5, small, ha="center", va="center", fontsize=15, color=S.GREY, fontweight="bold")
        ax.text(x + 19, 31, body, ha="center", va="center", fontsize=21, color=S.NAVY, linespacing=1.35)
        box(ax, x + 2, 10, 34, 12, eg, fc="white", tc=S.NAVY, fs=18, ec=S.NAVY_T, lw=1.5)
    save(fig, "3-10-token-types.png")


def ico_flow():
    fig, ax = canvas("An ICO sells new tokens before the product exists",
                     "ICO (initial coin offering): white paper → token contract → sale → exchange listing → product, or not")
    steps = [("1 Idea", "white paper\n(a plan on paper)"), ("2 Tokens", "a program\nmakes them"),
             ("3 Sale", "buyers send\nmoney online"), ("4 Listing", "tokens trade\non exchanges"), ("5 Build", "product ships\n... or not")]
    for i, (h, b) in enumerate(steps):
        x = 3 + i * 25
        box(ax, x, 30, 21, 20, fc=S.LIGHT)
        box(ax, x, 43, 21, 7, h, fc=S.RED if i == 4 else S.NAVY, tc="white", fs=21, bold=True)
        ax.text(x + 10.5, 36, b, ha="center", va="center", fontsize=17, color=S.NAVY, linespacing=1.3)
        if i < 4: arrow(ax, x + 21.3, 40, x + 24.7, 40)
    box(ax, 3, 8, 59, 15, "Ethereum 2014: sale → platform\nlaunched 30 July 2015", fc=S.NAVY_T, fs=19, bold=True)
    box(ax, 66, 8, 59, 15, "Many 2017 ICOs: money raised,\nno working product", fc=S.RED_T, tc=S.RED, fs=19, bold=True)
    save(fig, "3-10-ico-flow.png")


def ethereum_sale():
    fig, ax0 = canvas(f"Ethereum's 2014 sale gave early buyers more: {L10['eth_start']} ether per bitcoin, falling to {L10['eth_end']}",
                      f"crowd sale over {L10['eth_days']} days, ending 2 Sep 2014 · about 31,000 BTC raised (about USD 18 million then)")
    ax = fig.add_axes((0.1, 0.17, 0.58, 0.58))
    d = [c[0] for c in L10["curve"]]; v = [c[1] for c in L10["curve"]]
    ax.plot(d, v, color=S.NAVY, lw=5)
    ax.scatter([0, 42], [2000, 1337], s=160, color=[S.NAVY, S.RED], zorder=3)
    ax.text(15, 2035, f"day 1: {L10['eth_start']} ETH per BTC", fontsize=17, color=S.NAVY)
    ax.text(41, 1270, f"last day: {L10['eth_end']}", fontsize=17, color=S.RED, ha="right")
    ax.axvline(14, color=S.GREY, ls="--", lw=1.5); ax.text(14.5, 1500, "after day 14\nthe rate falls", fontsize=15, color=S.GREY)
    ax.set_xlim(0, 43); ax.set_ylim(1200, 2150); ax.set_xlabel("day of the sale"); ax.set_ylabel("ether per 1 bitcoin")
    ax.tick_params(labelsize=15)
    ax0.text(94, 52, "A late buyer paid", fontsize=19, color=S.NAVY)
    ax0.text(94, 44, f"{L10['late_premium_pct']}% more", fontsize=30, color=S.RED, fontweight="bold")
    ax0.text(94, 38.5, "per ether", fontsize=19, color=S.NAVY)
    ax0.text(94, 33, f"Buyers got {L10['buyers_share_pct']}%\nof the ether made;\n{L10['endow_share_pct']}% went to\ntwo endowment pools", fontsize=17, color=S.NAVY, linespacing=1.3, va="top")
    save(fig, "3-10-ethereum-sale.png")


def ey_2017():
    E = L10["ey"]
    fig, ax0 = canvas(f"One year on, {E['below_listing']}% of the top 2017 ICOs traded below their listing price",
                      f"EY study (October 2018) of the top {E['tracked']} ICOs of 2017, which raised 87% of all ICO money")
    ax = fig.add_axes((0.36, 0.17, 0.56, 0.56))
    rows = [("below their listing price", E["below_listing"], S.RED), ("lost almost all value", E["lost_all"], S.RED),
            ("had a prototype or\nworking product", E["working_product"], S.NAVY)]
    for i, (t, v, c) in enumerate(rows):
        y = 2 - i
        ax.barh(y, 100, color=S.LIGHT, height=0.55); ax.barh(y, v, color=c, height=0.55)
        ax.text(v + 1.5, y, f"{v}%", va="center", fontsize=24, fontweight="bold", color=c)
    ax.set_xlim(0, 100); ax.set_ylim(-0.6, 2.6)
    ax.set_yticks([2, 1, 0]); ax.set_yticklabels([r[0] for r in rows], fontsize=19)
    ax.set_xticks([]); [sp.set_visible(False) for sp in ax.spines.values()]; ax.tick_params(length=0)
    save(fig, "3-10-ey-2017.png")


def interactive_preview():
    c = L10["main"]
    fig, ax = canvas("The token-sale page: move three sliders, see what a buyer really owns",
                     "3-10-token-sale-interactive.html · opens in any browser, works offline · example numbers")
    sl = [("Price of one token", f"₹{c['price']}", 0.2), ("Tokens sold to buyers", rs(c["sold"]), 0.4),
          ("Founders keep (share of all tokens)", f"{c['founders_pct']}%", 0.2)]
    for i, (t, v, p) in enumerate(sl):
        y = 52 - i * 13
        ax.text(5, y + 3, t, fontsize=18, color=S.NAVY)
        ax.plot([5, 55], [y - 1, y - 1], color=S.LIGHT, lw=8, solid_capstyle="round")
        ax.plot([5, 5 + 50 * p], [y - 1, y - 1], color=S.NAVY, lw=8, solid_capstyle="round")
        ax.add_patch(Circle((5 + 50 * p, y - 1), 1.6, color=S.RED))
        ax.text(58, y - 1, v, fontsize=20, color=S.NAVY, fontweight="bold", va="center")
    outs = [("Money raised", "₹" + rs(c["raised"])), ("All tokens made", rs(c["supply"])),
            ("Founders' tokens", rs(c["founders_tokens"])), (f"A buyer with {rs(c['buyer_tokens'])} tokens", f"owns {c['buyer_pct']}%")]
    for i, (t, v) in enumerate(outs):
        y = 50 - i * 10
        box(ax, 76, y - 3, 48, 8.5, fc=S.NAVY_T if i else S.NAVY)
        ax.text(78, y + 1.2, t, fontsize=16, color="white" if i == 0 else S.NAVY, va="center")
        ax.text(122, y + 1.2, v, fontsize=20, color="white" if i == 0 else S.NAVY, va="center", ha="right", fontweight="bold")
    box(ax, 5, 6, 119, 7, "…and 0% of the co-op itself: a utility token is not a share",
        fc=S.RED_T, tc=S.RED, fs=19, bold=True)
    save(fig, "3-10-token-sale-interactive-preview.png")


# ============================================================ Lecture 11
def vending():
    fig, ax = canvas("A smart contract is a vending machine for deals",
                     "smart contract (a program that holds and moves money by fixed rules) · Nick Szabo, 1994 (vending-machine essay 1997)")
    rows = [("Vending machine", ["₹20 in + press B4", "machine checks:\nenough money?", "cold drink out"], S.GREY),
            ("Smart contract", ["₹50,000 locked +\ndeal terms", "code checks:\nshipped?\nconfirmed?", "pay co-op\nor refund buyer"], S.NAVY)]
    for r, (name, steps, c) in enumerate(rows):
        y = 38 - r * 24
        ax.text(4, y + 8, name, fontsize=22, color=c, fontweight="bold", va="center")
        for i, s in enumerate(steps):
            x = 32 + i * 32
            box(ax, x, y, 26, 16, s, fc=S.NAVY if (r == 1 and i == 1) else S.LIGHT,
                tc="white" if (r == 1 and i == 1) else S.NAVY, fs=18, bold=(i == 1))
            if i < 2: arrow(ax, x + 26.3, y + 8, x + 31.7, y + 8)
    ax.text(64, 8, "No shopkeeper, no middleman: the rule runs by itself", ha="center", fontsize=19, color=S.RED, fontweight="bold")
    save(fig, "3-11-vending-machine.png")


def escrow_states():
    fig, ax = canvas("Every rupee ends with the co-op or back with the buyer",
                     "escrow (money held by a neutral holder) as a state machine · example: Kolkata buyer and Ganga Jute Co-op")
    st = [("AGREED", 4), ("LOCKED", 29), ("SHIPPED", 54), ("CONFIRMED", 79), ("PAID", 104)]
    y = 36
    for i, (s, x) in enumerate(st):
        box(ax, x, y, 21, 10, s, fc=S.NAVY, tc="white", fs=19, bold=True)
        if i < 4: arrow(ax, x + 21.3, y + 5, x + 24.7, y + 5)
    lab = [f"terms +\nfingerprint", f"₹{rs(L11['amount'])}\nmoves in", f"by day\n{L11['deadline_day']}", "buyer says\n'received'"]
    for i, t in enumerate(lab):
        ax.text(st[i][1] + 23, y + 13.5, t, ha="center", fontsize=15, color=S.GREY, linespacing=1.2)
    box(ax, 29, 10, 21, 10, "REFUNDED", fc="white", tc=S.RED, fs=19, bold=True, ec=S.RED, lw=2.5)
    arrow(ax, 39.5, y - 0.3, 39.5, 20.3, col=S.RED)
    ax.text(41.5, 27, f"nothing shipped by day {L11['deadline_day']}", fontsize=16, color=S.RED)
    ax.text(79, 18, f"Buyer: ₹{rs(L11['buyer_start'])} → ₹{rs(L11['buyer_start'] - L11['amount'])}\nCo-op: ₹0 → ₹{rs(L11['amount'])}",
            fontsize=17, color=S.NAVY, linespacing=1.4)
    save(fig, "3-11-escrow-states.png")


def p2p_pilots():
    U, D = L11["up"], L11["ddl"]
    fig, ax0 = canvas("Where this is used today: neighbours trade rooftop solar in Indian pilots",
                      "peer-to-peer (P2P) energy trading on Power Ledger software, with India Smart Grid Forum (ISGF)")
    ax = fig.add_axes((0.15, 0.16, 0.45, 0.55))
    ax.barh([1, 0], [U["prosumers"], D["prosumers"]], color=S.NAVY, height=0.5, label="sellers (rooftop solar)")
    ax.barh([1, 0], [U["buyers"], D["consumers"]], left=[U["prosumers"], D["prosumers"]], color=S.NAVY_T, height=0.5, label="buyers")
    ax.set_yticks([1, 0]); ax.set_yticklabels(["Lucknow\n(UPPCL)", "Delhi\n(Tata Power-DDL)"], fontsize=17)
    ax.text(U["total"] + 2, 1, f"{U['total']} = {U['prosumers']} + {U['buyers']}", va="center", fontsize=18, color=S.NAVY, fontweight="bold")
    ax.text(D["buildings"] + 2, 0, f"{D['buildings']} = {D['prosumers']} + {D['consumers']}", va="center", fontsize=18, color=S.NAVY, fontweight="bold")
    ax.set_xlim(0, 185); ax.set_xlabel("participants"); ax.legend(fontsize=15, frameon=False, loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2)
    ax.tick_params(labelsize=15)
    ax0.text(87, 50, "Lucknow: 22 Dec 2020", fontsize=18, color=S.NAVY, fontweight="bold")
    ax0.text(87, 45.5, "first 3 months: practice\ntrading, no real money", fontsize=16, color=S.GREY, va="top", linespacing=1.25)
    ax0.text(87, 32, "Delhi: 9 Mar 2021", fontsize=18, color=S.NAVY, fontweight="bold")
    ax0.text(87, 27.5, "live trading, trial\nuntil June 2021", fontsize=16, color=S.GREY, va="top", linespacing=1.25)
    ax0.text(87, 14, "Both: pilots, results\nsent to the regulator", fontsize=16, color=S.RED, va="top", linespacing=1.25)
    save(fig, "3-11-p2p-pilots.png")


def p2p_trade():
    k = L11
    fig, ax = canvas(f"One P2P trade: the neighbour saves ₹{k['buyer_saves']}, the roof owner earns ₹{k['seller_extra']} more",
                     "example numbers (made-up tariffs) · the contract matches, measures and settles each trade")
    box(ax, 4, 30, 26, 18, f"Roof owner\nsells {k['kwh']} kWh", fc=S.NAVY_T, fs=20, bold=True)
    box(ax, 51, 30, 26, 18, "contract:\nmatch · meter ·\npay", fc=S.NAVY, tc="white", fs=20, bold=True)
    box(ax, 98, 30, 26, 18, f"Neighbour\nbuys {k['kwh']} kWh", fc=S.NAVY_T, fs=20, bold=True)
    arrow(ax, 30.3, 39, 50.7, 39); arrow(ax, 77.3, 39, 97.7, 39)
    ax.text(40.5, 41, f"₹{k['p2p_price']}/kWh", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    rows = [(f"Neighbour: grid ₹{k['grid_buy']} − P2P ₹{k['p2p_price']} = ₹{k['grid_buy'] - k['p2p_price']} × {k['kwh']} kWh = ₹{k['buyer_saves']} saved", S.NAVY),
            (f"Roof owner: P2P ₹{k['p2p_price']} − grid buy-back ₹{k['grid_export']} = ₹{k['p2p_price'] - k['grid_export']} × {k['kwh']} kWh = ₹{k['seller_extra']} more", S.NAVY)]
    for i, (t, c) in enumerate(rows):
        ax.text(6, 21 - i * 7, t, fontsize=18, color=c, family="DejaVu Sans Mono")
    save(fig, "3-11-p2p-trade.png")


def dao():
    D = L11["dao"]
    fig, ax0 = canvas(f"The DAO raised {D['raised_eth_m']} million ether; a code bug let {D['drained_eth_m']} million drain away",
                      f"The DAO (an investment fund run by a smart contract), 2016 · about USD {D['raised_usd_m']} million · SEC report, 25 July 2017")
    ax = fig.add_axes((0.07, 0.15, 0.4, 0.6))
    ax.pie([D["drained_eth_m"], D["raised_eth_m"] - D["drained_eth_m"]], colors=[S.RED, S.NAVY], startangle=90, counterclock=False,
           wedgeprops=dict(width=0.42, edgecolor="white", linewidth=3))
    ax.text(0, 0.08, f"{D['raised_eth_m']}M", ha="center", fontsize=30, fontweight="bold", color=S.NAVY)
    ax.text(0, -0.2, "ether raised", ha="center", fontsize=16, color=S.GREY)
    ax0.text(10, 9, f"red: {D['drained_eth_m']}M drained ({D['share']})", fontsize=18, color=S.RED, fontweight="bold")
    ev = [(D["attack"], "attacker starts draining"), (D["fork"], "Ethereum hard fork\n(chain rewound)"), (D["sec"], "SEC: DAO tokens\nwere securities")]
    for i, (d, t) in enumerate(ev):
        y = 50 - i * 15
        ax0.add_patch(Circle((72, y), 1.6, color=S.RED if i == 0 else S.NAVY))
        if i < 2: ax0.plot([72, 72], [y - 1.8, y - 13.2], color=S.GREY, lw=2)
        ax0.text(76, y + 1.2, d, fontsize=19, color=S.NAVY, fontweight="bold", va="center")
        ax0.text(76, y - 4.2, t, fontsize=16, color=S.GREY, va="center", linespacing=1.2)
    save(fig, "3-11-dao.png")


def tradelens():
    fig, ax = canvas("A shipping platform shut down because rivals did not join it",
                     "TradeLens (Maersk and IBM): ecosystem resource exchange for shipping data · Maersk press release, 29 Nov 2022")
    ax.plot([8, 120], [34, 34], color=S.GREY, lw=3)
    ev = [(14, "2018", "platform\nannounced", S.NAVY), (64, "29 Nov 2022", "closure\nannounced", S.RED), (112, "end Q1 2023", "platform\noffline", S.RED)]
    for x, d, t, c in ev:
        ax.add_patch(Circle((x, 34), 2.0, color=c))
        ax.text(x, 40, d, ha="center", fontsize=21, color=c, fontweight="bold")
        ax.text(x, 28, t, ha="center", va="top", fontsize=18, color=S.NAVY, linespacing=1.2)
    box(ax, 8, 6, 112, 10, "Reason given: “full global industry collaboration has not been achieved”",
        fc=S.RED_T, tc=S.RED, fs=20, bold=True)
    save(fig, "3-11-tradelens.png")


# ============================================================ Lecture 12
def case_map():
    fig, ax = canvas("Seven cases: what worked, what failed, and why",
                     "synthesis (pulling lessons together) · cases from Lectures 9–11")
    hdr = ["Case", "Outcome", "Main reason"]
    rows = [("Ethereum sale, 2014", "worked", "a real product was built (2015)"),
            ("Top ICOs of 2017", "mostly failed", "money raised before any product"),
            ("BitConnect, 2017–18", "fraud", "promised returns, no real business"),
            ("The DAO, 2016", "failed", "one code bug, no safe exit"),
            ("TradeLens, 2018–23", "closed", "rivals did not join"),
            ("Azure Blockchain Service", "closed", "the service you rent can close"),
            ("P2P solar pilots, 2020–21", "tested", "many small sellers, clear rule")]
    xs = [4, 46, 72]
    for j, h in enumerate(hdr):
        ax.text(xs[j], 56.5, h, fontsize=19, color=S.GREY, fontweight="bold", va="center")
    for i, (a, b, c) in enumerate(rows):
        y = 50 - i * 6.6
        good = b in ("worked", "tested")
        box(ax, 3, y - 2.9, 122, 5.8, fc=S.LIGHT if i % 2 == 0 else "white")
        ax.text(xs[0], y, a, fontsize=18, color=S.NAVY, fontweight="bold", va="center")
        ax.text(xs[1], y, b, fontsize=18, color=S.NAVY if good else S.RED, fontweight="bold", va="center")
        ax.text(xs[2], y, c, fontsize=18, color=S.NAVY, va="center")
    save(fig, "3-12-case-map.png")


SHORT = ["Many parties write\nto the record?", "No middle party\nthat all trust?", "Shared, tamper-evident\nrecord needed?",
         "Rules can be written\nas if-then?", "Partners will join\nand share the cost?", "Legal and token\nrights are clear?"]


def canvas_fig(filled):
    q = L12["questions"]
    ans = dict(zip(q, ["Yes: 40 weavers, exporter,\nshops write entries", "Yes: shops abroad do not\nknow the weavers",
                       "Yes: proof of origin and\nfair pay must hold", "Yes: pay when buyer confirms,\nelse refund",
                       "Yes: exporter + 2 shops\nagreed (example)", "Yes: escrow in rupees,\nno token sold"]))
    if filled:
        fig, ax = canvas("Filled canvas: the co-op should pilot escrow, not sell a token",
                         "innovation canvas for Ganga Jute Co-op · example business, example answers")
    else:
        fig, ax = canvas("One page, six questions: the blockchain innovation canvas",
                         "questions 1–3 are gates, as in Lecture 6's flow · then score = number of 'yes' answers")
    for i, qq in enumerate(q):
        r, c = divmod(i, 3)
        x, y = 4 + c * 41, 36 - r * 23
        gate = i < L12["gates"]
        box(ax, x, y, 38, 20, fc=S.LIGHT, ec=S.NAVY if gate else None, lw=2.5 if gate else 0)
        if gate:
            box(ax, x + 29, y + 1.2, 8, 3.6, "GATE", fc=S.NAVY, tc="white", fs=14, bold=True, r=0.6)
        ax.text(x + 1.5, y + 18, f"{i + 1}. {SHORT[i]}", fontsize=17, color=S.NAVY, fontweight="bold", va="top", linespacing=1.2)
        if filled:
            ax.text(x + 1.5, y + 9.5, ans[qq], fontsize=16, color=S.NAVY, va="top", linespacing=1.25)
        else:
            ax.plot([x + 2, x + 36], [y + 6, y + 6], color=S.GREY, lw=1, ls=":")
            ax.text(x + 2, y + 2.5, "yes / no, and why", fontsize=15, color=S.GREY)
    if filled:
        box(ax, 4, 5, 120, 6.5, f"Gates 1–3: all yes  ·  score {L12['scores']['Jute escrow + origin ledger']}/6 → {L12['verdicts']['Jute escrow + origin ledger']}",
            fc=S.NAVY, tc="white", fs=20, bold=True)
    else:
        box(ax, 4, 5, 120, 6.5, "Any 'no' on 1–3: normal database  ·  else 5–6 yes: pilot it  ·  3–4 yes: small test first",
            fc=S.NAVY, tc="white", fs=19, bold=True)
    save(fig, "3-12-canvas-ganga.png" if filled else "3-12-canvas.png")


def scores():
    fig, ax = canvas("Same canvas, three ideas: one passes the gates, two stop at gate 1",
                     "example answers · navy = yes, red = no · questions 1–3 are gates (Lecture 6's flow), then count the yes answers")
    ideas = list(L12["ideas"].keys())
    xs = [47 + j * 8 for j in range(6)]
    box(ax, xs[0] - 4, 11.5, 3 * 8, 44.5, fc=S.NAVY_T)
    ax.text(xs[1], 52.5, "gates", ha="center", fontsize=18, color=S.NAVY, fontweight="bold")
    ax.text(xs[4], 52.5, "more questions", ha="center", fontsize=18, color=S.GREY, fontweight="bold")
    for j in range(6):
        ax.text(xs[j], 47.5, f"Q{j + 1}", ha="center", fontsize=18, color=S.NAVY, fontweight="bold")
    for i, k in enumerate(ideas):
        y = 38.5 - i * 11.5
        ax.text(4, y, k, fontsize=19, color=S.NAVY, fontweight="bold", va="center")
        for j, v in enumerate(L12["ideas"][k]):
            ax.add_patch(Circle((xs[j], y), 2.3, color=S.NAVY if v else S.RED))
            ax.text(xs[j], y, "yes" if v else "no", ha="center", va="center", fontsize=13, color="white", fontweight="bold")
        ok = L12["gates_pass"][k]
        c = S.NAVY if ok else S.RED
        ax.text(93, y + 1.8, f"{L12['scores'][k]}/6 yes", fontsize=17, color=S.GREY, va="center")
        ax.text(93, y - 2.2, L12["verdicts"][k], fontsize=19, color=c, fontweight="bold", va="center")
    ax.text(64, 6.5, "One 'no' on Q1–Q3 means a normal database, whatever the other answers.",
            ha="center", fontsize=18, color=S.RED, fontweight="bold")
    save(fig, "3-12-scores.png")


def unit_summary():
    fig, ax = canvas("Unit III in one line: model → money → rules → your plan",
                     "Lectures 9–12 · Blockchain and radical business innovation (CO3)")
    items = [("L9", "Platforms", "rent, build on or\nshare a network"), ("L10", "Tokens & ICOs", "a token's right\ndecides its value"),
             ("L11", "Smart contracts", "code holds money;\nbugs cost money"), ("L12", "Your plan", "six questions →\npilot, test or no")]
    for i, (n, h, b) in enumerate(items):
        x = 4 + i * 31
        box(ax, x, 18, 27, 34, fc=S.LIGHT)
        ax.add_patch(Circle((x + 13.5, 46), 4, color=S.RED if i == 3 else S.NAVY))
        ax.text(x + 13.5, 46, n, ha="center", va="center", fontsize=20, color="white", fontweight="bold")
        ax.text(x + 13.5, 36, h, ha="center", va="center", fontsize=21, color=S.NAVY, fontweight="bold")
        ax.text(x + 13.5, 26, b, ha="center", va="center", fontsize=18, color=S.NAVY, linespacing=1.3)
        if i < 3: arrow(ax, x + 27.3, 35, x + 30.7, 35)
    ax.text(64, 9, "Next: Unit IV weighs the risks and the returns", ha="center", fontsize=19, color=S.RED, fontweight="bold")
    save(fig, "3-12-unit3-summary.png")


if __name__ == "__main__":
    RUN = {9: [three_ways, pipeline_vs_platform, ganga_cost, shared_cost, breakeven, when_it_beats],
           10: [token_types, ico_flow, ethereum_sale, ey_2017, interactive_preview],
           11: [vending, escrow_states, p2p_pilots, p2p_trade, dao, tradelens],
           12: [case_map, lambda: canvas_fig(False), lambda: canvas_fig(True), scores, unit_summary]}
    for lec, fns in RUN.items():
        LEC["n"] = lec
        for f in fns:
            f()
