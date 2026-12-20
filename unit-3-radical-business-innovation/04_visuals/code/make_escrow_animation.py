"""make_escrow_animation.py — Lecture 11 animation: one escrow smart contract between a Kolkata jute buyer and the
Ganga Jute Co-op (an example business), from agreement to pay-out, then the other ending (no shipment → refund).

One example all the way through: 500 bags × ₹100 = ₹50,000, buyer starts with ₹80,000, ship by day 10, shipped
day 3, confirmed day 6. The deal text gets a SHA-256 fingerprint (Python hashlib). Every number comes from
u3_numbers.json (u3_numbers.py runs the toy state machine) and is re-checked here.
Steps: agree, fingerprint, lock, ship, early grab rejected, confirm, pay out, no ship, deadline, refund; 5 s recap.
Follows his SOP for teaching animations (19 Dec 2026).

Usage (from 04_visuals/code): python3 make_escrow_animation.py numbers | check | contact | cover | storyboard | video
"""
import os, sys, json, hashlib
sys.path.insert(0, "/mnt/project-files/course-materials/blockchain/shared")
from anim_base import S, plt, Anim, ease, seg, OUT, MONO
from matplotlib.patches import FancyBboxPatch, Circle

HERE = os.path.dirname(os.path.abspath(__file__))
N = json.load(open(os.path.join(HERE, "u3_numbers.json")))
K = N["L11"]
AMT, START, DEAD = K["amount"], K["buyer_start"], K["deadline_day"]
SHIP, CONF = K["ship_day"], K["confirm_day"]
DEAL, HASH = K["deal"], K["deal_hash"]
BAD, BADHASH = K["deal_bad"], K["deal_bad_hash"]

# ---------- recompute and check every number on screen ----------
assert AMT == K["bags"] * K["bag_price"] == 50000 and START == 80000 and (SHIP, CONF, DEAD) == (3, 6, 10)
assert hashlib.sha256(DEAL.encode()).hexdigest()[:16] == HASH
assert hashlib.sha256(BAD.encode()).hexdigest()[:16] == BADHASH != HASH
OK = {k: (d, st, w) for k, d, st, w, _ in K["path_ok"]}
RF = {k: (d, st, w) for k, d, st, w, _ in K["path_refund"]}
assert OK["lock"][2] == {"buyer": 30000, "co-op": 0, "contract": 50000}
assert OK["pay"][2] == {"buyer": 30000, "co-op": 50000, "contract": 0}
assert RF["refund"][2] == {"buyer": 80000, "co-op": 0, "contract": 0} and RF["deadline"][0] == DEAD + 1


def rs(x):
    s = str(int(x))
    return s if len(s) <= 3 else (s[:-3] + "," + s[-3:] if len(s) <= 5 else s[:-5] + "," + s[-5:-3] + "," + s[-3:])


STATES = ["AGREED", "LOCKED", "SHIPPED", "CONFIRMED", "PAID", "REFUNDED"]
SCENES = [
    ("agree", 7, "Agree", "Buyer and co-op agree one deal", "terms of the contract: written once, read by both sides"),
    ("hash", 8, "Fingerprint", "The deal gets a fingerprint", "SHA-256 hash of the terms: change one digit and the fingerprint changes"),
    ("lock", 7, "Lock", f"The buyer's ₹{rs(AMT)} moves into the contract", "escrow (money held by a neutral holder): funds locked in the smart contract"),
    ("ship", 7, "Ship", f"Day {SHIP}: the co-op ships 500 bags", "event recorded on the ledger: state SHIPPED"),
    ("grab", 7, "Early grab", f"Day {SHIP + 1}: the co-op tries to take the money early", "rule check fails: no confirmation yet, so the payout is rejected"),
    ("confirm", 7, "Confirm", f"Day {CONF}: the buyer says the bags arrived", "event recorded, signed by the buyer: state CONFIRMED"),
    ("pay", 7, "Pay out", f"The contract pays the co-op ₹{rs(AMT)} by itself", "payout: contract balance goes to 0, nobody presses a button"),
    ("noship", 7, "No ship", "Other story: the co-op never ships", f"same start: ₹{rs(AMT)} LOCKED on day 1, days pass"),
    ("deadline", 7, "Deadline", f"Day {DEAD + 1}: the deadline (day {DEAD}) has passed", "time-out condition: day > 10 and state not SHIPPED"),
    ("refund", 7, "Refund", f"The buyer gets all ₹{rs(AMT)} back", f"refund: contract balance 0, buyer back to ₹{rs(START)}"),
    ("summary", 5, ": the whole chain", "Every rupee ends with the co-op or back with the buyer", "escrow smart contract: the whole chain"),
]


def ax_of(fig):
    a = fig.add_axes((0, 0, 1, 1)); a.set_xlim(0, 128); a.set_ylim(0, 72); a.axis("off"); return a


def rbox(a, x, y, w, h, fc, ec=None, lw=0):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec or fc, lw=lw))


WAL = {"buyer": (3, "Buyer (Kolkata)"), "contract": (48, "Smart contract"), "co-op": (93, "Ganga Jute Co-op")}


def wallets(a, w, hot=None, y=31):
    for k, (x, name) in WAL.items():
        con = k == "contract"
        rbox(a, x, y, 32, 17, S.NAVY if con else S.LIGHT, ec=S.RED if k == hot else None, lw=4 if k == hot else 0)
        a.text(x + 16, y + 12.5, name, ha="center", va="center", fontsize=19, color="white" if con else S.NAVY, fontweight="bold")
        a.text(x + 16, y + 5, "₹" + rs(w[k]), ha="center", va="center", fontsize=30, color="white" if con else S.NAVY, fontweight="bold")


def coin(a, src, dst, p, y=39.5):
    if p <= 0 or p >= 1: return
    x0 = WAL[src][0] + 16; x1 = WAL[dst][0] + 16
    x = x0 + (x1 - x0) * ease(p)
    a.add_patch(Circle((x, y), 3.2, color=S.RED, zorder=5))
    a.text(x, y, "₹", ha="center", va="center", fontsize=20, color="white", fontweight="bold", zorder=6)


def states(a, cur, done=(), y=20):
    for i, s in enumerate(STATES):
        x = 3 + i * 20.5
        on, past = s == cur, s in done
        rbox(a, x, y, 19, 6, S.RED if on else (S.NAVY if past else S.LIGHT))
        a.text(x + 9.5, y + 3, s, ha="center", va="center", fontsize=15, color="white" if (on or past) else S.GREY, fontweight="bold")
    a.text(3, y + 8, "state:", fontsize=15, color=S.GREY)


def days(a, day, y=8):
    x0, x1 = 6, 122
    a.plot([x0, x1], [y, y], color=S.GREY, lw=2)
    for d in range(0, 12):
        x = x0 + (x1 - x0) * d / 11
        a.plot([x, x], [y - 0.8, y + 0.8], color=S.GREY, lw=2)
        a.text(x, y - 3.2, str(d), ha="center", fontsize=15, color=S.RED if d == DEAD else S.NAVY, fontweight="bold" if d == DEAD else "normal")
    xd = x0 + (x1 - x0) * DEAD / 11
    a.text(xd, y + 2.3, "deadline", ha="center", fontsize=15, color=S.RED)
    if day is not None:
        x = x0 + (x1 - x0) * day / 11
        a.add_patch(Circle((x, y), 1.4, color=S.RED, zorder=4))
    a.text(0.8, y - 3.2, "day", fontsize=15, color=S.GREY)


def deal_card(a, y=30, h=19, text=DEAL):
    rbox(a, 8, y, 112, h, S.LIGHT)
    a.text(12, y + h - 4, "The deal (both sides read the same text):", fontsize=17, color=S.GREY)
    a.text(12, y + h - 10.5, text, fontsize=19, color=S.NAVY, family=MONO, fontweight="bold")


# ---------- one draw function per step ----------
def d_agree(fig, p):
    a = ax_of(fig)
    deal_card(a, 33, 18)
    items = [f"{K['bags']} bags × ₹{K['bag_price']} = ₹{rs(AMT)}", f"ship by day {DEAD}", "buyer confirms on arrival"]
    for i, t in enumerate(items):
        if p > 0.15 + 0.15 * i:
            rbox(a, 8 + i * 38, 22, 36, 8, S.NAVY_T)
            a.text(26 + i * 38, 26, t, ha="center", va="center", fontsize=19, color=S.NAVY, fontweight="bold")
    states(a, "AGREED", y=11)


def d_hash(fig, p):
    a = ax_of(fig)
    deal_card(a, 39, 13)
    if p > 0.12:
        a.text(12, 33, "SHA-256 fingerprint:", fontsize=19, color=S.GREY)
        a.text(48, 33, HASH, fontsize=26, color=S.NAVY, family=MONO, fontweight="bold")
    if p > 0.4:
        rbox(a, 8, 13, 112, 15, S.RED_T if hasattr(S, "RED_T") else S.LIGHT)
        a.text(12, 23, "Change ₹50000 to ₹5000:", fontsize=18, color=S.RED, fontweight="bold")
        a.text(48, 23, "…Rs 5000 for 500 bags…", fontsize=18, color=S.RED, family=MONO)
        a.text(12, 16, "new fingerprint:", fontsize=19, color=S.GREY)
        a.text(48, 16, BADHASH, fontsize=26, color=S.RED, family=MONO, fontweight="bold")
    if p > 0.6:
        a.text(64, 6, "Nobody can quietly change the deal later.", ha="center", fontsize=21, color=S.NAVY, fontweight="bold")


def d_lock(fig, p):
    a = ax_of(fig)
    w = dict(OK["agree"][2]) if p < 0.55 else OK["lock"][2]
    wallets(a, w, hot="contract" if p >= 0.55 else "buyer"); coin(a, "buyer", "contract", seg(p, 0.1, 0.55))
    states(a, "LOCKED" if p >= 0.55 else "AGREED", done=("AGREED",) if p >= 0.55 else ()); days(a, 1)


def d_ship(fig, p):
    a = ax_of(fig)
    wallets(a, OK["ship"][2])
    if p > 0.2:
        a.text(109, 50.5, "500 bags sent →", ha="center", fontsize=19, color=S.NAVY, fontweight="bold")
    states(a, "SHIPPED" if p > 0.3 else "LOCKED", done=("AGREED", "LOCKED") if p > 0.3 else ("AGREED",))
    days(a, 1 + (SHIP - 1) * ease(seg(p, 0, 0.3)))


def d_grab(fig, p):
    a = ax_of(fig)
    wallets(a, OK["grab"][2], hot="co-op")
    if p > 0.1:
        a.annotate("", xy=(80.5, 38), xytext=(92.5, 38), arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=3, mutation_scale=25))
        a.text(86.5, 41.5, "pay me\nnow", ha="center", fontsize=15, color=S.RED, linespacing=1.1)
    if p > 0.35:
        a.text(64, 50.5, "✗  REJECTED: buyer has not confirmed", ha="center", fontsize=22, color=S.RED, fontweight="bold")
    states(a, "SHIPPED", done=("AGREED", "LOCKED")); days(a, SHIP + 1)


def d_confirm(fig, p):
    a = ax_of(fig)
    wallets(a, OK["confirm"][2], hot="buyer")
    if p > 0.2:
        a.text(19, 50.5, "“bags arrived” ✓", ha="center", fontsize=20, color=S.NAVY, fontweight="bold")
    on = p > 0.3
    states(a, "CONFIRMED" if on else "SHIPPED", done=("AGREED", "LOCKED", "SHIPPED") if on else ("AGREED", "LOCKED"))
    days(a, SHIP + 1 + (CONF - SHIP - 1) * ease(seg(p, 0, 0.3)))


def d_pay(fig, p):
    a = ax_of(fig)
    w = OK["confirm"][2] if p < 0.55 else OK["pay"][2]
    wallets(a, w, hot="co-op" if p >= 0.55 else "contract"); coin(a, "contract", "co-op", seg(p, 0.1, 0.55))
    on = p >= 0.55
    states(a, "PAID" if on else "CONFIRMED", done=("AGREED", "LOCKED", "SHIPPED", "CONFIRMED") if on else ("AGREED", "LOCKED", "SHIPPED"))
    days(a, CONF)


def d_noship(fig, p):
    a = ax_of(fig)
    wallets(a, RF["noship"][2])
    a.text(109, 50.5, "nothing shipped", ha="center", fontsize=19, color=S.RED, fontweight="bold")
    states(a, "LOCKED", done=("AGREED",)); days(a, 1 + (DEAD - 1) * ease(seg(p, 0.05, 0.65)))


def d_deadline(fig, p):
    a = ax_of(fig)
    wallets(a, RF["deadline"][2], hot="contract")
    if p > 0.3:
        a.text(64, 50.5, f"day {DEAD + 1} > day {DEAD} and not shipped → refund rule fires", ha="center", fontsize=21, color=S.RED, fontweight="bold")
    states(a, "LOCKED", done=("AGREED",)); days(a, DEAD + ease(seg(p, 0, 0.3)))


def d_refund(fig, p):
    a = ax_of(fig)
    w = RF["deadline"][2] if p < 0.55 else RF["refund"][2]
    wallets(a, w, hot="buyer" if p >= 0.55 else "contract"); coin(a, "contract", "buyer", seg(p, 0.1, 0.55))
    states(a, "REFUNDED" if p >= 0.55 else "LOCKED", done=("AGREED", "LOCKED") if p >= 0.55 else ("AGREED",)); days(a, DEAD + 1)


def d_summary(fig, p):
    a = ax_of(fig)
    chain = ["Agree", "Fingerprint", f"Lock ₹{rs(AMT)}", "Ship", "Confirm", "Pay co-op"]
    for i, t in enumerate(chain):
        x = 3 + i * 21
        rbox(a, x, 34, 18.5, 11, S.NAVY)
        a.text(x + 9.25, 39.5, t, ha="center", va="center", fontsize=18, color="white", fontweight="bold")
        if i < 5: a.annotate("", xy=(x + 20.8, 39.5), xytext=(x + 18.7, 39.5), arrowprops=dict(arrowstyle="-|>", color=S.NAVY, lw=2.5, mutation_scale=20))
    alt = ["no ship by day 10", "deadline passes", f"refund ₹{rs(AMT)}"]
    a.text(31, 26, "or, if nothing is shipped:", fontsize=19, color=S.GREY)
    for i, t in enumerate(alt):
        x = 31 + i * 32
        rbox(a, x, 12, 28, 10, "white", ec=S.RED, lw=2.5)
        a.text(x + 14, 17, t, ha="center", va="center", fontsize=17, color=S.RED, fontweight="bold")
        if i < 2: a.annotate("", xy=(x + 31.5, 17), xytext=(x + 28.3, 17), arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=2.5, mutation_scale=20))
    a.text(3, 6, f"Fingerprint {HASH} · buyer ₹{rs(START)} → ₹{rs(START - AMT)} (paid) or ₹{rs(START)} (refunded)",
           fontsize=16, color=S.NAVY, family=MONO)


DRAW = {"agree": d_agree, "hash": d_hash, "lock": d_lock, "ship": d_ship, "grab": d_grab, "confirm": d_confirm, "pay": d_pay,
        "noship": d_noship, "deadline": d_deadline, "refund": d_refund, "summary": d_summary}
A = Anim(SCENES, DRAW, "Blockchain (GE 5B-05) · Unit III · Lecture 11 · SKF", "3-11-smart-contract-escrow")


def numbers():
    L = ["3-11 smart-contract escrow animation: numbers on screen (recomputed by make_escrow_animation.py numbers)", "",
         f"Deal text: {DEAL}", f"SHA-256 (first 16 hex): {HASH}", f"Full SHA-256: {K['deal_hash_full']}",
         f"Changed deal: {BAD}", f"SHA-256 (first 16 hex): {BADHASH}", "",
         f"Order: {K['bags']} bags x Rs {K['bag_price']} = Rs {AMT}; buyer starts with Rs {START}; deadline day {DEAD}", "",
         "Path 1 (shipped and confirmed):"]
    L += [f"  {k:9s} day {d:2d}  {st:9s} {w}  ({n})" for k, d, st, w, n in K["path_ok"]]
    L += ["", "Path 2 (nothing shipped):"]
    L += [f"  {k:9s} day {d:2d}  {st:9s} {w}  ({n})" for k, d, st, w, n in K["path_refund"]]
    L += ["", "Check: total money is Rs 80000 at every step (never made or lost).",
          f"Length: {A.TOTAL} s, {len(A.STEPS)} steps + recap"]
    fn = os.path.join(OUT, "3-11-smart-contract-escrow-animation-numbers.txt")
    open(fn, "w").write("\n".join(L) + "\n"); print("\n".join(L)); print(fn)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "contact"
    keys = ["lock"] if mode == "cover" else ["hash", "lock", "grab", "pay", "deadline", "summary"]
    A.main(mode, keys, numbers)
