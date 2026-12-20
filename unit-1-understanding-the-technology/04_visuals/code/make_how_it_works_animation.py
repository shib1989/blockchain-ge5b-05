"""make_how_it_works_animation.py — Lecture 2 animation: how a blockchain works, from the genesis block on.

File prefix 1-02b-how-a-blockchain-works. Blockchain (GE 5B-05) · Unit I · Lecture 2 · ILO 1.4.
One toy chain all the way through (example names, example amounts): genesis block 0 gives Riya 1000 new coins;
Riya, Arif, Mina and Tapan sign four payments; miner A folds them into a Merkle root and mines block 1; the other
nodes check it (one fake block is rejected); a short fork is settled by the longest chain; the chain grows; a
tamper test breaks the root, the hash, the link and the signature.
Every number on screen comes from u1_numbers.json (part "how"), made by u1_numbers.py, the one source for Unit I
(1-02b replaced the old 1-02 video on 20 Dec 2026), and is recomputed and asserted here.
Follows his SOP for teaching animations (19 Dec 2026). Round 1 fixes (20 Dec 2026): 11 steps inside the SOP.
Round 2 (20 Dec 2026): his speed plan, 11 steps + recap = 113 s; holds checked on rendered frames.

Usage (from 04_visuals/code): python3 make_how_it_works_animation.py numbers | check | contact | cover | storyboard | video
"""
import os, sys, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/mnt/project-files/course-materials/blockchain/shared")
from anim_base import S, plt, Anim, ease, seg, OUT, MONO
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

N = json.load(open(os.path.join(HERE, "u1_numbers.json")))["how"]     # one source: u1_numbers.py
TARGET = N["target"]; G, B1, B1B, B2, B3 = N["genesis"], N["b1"], N["b1b"], N["b2"], N["b3"]
P = N["people"]; HD = N["hash_demo"]; SD = N["sign_demo"]; FK = N["fake"]; TM = N["tamper"]; SIGS = N["sigs"]
PREFIX = "1-02b-how-a-blockchain-works"


# ---------- recompute and check every number on screen ----------
def sha(t): return hashlib.sha256(t.encode()).hexdigest()
def header(b, nonce=None, root=None, prev=None):
    return (f"block {b['i']} | prev {prev or b['prev']} | time {b['time']} | root {root or b['root']} | "
            f"target {TARGET} | nonce {b['nonce'] if nonce is None else nonce}")
def merkle(txs):
    lv = [sha(t) for t in txs]; tree = [lv]
    while len(lv) > 1: lv = [sha(lv[k] + lv[k + 1]) for k in range(0, len(lv), 2)]; tree.append(lv)
    return lv[0], tree
def pub(p): return ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256K1(), bytes.fromhex(P[p]["public"]))
def ok(p, msg, sig):
    try: pub(p).verify(bytes.fromhex(sig), msg.encode(), ec.ECDSA(hashes.SHA256())); return True
    except InvalidSignature: return False

for b in (G, B1, B1B, B2, B3):
    assert merkle(b["txs"]) == (b["root"], b["tree"]) and sha(header(b)) == b["hash"] and b["hash"].startswith(TARGET)
assert G["prev"] == "0" * 64 and B1["prev"] == G["hash"] == B1B["prev"] and B2["prev"] == B1["hash"] and B3["prev"] == B2["hash"]
TRY = [sha(header(B1, n)) for n in range(B1["nonce"] + 1)]           # every nonce miner A tries for block 1
assert not any(h.startswith(TARGET) for h in TRY[:-1]) and TRY[-1] == B1["hash"] and B1["tries"] == len(TRY)
assert [t["hash"] for t in B1["first_tries"]] == TRY[:4]
assert sha(HD["a"]) == HD["ha"] and sha(HD["b"]) == HD["hb"] and HD["changed"] == sum(x != y for x, y in zip(HD["ha"], HD["hb"]))
assert ok("Riya", SD["msg"], SD["sig"]) and not ok("Riya", SD["changed_msg"], SD["sig"]) and not ok("Arif", SD["msg"], SD["sig"])
for tx, sg in SIGS.items(): assert ok(tx.split()[0], tx, sg)
for p in P: assert hashlib.sha256(bytes.fromhex(P[p]["public"])).hexdigest()[:10] == P[p]["address"]
assert not ok("Arif", FK["tx"], FK["sig"]) and FK["hash"].startswith(TARGET)
assert sha(header(B1, root=merkle(TM["txs"])[0])) == TM["hash"] and not TM["hash"].startswith(TARGET)
assert TM["root"] == merkle(TM["txs"])[0] and not ok("Riya", TM["txs"][0], SD["sig"])
assert TM["redo_total"] == sum(r["tries"] for r in TM["redo"]) and [r["i"] for r in TM["redo"]] == [1, 2, 3]
assert N["pool"] == B1["txs"] + B3["txs"] and len(B1["txs"]) == 4 and N["balances_after_b1"]["Riya"] == 550
assert set(B1B["txs"]) - set(B1["txs"]) == set(B3["txs"]) == {"Riya pays Mina 30"}
assert G["time"][:10] == B1["time"][:10] == B2["time"][:10] == B3["time"][:10] and G["time"] < B1["time"] < B2["time"] < B3["time"]
def confirmations(chain, b): return len(chain) - chain.index(b)      # the block itself counts as 1 (as in Bitcoin)
CONF_C = confirmations([G, B1, B2], B1); CONF_T = confirmations([G, B1, B2, B3], B1)
assert (CONF_C, CONF_T) == (2, 3)
AB = N["all_blocks"]                                                 # every block in full (his last check 1)
for x in AB:
    assert sha(x["header"]) == x["hash"] and merkle(x["txs"])[0] == x["root"] and x["hash"].startswith(TARGET) == (x["tries"] is not None)
assert [x["hash"] for x in AB[:5]] == [b["hash"] for b in (G, B1, B1B, B2, B3)] and AB[5]["hash"] == FK["hash"]
assert AB[6]["hash"] == TM["hash"] and [x["hash"] for x in AB[7:]] == [r["hash"] for r in TM["redo"]]
assert AB[8]["prev"] == AB[7]["hash"] and AB[9]["prev"] == AB[8]["hash"] and TM["redo_total"] == 16187


# ---------- drawing helpers (figure coordinates) ----------
def box(fig, x, y, w, h, text="", fc=S.NAVY, tc="white", fs=20, ec="none", lw=2, bold=True, mono=False, ls="-", alpha=1):
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012", transform=fig.transFigure,
                                      fc=fc, ec=ec, lw=lw, ls=ls, alpha=alpha))
    if text: fig.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc, alpha=alpha,
                      fontweight="bold" if bold else "normal", family=MONO if mono else None, linespacing=1.3)
def arrow(fig, x1, y1, x2, y2, col=S.RED, lw=4, ms=28, alpha=1, rad=0):
    fig.patches.append(FancyArrowPatch((x1, y1), (x2, y2), transform=fig.transFigure, arrowstyle="-|>",
                                       mutation_scale=ms, lw=lw, color=col, alpha=alpha,
                                       connectionstyle=f"arc3,rad={rad}"))
def line(fig, x1, y1, x2, y2, col=S.NAVY, lw=3, alpha=1):
    fig.add_artist(plt.Line2D([x1, x2], [y1, y2], color=col, lw=lw, alpha=alpha, transform=fig.transFigure))
def t(fig, x, y, s, fs=20, c=S.NAVY, b=False, mono=False, ha="left", va="center", alpha=1):
    fig.text(x, y, s, fontsize=fs, color=c, fontweight="bold" if b else "normal", family=MONO if mono else None,
             ha=ha, va=va, alpha=alpha, linespacing=1.3)
def sh(h, n=8): return h[:n] + "…"
def cw(fs): return fs * 150 / 72 * 0.60205 / 1920          # width of one DejaVu Sans Mono character (figure units)
def inr(n):
    """Indian digit grouping: 3 digits, then 2s (11,38,124)."""
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    while len(head) > 2: tail = head[-2:] + "," + tail; head = head[:-2]
    return (head + "," + tail) if head else tail
assert inr(4609) == "4,609" and inr(1138124) == "11,38,124"
def hm(b): return b["time"][-5:]                            # "10:00"
def npay(b): n = len(b["txs"]); return f"{n} payment" + ("s" if n > 1 else "")

def card(fig, x, y, w, h, title, rows, hsh, ec=S.NAVY, hfc=S.NAVY, alpha=1, fs=15, title_fs=19):
    """A block drawn like 1-02-block-anatomy.png: white card, title, mono rows, dark hash bar at the bottom.
    rows: list of (text, colour)."""
    box(fig, x, y, w, h, "", fc="white", ec=ec, lw=3.5, alpha=alpha)
    t(fig, x + w / 2, y + h - 0.035, title, title_fs, S.NAVY, True, ha="center", alpha=alpha)
    step = (h - 0.16) / max(len(rows), 1)
    for k, (s, c) in enumerate(rows):
        t(fig, x + 0.012, y + h - 0.09 - k * step, s, fs, c, mono=True, alpha=alpha)
    box(fig, x + 0.01, y + 0.012, w - 0.02, 0.055, "hash " + sh(hsh, 6), fc=hfc, fs=fs, mono=True, alpha=alpha)


# ---------- scenes ----------
def sc_genesis(fig, p):
    rows = [("previous\nhash", "0" * 12 + "… (64 zeros)", S.RED), ("time", G["time"], S.NAVY),
            ("payment", G["txs"][0], S.NAVY), ("nonce", str(G["nonce"]), S.NAVY)]
    box(fig, 0.05, 0.1, 0.44, 0.62, "", fc="white", ec=S.NAVY, lw=4)
    t(fig, 0.27, 0.675, "Block 0  (genesis)", 24, S.NAVY, True, ha="center")
    for k, (lab, val, c) in enumerate(rows):
        a = ease(seg(p, 0.05 + 0.1 * k, 0.2 + 0.1 * k)); y = 0.575 - k * 0.1
        t(fig, 0.065, y, lab, 16, S.GREY, alpha=a)
        box(fig, 0.155, y - 0.037, 0.32, 0.074, val, fc=S.LIGHT, tc=c, fs=16, mono=True, alpha=a)
    a = ease(seg(p, 0.5, 0.62))
    box(fig, 0.065, 0.13, 0.41, 0.08, "hash " + sh(G["hash"], 16), fc=S.NAVY, fs=18, mono=True, alpha=a)
    b = ease(seg(p, 0.15, 0.3)); c = ease(seg(p, 0.35, 0.5)); d = ease(seg(p, 0.6, 0.72))
    t(fig, 0.54, 0.64, "No block before it,\nso its pointer back is all zeros.", 21, S.NAVY, True, va="top", alpha=b)
    t(fig, 0.54, 0.47, "It gives the first coins:\nRiya gets 1000 new coins.", 20, S.NAVY, va="top", alpha=c)
    t(fig, 0.54, 0.32, f"It is mined too: its hash starts {TARGET}.", 20, S.NAVY, va="top", alpha=d)
    t(fig, 0.54, 0.22, "Who makes it? Whoever starts the chain.\nBitcoin's genesis block: 3 Jan 2009,\n"
      "by Satoshi Nakamoto (a pen-name).", 16, S.GREY, va="top", alpha=d)

PARTS = [  # (field shown in the card, plain words, formal term)
    (f"block {G['i']}", "its place in the line", "block number"),
    ("prev " + "0" * 10 + "…", "fingerprint of the block before", "previous hash"),
    ("time " + G["time"], "when it was made", "timestamp"),
    ("root " + sh(G["root"], 10), "one fingerprint of all payments", "Merkle root"),
    (f"target {TARGET}", "hash must start with 000", "difficulty target"),
    (f"nonce {G['nonce']}", "the number the miner changes", "nonce"),
]
def mono_diff(fig, x, y, s, ref, fs=16, alpha=1):
    """Draw s one character at a time: red where it differs from ref, navy where it is the same."""
    for k, ch in enumerate(s):
        t(fig, x + k * cw(fs), y, ch, fs, S.RED if ch != ref[k] else S.NAVY, True, mono=True, alpha=alpha)

def sc_partshash(fig, p):
    """Parts + Hash in one step (his fix 3), in two beats of 6 s each (his last check 2, 20 Dec 2026):
    beat 1 (0-6 s) the block 0 header table, body and hash, built by 3.9 s, then still; beat 2 (6-12 s) the
    avalanche lines, built by 9.1 s, then still to the end. p = 0.5 is the 6-second mark."""
    t(fig, 0.045, 0.733, "HEADER  (the label on the parcel)", 16, S.NAVY, True)
    t(fig, 0.52, 0.733, "in plain words", 15, S.GREY); t(fig, 0.975, 0.733, "formal name", 15, S.GREY, ha="right")
    box(fig, 0.04, 0.418, 0.42, 0.297, "", fc="white", ec=S.NAVY, lw=3.5)
    for k, (field, plain, formal) in enumerate(PARTS):
        a = ease(seg(p, 0.02 + 0.035 * k, 0.07 + 0.035 * k)); y = 0.69 - k * 0.048     # beat 1: rows 0.24-2.9 s
        t(fig, 0.055, y, field, 15, S.RED if k == len(PARTS) - 1 else S.NAVY, mono=True, alpha=a)
        arrow(fig, 0.465, y, 0.51, y, col=S.GREY, lw=2, ms=14, alpha=a)
        t(fig, 0.52, y, plain, 16, S.NAVY, True, alpha=a); t(fig, 0.975, y, formal, 15, S.GREY, ha="right", alpha=a)
    a = ease(seg(p, 0.245, 0.285))                       # body 2.9-3.4 s
    box(fig, 0.04, 0.35, 0.42, 0.055, "body: " + G["txs"][0], fc=S.LIGHT, tc=S.NAVY, fs=15, mono=True, alpha=a)
    arrow(fig, 0.465, 0.3775, 0.51, 0.3775, col=S.GREY, lw=2, ms=14, alpha=a)
    t(fig, 0.52, 0.3775, "the payments themselves", 16, S.NAVY, True, alpha=a)
    t(fig, 0.975, 0.3775, "transactions", 15, S.GREY, ha="right", alpha=a)
    b = ease(seg(p, 0.285, 0.325))                       # hash 3.4-3.9 s; beat 1 still from 3.9 to 6 s
    box(fig, 0.04, 0.283, 0.42, 0.055, "hash " + sh(G["hash"], 16), fc=S.NAVY, fs=15, mono=True, alpha=b)
    arrow(fig, 0.465, 0.3105, 0.51, 0.3105, col=S.GREY, lw=2, ms=14, alpha=b)
    t(fig, 0.52, 0.3105, "its own fingerprint (of the header)", 16, S.NAVY, True, alpha=b)
    t(fig, 0.975, 0.3105, "block hash", 15, S.GREY, ha="right", alpha=b)
    # what a fingerprint is: SHA-256 of two texts that differ in one character
    c = ease(seg(p, 0.5, 0.55))                          # beat 2 starts at 6 s
    line(fig, 0.04, 0.262, 0.975, 0.262, col=S.LIGHT, lw=2, alpha=c)
    t(fig, 0.045, 0.232, "Fingerprint = SHA-256: always 64 characters", 16, S.NAVY, True, alpha=c)
    for r, (msg, h, y0) in enumerate([(HD["a"], HD["ha"], 0.178), (HD["b"], HD["hb"], 0.122)]):
        a = ease(seg(p, 0.54 + 0.07 * r, 0.6 + 0.07 * r))  # the two hash lines, 6.5-8 s
        t(fig, 0.045, y0, msg[:-1], 15, S.NAVY, True, mono=True, alpha=a)
        t(fig, 0.045 + (len(msg) - 1) * cw(15), y0, msg[-1], 15, S.RED if r else S.NAVY, True, mono=True, alpha=a)
        t(fig, 0.232, y0, "→", 16, S.NAVY, True, alpha=a)
        if r == 0: t(fig, 0.262, y0, h, 15, S.NAVY, mono=True, alpha=a)
        else: mono_diff(fig, 0.262, y0, h, HD["ha"], fs=15, alpha=a)
    d = ease(seg(p, 0.7, 0.76))                          # red note 8.4-9.1 s; beat 2 still from 9.1 to 12 s
    t(fig, 0.045, 0.068, f"One character changed, {HD['changed']} of 64 changed (red): the avalanche effect. "
      "No way back from hash to text.", 16, S.RED, True, alpha=d)

def sc_keyssign(fig, p):
    """Keys + Sign in one step (his fix 3): Riya's three values on top, the signing below."""
    R = P["Riya"]
    cards = [(0.04, "Private key", "secret, like an ATM PIN", sh(R["private"], 12), "a random 256-bit number", S.NAVY, "white"),
             (0.37, "Public key", "share it freely", sh(R["public"], 12), "made from the private key", S.LIGHT, S.NAVY),
             (0.70, "Address", "like an account number", R["address"], "short hash of the public key", S.LIGHT, S.NAVY)]
    for k, (x, name, plain, val, small, fc, tc) in enumerate(cards):
        a = ease(seg(p, 0.03 + 0.1 * k, 0.11 + 0.1 * k))
        box(fig, x, 0.47, 0.27, 0.28, "", fc=fc, alpha=a)
        t(fig, x + 0.135, 0.718, name, 21, tc, True, ha="center", alpha=a)
        t(fig, x + 0.135, 0.665, plain, 16, tc, ha="center", alpha=a)
        box(fig, x + 0.015, 0.565, 0.24, 0.065, val, fc="white", tc=S.NAVY, fs=16, mono=True, alpha=a)
        t(fig, x + 0.135, 0.508, small, 15, tc, ha="center", alpha=a)
        if k: arrow(fig, x - 0.055, 0.6, x - 0.005, 0.6, col=S.NAVY, lw=3, ms=20, alpha=a)
    b = ease(seg(p, 0.3, 0.36))
    t(fig, 0.04, 0.425, "Riya's keys (demo values). Arif, Mina and Tapan have their own keys; their addresses:", 18,
      S.NAVY, True, alpha=b)
    t(fig, 0.04, 0.375, "   ".join(f"{q} {P[q]['address']}" for q in ["Arif", "Mina", "Tapan"]), 16, S.NAVY, mono=True, alpha=b)
    t(fig, 0.62, 0.375, "key → address: easy; back: impossible", 15, S.GREY, alpha=b)
    line(fig, 0.04, 0.338, 0.975, 0.338, col=S.LIGHT, lw=2, alpha=b)
    a = ease(seg(p, 0.42, 0.5)); c = ease(seg(p, 0.52, 0.6)); d = ease(seg(p, 0.66, 0.74))
    box(fig, 0.04, 0.235, 0.3, 0.07, SD["msg"], fc=S.LIGHT, tc=S.NAVY, fs=17, mono=True, alpha=a)
    box(fig, 0.04, 0.135, 0.3, 0.07, "private key " + sh(R["private"], 8), fc=S.NAVY, fs=17, mono=True, alpha=a)
    arrow(fig, 0.345, 0.27, 0.405, 0.235, col=S.NAVY, lw=3, ms=20, alpha=a)
    arrow(fig, 0.345, 0.17, 0.405, 0.205, col=S.NAVY, lw=3, ms=20, alpha=a)
    box(fig, 0.41, 0.17, 0.11, 0.1, "sign", fc=S.RED, fs=22, alpha=c)
    arrow(fig, 0.525, 0.22, 0.575, 0.22, col=S.NAVY, lw=3, ms=20, alpha=c)
    box(fig, 0.58, 0.135, 0.395, 0.17, "", fc="white", ec=S.NAVY, lw=3, alpha=c)
    t(fig, 0.7775, 0.27, f"signature  ({SD['sig_bytes']} bytes, ECDSA)", 16, S.NAVY, True, ha="center", alpha=c)
    t(fig, 0.7775, 0.19, sh(SD["sig"], 16), 19, S.NAVY, True, mono=True, ha="center", alpha=c)
    t(fig, 0.04, 0.07, "Only Riya's secret key can make this signature. The secret key itself is never sent.", 17, S.NAVY,
      True, alpha=d)

def sc_verify(fig, p):
    cols = [(0.04, 0.3, "payment"), (0.355, 0.2, "signature"), (0.57, 0.22, "public key used"), (0.81, 0.15, "check")]
    for x, w, s in cols: t(fig, x + w / 2, 0.68, s, 16, S.GREY, ha="center")
    rows = [(SD["msg"], "Riya", SD["ok_same"], 0.56), (SD["changed_msg"], "Riya", SD["ok_changed"], 0.4),
            (SD["msg"], "Arif", SD["ok_wrong_key"], 0.24)]
    for k, (msg, who, res, y) in enumerate(rows):
        a = ease(seg(p, 0.05 + 0.22 * k, 0.2 + 0.22 * k))
        bad_msg = msg != SD["msg"]; bad_key = who != "Riya"
        box(fig, 0.04, y, 0.3, 0.085, msg, fc=S.LIGHT, tc=S.RED if bad_msg else S.NAVY, fs=18, mono=True, alpha=a)
        box(fig, 0.355, y, 0.2, 0.085, sh(SD["sig"], 8), fc=S.LIGHT, tc=S.NAVY, fs=18, mono=True, alpha=a)
        box(fig, 0.57, y, 0.22, 0.085, f"{who} {P[who]['public'][:6]}…", fc=S.LIGHT, tc=S.RED if bad_key else S.NAVY,
            fs=18, mono=True, alpha=a)
        box(fig, 0.81, y, 0.15, 0.085, "✓ valid" if res else "✗ fails", fc=S.NAVY if res else S.RED, fs=20, alpha=a)
    b = ease(seg(p, 0.64, 0.72))
    t(fig, 0.04, 0.15, "Change one digit, or use someone else's key: the check says no.", 20, S.NAVY, True, alpha=b)
    t(fig, 0.04, 0.08, "Checking needs only the public key, so every node can do it.", 18, S.NAVY, alpha=b)

def chip(fig, x, y, tx, w=0.53, fc=S.LIGHT, tc=S.NAVY, alpha=1, fs=17):
    box(fig, x, y, w, 0.072, "", fc=fc, alpha=alpha)
    t(fig, x + 0.015, y + 0.036, tx, fs, tc, True, mono=True, alpha=alpha)
    t(fig, x + w - 0.015, y + 0.036, "✓ sig " + SIGS[tx][:8] + "…", 15, tc, mono=True, ha="right", alpha=alpha)

def sc_pool(fig, p):
    box(fig, 0.04, 0.1, 0.58, 0.6, "", fc="white", ec=S.GREY, lw=2.5, ls="--")
    t(fig, 0.33, 0.665, "waiting pool on every node (checked, not yet in a block)", 16, S.GREY, ha="center")
    for k, tx in enumerate(N["pool"]):
        a = ease(seg(p, 0.04 + 0.09 * k, 0.16 + 0.09 * k))
        x = 0.42 - (0.42 - 0.065) * a                            # slides in from the right, inside the frame
        chip(fig, x, 0.545 - k * 0.095, tx, alpha=min(1, 3 * a))
    b = ease(seg(p, 0.54, 0.62))
    t(fig, 0.66, 0.66, "Each node checks\nevery payment:", 20, S.NAVY, True, va="top", alpha=b)
    t(fig, 0.66, 0.53, "✓ the signature fits\n    the payer's public key\n✓ the payer has the money:\n    Riya starts with 1000.",
      18, S.NAVY, va="top", alpha=b)
    c = ease(seg(p, 0.62, 0.70))                                  # his fix 4: the order inside the block
    o = N["order_b1"]; assert [x["tx"].split()[0] for x in o] == ["Arif", "Mina", "Tapan"]
    t(fig, 0.66, 0.29, "    Arif can pay because\n    Riya's 500 comes first\n    in the same block.\n"
      "    Same for Mina, then Tapan.", 17, S.NAVY, True, va="top", alpha=c)

XL = [0.05, 0.29, 0.53, 0.77]; WL = 0.2
def sc_merkle(fig, p):
    T = B1["tree"]
    t(fig, 0.05, 0.69, "Miner A picks these 4 payments", 19, S.NAVY, True)
    t(fig, 0.05, 0.635, f"({B3['txs'][0]} stays in the pool)", 15, S.GREY)
    a = ease(seg(p, 0.04, 0.22))
    for k in range(4):
        box(fig, XL[k], 0.08, WL, 0.12, "", fc=S.LIGHT, alpha=a)
        t(fig, XL[k] + WL / 2, 0.165, B1["txs"][k], 14.5, S.NAVY, mono=True, ha="center", alpha=a)
        t(fig, XL[k] + WL / 2, 0.11, sh(T[0][k]), 17, S.NAVY, True, mono=True, ha="center", alpha=a)
    b = ease(seg(p, 0.28, 0.45))
    for j in range(2):
        cx = (XL[2 * j] + XL[2 * j + 1] + WL) / 2
        for k in (2 * j, 2 * j + 1): line(fig, XL[k] + WL / 2, 0.2, cx, 0.3, alpha=b)
        box(fig, cx - 0.1, 0.3, 0.2, 0.11, "", fc="white", ec=S.NAVY, lw=2.5, alpha=b)
        t(fig, cx, 0.38, f"SHA-256(h{2 * j + 1} + h{2 * j + 2})", 15, S.GREY, ha="center", alpha=b)
        t(fig, cx, 0.33, sh(T[1][j]), 17, S.NAVY, True, mono=True, ha="center", alpha=b)
    c = ease(seg(p, 0.5, 0.64))
    cx0 = (XL[0] + XL[1] + WL) / 2; cx1 = (XL[2] + XL[3] + WL) / 2; cr = (cx0 + cx1) / 2
    line(fig, cx0, 0.41, cr, 0.5, alpha=c); line(fig, cx1, 0.41, cr, 0.5, alpha=c)
    box(fig, cr - 0.12, 0.5, 0.24, 0.12, "", fc=S.NAVY, alpha=c)
    t(fig, cr, 0.59, "Merkle root", 16, "white", ha="center", alpha=c)
    t(fig, cr, 0.535, sh(T[2][0]), 19, "white", True, mono=True, ha="center", alpha=c)
    d = ease(seg(p, 0.66, 0.78))
    arrow(fig, cr + 0.125, 0.56, 0.715, 0.56, col=S.RED, lw=3, ms=22, alpha=d)
    box(fig, 0.72, 0.5, 0.25, 0.12, "", fc="white", ec=S.RED, lw=3, alpha=d)
    t(fig, 0.845, 0.59, "block 1 header", 16, S.NAVY, True, ha="center", alpha=d)
    t(fig, 0.845, 0.535, "root " + sh(B1["root"]), 17, S.RED, True, mono=True, ha="center", alpha=d)
    t(fig, 0.05, 0.035, "4 fingerprints → 2 → 1. Change any payment and the root changes.", 15, S.NAVY, alpha=d)

def sc_mine(fig, p):
    if p < 0.3: n = min(3, int(p / 0.075))                       # nonce 0, 1, 2, 3 one at a time
    else: n = 3 + int(round(ease(seg(p, 0.3, 0.6)) * (B1["nonce"] - 3)))    # counts up, found at 6.0 s
    h = TRY[n]; good = h.startswith(TARGET)
    t(fig, 0.05, 0.7, "Block 1 header: everything stays the same, only the nonce changes", 18, S.NAVY, True)
    pre = header(B1, nonce="")
    pre_short = f"block 1 | prev {sh(B1['prev'], 8)} | time {B1['time']} | root {sh(B1['root'])} | target {TARGET} | nonce "
    assert pre.startswith("block 1 | prev ")
    box(fig, 0.04, 0.585, 0.92, 0.07, "", fc=S.LIGHT)
    t(fig, 0.05, 0.62, pre_short, 15, S.NAVY, mono=True)
    t(fig, 0.05 + len(pre_short) * cw(15), 0.62, str(n), 15, S.RED, True, mono=True)
    t(fig, 0.05, 0.5, "try nonce", 22, S.GREY); t(fig, 0.33, 0.5, f"{n:>4}", 40, S.RED, True, mono=True, ha="right")
    t(fig, 0.4, 0.5, f"try number {inr(n + 1)}", 20, S.GREY)
    box(fig, 0.04, 0.33, 0.92, 0.1, "", fc=S.NAVY if good else "white", ec=S.NAVY, lw=2)
    t(fig, 0.06, 0.38, h[:3], 18, "white" if good else S.RED, True, mono=True)
    t(fig, 0.06 + 3 * cw(18), 0.38, h[3:], 18, "white" if good else S.NAVY, mono=True)
    if good: t(fig, 0.05, 0.275, f"✓ starts with {TARGET}: found after {inr(B1['tries'])} tries", 24, S.NAVY, True)
    else: t(fig, 0.05, 0.275, f"✗ starts with {h[:3]}, not {TARGET}: try the next nonce", 24, S.RED, True)
    a = ease(seg(p, 0.3, 0.4))
    t(fig, 0.05, 0.205, "first tries:  " + "   ".join(f"{k} → {TRY[k][:6]}… ✗" for k in range(3)), 17, S.GREY, mono=True, alpha=a)
    e = ease(seg(p, 0.6, 0.68))
    t(fig, 0.05, 0.145, "Guess and check: costly to find, easy to check.", 18, S.NAVY, True, alpha=e)
    t(fig, 0.05, 0.088, "The winner earns new coins (block reward).", 18, S.NAVY, alpha=e)
    t(fig, 0.52, 0.088, "(reward payment left out here)", 15, S.GREY, alpha=e)

NODES_Y = [0.6, 0.45, 0.3, 0.15]
def sc_consensus(fig, p):
    hdr = [(0.255, 0.09, "node"), (0.355, 0.135, "starts 000?"), (0.5, 0.27, "signatures OK?"),
           (0.78, 0.085, "money?"), (0.875, 0.105, "result")]
    for x, w, s in hdr: t(fig, x + w / 2, 0.71, s, 15, S.GREY, ha="center")
    a0 = ease(seg(p, 0.02, 0.12))
    fig.patches.append(Ellipse((0.1, 0.5), 0.09, 0.16, transform=fig.transFigure, fc=S.NAVY, alpha=a0))   # round on screen
    t(fig, 0.1, 0.5, "Miner\nA", 16, "white", True, ha="center", alpha=a0)
    t(fig, 0.1, 0.375, "sends block 1", 15, S.NAVY, ha="center", alpha=a0)
    t(fig, 0.1, 0.335, sh(B1["hash"], 6), 15, S.NAVY, mono=True, ha="center", alpha=a0)
    a4 = ease(seg(p, 0.5, 0.58))
    fig.patches.append(Ellipse((0.1, 0.2), 0.09, 0.16, transform=fig.transFigure, fc=S.RED, alpha=a4))
    t(fig, 0.1, 0.2, "Cheat", 16, "white", True, ha="center", alpha=a4)
    t(fig, 0.1, 0.085, "fake block 1", 15, S.RED, ha="center", alpha=a4)
    for k, y in enumerate(NODES_Y):
        fake = k == 3
        a = ease(seg(p, 0.12 + 0.12 * k, 0.24 + 0.12 * k)) if not fake else ease(seg(p, 0.55, 0.68))
        arrow(fig, 0.16, 0.5 if not fake else 0.2, 0.25, y + 0.045, col=S.RED if fake else S.NAVY, lw=2.5, ms=18, alpha=a)
        box(fig, 0.255, y, 0.09, 0.09, f"node {k + 1}", fc=S.LIGHT, tc=S.NAVY, fs=17, alpha=a)
        hh = FK["hash"] if fake else B1["hash"]
        box(fig, 0.355, y, 0.135, 0.09, f"{hh[:6]}… ✓", fc=S.NAVY, fs=17, mono=True, alpha=a)
        if fake:
            box(fig, 0.5, y, 0.27, 0.09, "✗ " + FK["tx"] + "\nsigned by Tapan, not Arif", fc=S.RED, fs=15, alpha=a)
            box(fig, 0.78, y, 0.085, 0.09, "—", fc=S.LIGHT, tc=S.GREY, fs=17, alpha=a)
            box(fig, 0.875, y, 0.105, 0.09, "reject", fc=S.RED, fs=17, alpha=a)
        else:
            box(fig, 0.5, y, 0.27, 0.09, "4 of 4 ✓", fc=S.NAVY, fs=17, alpha=a)
            box(fig, 0.78, y, 0.085, 0.09, "✓", fc=S.NAVY, fs=19, alpha=a)
            box(fig, 0.875, y, 0.105, 0.09, "accept", fc=S.NAVY, fs=17, alpha=a)
    b = ease(seg(p, 0.7, 0.77))
    t(fig, 0.255, 0.07, "Same rules on every node, so all honest nodes keep the same block.", 18, S.NAVY, True, alpha=b)

def mini(fig, x, y, b, title, w=0.17, h=0.2, ec=S.NAVY, hfc=S.NAVY, alpha=1, body=None):
    box(fig, x, y, w, h, "", fc="white", ec=ec, lw=3.5, alpha=alpha)
    t(fig, x + w / 2, y + h - 0.035, title, 17, S.NAVY, True, ha="center", alpha=alpha)
    t(fig, x + w / 2, y + (h + 0.067) / 2 - 0.01, body or npay(b), 15, S.NAVY, ha="center", alpha=alpha,
      mono=body is not None)
    box(fig, x + 0.01, y + 0.012, w - 0.02, 0.055, "hash " + sh(b["hash"], 6), fc=hfc, fs=15, mono=True, alpha=alpha)

def sc_fork(fig, p):
    mini(fig, 0.03, 0.34, G, "Block 0", w=0.15, h=0.25, body="new coins\nto Riya 1000")
    a = ease(seg(p, 0.04, 0.18))
    mini(fig, 0.26, 0.5, B1, "Block 1 (miner A)", w=0.2, alpha=a)
    mini(fig, 0.26, 0.1, B1B, "Block 1 (miner B)", w=0.2, h=0.25, alpha=a, body="\n".join(B1B["txs"]))
    arrow(fig, 0.185, 0.48, 0.255, 0.58, col=S.NAVY, lw=3, ms=20, alpha=a)
    arrow(fig, 0.185, 0.42, 0.255, 0.24, col=S.NAVY, lw=3, ms=20, alpha=a)
    t(fig, 0.36, 0.445, f"both at {hm(B1)}", 16, S.RED, True, ha="center", alpha=a)
    b = ease(seg(p, 0.3, 0.45))
    mini(fig, 0.53, 0.5, B2, "Block 2", w=0.17, alpha=b)
    arrow(fig, 0.465, 0.6, 0.525, 0.6, col=S.NAVY, lw=3, ms=20, alpha=b)
    t(fig, 0.615, 0.45, "built on A's block", 15, S.NAVY, ha="center", alpha=b)
    c = ease(seg(p, 0.5, 0.62))
    box(fig, 0.255, 0.09, 0.21, 0.27, "", fc="white", alpha=0.6 * c)                  # fades the losing block
    t(fig, 0.36, 0.06, "✗ dropped (shorter side)", 16, S.RED, True, ha="center", alpha=c)
    d = ease(seg(p, 0.62, 0.76))
    x = 0.47 + (0.53 - 0.47) * d
    box(fig, 0.52, 0.1, 0.25, 0.22, "", fc="white", ec=S.GREY, lw=2.5, ls="--", alpha=d)
    t(fig, 0.645, 0.285, "waiting pool", 15, S.GREY, ha="center", alpha=d)
    box(fig, x, 0.17, 0.23, 0.07, B3["txs"][0], fc=S.LIGHT, tc=S.NAVY, fs=15, mono=True, alpha=d)
    t(fig, 0.645, 0.135, "back in the pool", 15, S.NAVY, ha="center", alpha=d)
    e = ease(seg(p, 0.45, 0.6))
    t(fig, 0.75, 0.69, "Rule: follow the\nlongest chain\n(the most work).", 20, S.NAVY, True, va="top", alpha=e)
    t(fig, 0.79, 0.4, "Riya pays Arif 500\nis already in A's\nblock, so only\nRiya pays Mina 30\ngoes back.", 16, S.NAVY,
      va="top", alpha=d)

XC = [0.04, 0.36, 0.68]; WC = 0.28
def chain_rows(b):
    return [("prev " + sh(b["prev"], 10), S.NAVY), (f"time {hm(b)}", S.NAVY), ("root " + sh(b["root"], 10), S.NAVY),
            (f"nonce {b['nonce']}", S.NAVY), (npay(b), S.GREY)]
def sc_chain(fig, p):
    for k, b in enumerate([G, B1, B2]):
        a = 1 if k < 2 else ease(seg(p, 0.1, 0.3))
        card(fig, XC[k], 0.2, WC, 0.5, f"Block {k}", chain_rows(b), b["hash"], alpha=a, fs=16)
        if k:
            c = ease(seg(p, 0.3 + 0.15 * (k - 1), 0.45 + 0.15 * (k - 1)))
            box(fig, XC[k] + 0.006, 0.585, WC - 0.012, 0.05, "", fc=S.RED, alpha=0.18 * c)
            arrow(fig, XC[k - 1] + WC - 0.01, 0.245, XC[k] + 0.005, 0.61, col=S.RED, lw=3.5, ms=24, alpha=c)
    d = ease(seg(p, 0.62, 0.72))
    t(fig, 0.04, 0.14, "Each header stores the hash of the block before it: a chain of fingerprints back to block 0.",
      18, S.NAVY, True, alpha=d)
    t(fig, 0.04, 0.085, f"Block 1 now has {CONF_C} confirmations (its own block + one on top). Big payments wait for more.",
      17, S.NAVY, alpha=d)

XT = [0.03 + k * 0.245 for k in range(4)]
def sc_tamper(fig, p):
    ed = p > 0.12
    for k, b in enumerate([G, B1, B2, B3]):
        a = 1 if k < 3 else ease(seg(p, 0.42, 0.52))
        edited = k == 1 and ed
        rows = [("prev " + sh(b["prev"], 6), S.NAVY), ("root " + sh(TM["root"] if edited else b["root"], 6), S.RED if edited else S.NAVY)]
        if k == 1: rows += [("Riya pays", S.RED if edited else S.NAVY), ("Arif 5000" if edited else "Arif 500", S.RED if edited else S.NAVY),
                            ("+ 3 more", S.GREY)]
        else: rows += [(npay(b), S.GREY)]
        rows += [(f"nonce {b['nonce']}", S.GREY)]
        card(fig, XT[k], 0.31, 0.2, 0.4, f"Block {k}", rows, TM["hash"] if edited else b["hash"],
             ec=S.RED if edited else S.NAVY, hfc=S.RED if edited else S.NAVY, alpha=a, fs=15, title_fs=18)
    a = ease(seg(p, 0.16, 0.26))                                  # 1. the red break
    arrow(fig, XT[1] - 0.045, 0.35, XT[1] - 0.002, 0.62, col=S.NAVY, lw=2.5, ms=20)
    arrow(fig, XT[2] - 0.045, 0.35, XT[2] - 0.002, 0.62, col=S.RED, lw=4, ms=20, alpha=1 - 0.7 * a)
    arrow(fig, XT[3] - 0.045, 0.35, XT[3] - 0.002, 0.62, col=S.NAVY, lw=2.5, ms=20, alpha=ease(seg(p, 0.42, 0.52)))
    t(fig, XT[2] - 0.022, 0.485, "✗", 48, S.RED, True, ha="center", alpha=a)
    t(fig, 0.04, 0.272, f"500 → 5000: new root, new hash {TM['hash'][:6]}… (no {TARGET}); block 2 still points to "
      f"{B1['hash'][:6]}…", 17, S.RED, True, alpha=a)
    t(fig, 0.04, 0.222, "Riya's signature no longer fits the payment: ✗ fails", 17, S.RED, True, alpha=ease(seg(p, 0.28, 0.36)))   # 2. then the signature fails
    b = ease(seg(p, 0.42, 0.52))
    box(fig, XT[1], 0.715, XT[3] + 0.2 - XT[1], 0.043, "", fc=S.RED, alpha=0.18 * b)
    t(fig, (XT[1] + XT[3] + 0.2) / 2, 0.7365, "to hide it: redo blocks 1, 2 and 3", 16, S.RED, True, ha="center", alpha=b)
    t(fig, 0.04, 0.172, f"Redo blocks 1, 2 and 3: {inr(TM['redo_total'])} tries, while honest miners keep adding blocks "
      "(block 3 is new).", 17, S.NAVY, alpha=b)
    c = ease(seg(p, 0.54, 0.62))                                  # his fix 6, his words
    box(fig, 0.03, 0.097, 0.94, 0.052, "", fc=S.LIGHT, alpha=c)
    t(fig, 0.04, 0.123, "Even if he redoes all 3 blocks, the signature check still says no.", 19, S.NAVY, True, alpha=c)
    t(fig, 0.04, 0.068, f"Block 1 now has {CONF_T} confirmations (its own block + {CONF_T - 1} on top): harder to change.",
      17, S.NAVY, alpha=ease(seg(p, 0.62, 0.70)))

RECAP = ["Genesis", "Parts\n& hash", "Keys\n& sign", "Verify", "Pool", "Merkle\nroot", "Mining", "Consensus", "Fork", "Chain",
         "Tamper"]                                                   # one box per step (his fix 9: Fork and Tamper added)
def sc_summary(fig, p):
    from matplotlib.font_manager import FontProperties
    n = len(RECAP); gap = 0.017; avail = 0.96 - gap * (n - 1)
    r = fig.canvas.get_renderer(); fp = FontProperties(size=16, weight="bold")      # box = measured text width + padding
    tw = [max(r.get_text_width_height_descent(q, fp, ismath=False)[0] for q in s.split("\n")) / fig.bbox.width for s in RECAP]
    pad = (avail - sum(tw)) / n; assert pad > 0.009, f"recap boxes too narrow {pad:.4f}"; x = 0.02
    for i, s in enumerate(RECAP):
        w = tw[i] + pad; a = ease(seg(p, 0.035 * i, 0.035 * i + 0.12))
        box(fig, x, 0.44, w, 0.14, s, fc=S.NAVY, fs=16, alpha=a)
        if i < n - 1: t(fig, x + w + gap / 2, 0.51, "→", 16, S.NAVY, True, ha="center", alpha=a)
        x += w + gap
    t(fig, 0.5, 0.32, f"block 1: 4 signed payments · root {sh(B1['root'])} · nonce {B1['nonce']} ({inr(B1['tries'])} tries)"
      f" · hash {sh(B1['hash'], 6)}", 18, S.NAVY, True, ha="center")
    t(fig, 0.5, 0.23, "Hard to make a block, easy to check it, and any change is caught.", 20, S.RED, True, ha="center")

SCENES = [   # 11 steps + recap, his speed plan (20 Dec 2026): 8 12 10 8 8 10 10 12 10 8 12 + 5 = 113 s
    ("genesis", 8, "Genesis", "Every chain starts with block 0: the genesis block",
     "genesis block: no block before it, previous hash = 64 zeros"),
    ("partshash", 12, "Parts+Hash", "Inside a block: header, body and its fingerprint",
     "header (6 fields) + body (transactions) · block hash = SHA-256(header) · avalanche"),
    ("keyssign", 10, "Keys+Sign", "Riya's two keys, and how Riya signs a payment",
     "ECDSA on the curve secp256k1 (as in Bitcoin) · signature = sign(payment, private key)"),
    ("verify", 8, "Verify", "Anyone can check the signature with Riya's public key",
     "signature check: verify(payment, signature, public key) → valid or fails"),
    ("pool", 8, "Pool", "Signed payments reach every node and wait in a pool",
     "broadcast to the peer-to-peer network → waiting pool (mempool)"),
    ("merkle", 10, "Merkle", "The miner folds 4 payments into one fingerprint",
     "Merkle tree: pairwise SHA-256, 4 → 2 → 1 = Merkle root, written into the header"),
    ("mine", 10, "Mine", "Change the nonce until the hash starts with 000",
     "mining = proof of work (PoW): SHA-256(header) must start with \"000\""),
    ("consensus", 12, "Consensus", "Other nodes check the block before they accept it",
     "consensus: every node checks the same rules (work, signatures, balances)"),
    ("fork", 10, "Fork", "Two winners at once: the chain splits for a moment",
     "fork · longest-chain rule (the chain with the most work wins)"),
    ("chain", 8, "Chain", "Block by block, each one holds the last one's hash",
     "blockchain: hash pointers from the genesis block to the newest block"),
    ("tamper", 12, "Tamper", "A cheat changes 500 to 5000: the hash and the link break",
     "tamper evidence (immutability) · confirmations"),
    ("summary", 5, "", "How a blockchain works, on one line",
     "all 11 steps, left to right, with the same block 1"),
]
DRAW = {"genesis": sc_genesis, "partshash": sc_partshash, "keyssign": sc_keyssign, "verify": sc_verify, "pool": sc_pool,
        "merkle": sc_merkle, "mine": sc_mine, "consensus": sc_consensus, "fork": sc_fork, "chain": sc_chain,
        "tamper": sc_tamper, "summary": sc_summary}


SPEED_PLAN = [("Genesis", 8), ("Parts+Hash", 12), ("Keys+Sign", 10), ("Verify", 8), ("Pool", 8), ("Merkle", 10),
              ("Mine", 10), ("Consensus", 12), ("Fork", 10), ("Chain", 8), ("Tamper", 12), ("", 5)]   # his plan, 113 s
BEATS = [("partshash", 6.0, 2.0)]   # his last check 2: step 2 in two beats; beat 1 (header table) ends still at 6 s
HOLD = {"mine": 3.0, "tamper": 3.0}          # speed plan: hold 3 s on the final count / after the signature fails
MIN_PT = 14.5                     # his fix 10: floor raised from 24 px to 30 px (14.5 pt at 150 dpi) for every text
BAR_PT, SUB_PT, FOOT_PT = 15, 17, 15

class HowAnim(Anim):
    """Anim with changes for this video: step-bar boxes as wide as their names; bigger step-bar labels, grey
    subtitle and footer (his fix 10); a layout check (off the frame, over the title, under the watermark, text on
    text) and a size report measured on real 1920x1080 frames."""
    def steps_bar(self, fig, cur):
        labels = [f"{i + 1} {sc[2]}" for i, sc in enumerate(self.STEPS)]
        gap = 0.004; avail = 0.96 - gap * (len(labels) - 1)          # bar runs 0.02 to 0.98 for room
        if not hasattr(self, "_barw"):                              # box width = measured label width + equal padding
            from matplotlib.font_manager import FontProperties
            r = fig.canvas.get_renderer(); fp = FontProperties(size=BAR_PT, weight="bold")
            tw = [r.get_text_width_height_descent(s, fp, ismath=False)[0] / fig.bbox.width for s in labels]
            pad = (avail - sum(tw)) / len(labels); assert pad > 0.007, "step-bar labels do not fit"
            self._barw = [w + pad for w in tw]
        x = 0.02
        for i, s in enumerate(labels):
            w = self._barw[i]
            col = S.RED if i == cur else (S.NAVY if i < cur else S.LIGHT)
            tc = S.WHITE if i <= cur else S.GREY
            fig.patches.append(FancyBboxPatch((x, 0.912), w, 0.06, boxstyle="round,pad=0,rounding_size=0.01",
                                              transform=fig.transFigure, facecolor=col, edgecolor="none"))
            fig.text(x + w / 2, 0.942, s, ha="center", va="center", fontsize=BAR_PT, color=tc, fontweight="bold")
            x += w + gap

    def header(self, fig, cur):
        self.steps_bar(fig, cur)
        fig.text(0.03, 0.845, self.SCENES[cur][3], ha="left", va="center", fontsize=27, fontweight="bold", color=S.NAVY)
        fig.text(0.03, 0.792, self.SCENES[cur][4], ha="left", va="center", fontsize=SUB_PT, color=S.GREY)
        fig.text(0.97, 0.018, self.FOOT, ha="right", fontsize=FOOT_PT, color=S.GREY)

    def frame(self, fig, t):
        from anim_base import watermark
        fig.clf()
        i = min(int(np.searchsorted(self.STARTS, t, side="right") - 1), len(self.SCENES) - 1)
        p = (t - self.STARTS[i]) / self.SCENES[i][1]
        self.header(fig, i); watermark(fig)
        self.n_text, self.n_patch = len(fig.texts), len(fig.patches)      # what follows is the scene's own drawing
        self.DRAW[self.SCENES[i][0]](fig, p)

    def layout_problems(self, fig):
        """Text off the frame, scene text above y = 0.765 (title area), any text under the watermark, step-bar labels
        wider than their box, and two visible texts on top of each other."""
        fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; bad = []; shown = []
        for k, txt in enumerate(fig.texts):
            s = txt.get_text().strip()
            if not s or (txt.get_alpha() is not None and txt.get_alpha() < 0.05): continue
            bb0 = txt.get_window_extent(r)
            pad = 0.25 * txt.get_fontsize() * 150 / 72                  # Inter's line box is ~1.57 em; ink is ~1.05 em
            bb = type(bb0).from_extents(bb0.x0, bb0.y0 + pad, bb0.x1, bb0.y1 - pad); shown.append((k, s, bb))
            if bb.x0 < 0.02 * W or bb.x1 > 0.98 * W or bb.y0 < 0.005 * H: bad.append(("off the frame", s[:40]))
            if k >= self.n_text and bb.y1 > 0.765 * H: bad.append(("over the title", s[:40]))
            if bb.x1 > 0.9 * W and bb.y1 > 0.755 * H and bb.y0 < 0.895 * H: bad.append(("under the watermark", s[:40]))
        for pa in fig.patches[self.n_patch:]:
            bb = pa.get_window_extent(r)
            if bb.y1 > 0.77 * H: bad.append(("shape over the title", f"y1={bb.y1 / H:.3f}"))
        bars = [pa for pa in fig.patches if isinstance(pa, FancyBboxPatch) and abs(pa.get_y() - 0.912) < 1e-6]
        labels = [txt for txt in fig.texts if abs(txt.get_position()[1] - 0.942) < 1e-6]
        for pa, txt in zip(bars, labels):
            if txt.get_window_extent(r).width > pa.get_width() * W - 8: bad.append(("step label too wide", txt.get_text()))
        for i in range(len(shown)):                                    # text on text (3 px slack; one-letter pieces skipped)
            for j in range(i + 1, len(shown)):
                (_, s1, b1), (_, s2, b2) = shown[i], shown[j]
                if len(s1) <= 1 or len(s2) <= 1: continue
                if min(b1.x1, b2.x1) - max(b1.x0, b2.x0) > 3 and min(b1.y1, b2.y1) - max(b1.y0, b2.y0) > 3:
                    bad.append(("text on text", f"{s1[:25]!r} / {s2[:25]!r}"))
        return bad

    def size_report(self, fig):
        """His fix 10: measure the named small texts on real 1920x1080 frames (font size and ink height in pixels)."""
        from PIL import Image
        items = [("step-bar label", "genesis", lambda s: s == "1 Genesis"),
                 ("grey subtitle line", "genesis", lambda s: s.startswith("genesis block: no block")),
                 ("Mine: first tries line", "mine", lambda s: s.startswith("first tries")),
                 ("Mine: reward note", "mine", lambda s: s.startswith("(reward payment")),
                 ("Consensus: red reject reason", "consensus", lambda s: s.startswith("✗ Arif pays")),
                 ("Keys+Sign: demo-key line", "keyssign", lambda s: s.startswith("Riya's keys (demo")),
                 ("footer", "genesis", lambda s: s.startswith("Blockchain (GE")),
                 ("Recap: box labels", "summary", lambda s: s == "Consensus")]
        rows = []
        for name, key, pick in items:
            self.frame(fig, self.at(key, 0.97)); fn = "/tmp/howit-size.png"; fig.savefig(fn, dpi=150)
            im = np.asarray(Image.open(fn).convert("RGB")).astype(int); H, W = im.shape[:2]
            assert (W, H) == (1920, 1080)
            r = fig.canvas.get_renderer()
            txt = [x for x in fig.texts if pick(x.get_text())][0]; bb = txt.get_window_extent(r)
            nl = txt.get_text().count("\n") + 1; y1 = bb.y1; y0 = bb.y1 - (bb.y1 - bb.y0) / nl    # first line only
            crop = im[int(H - y1):int(H - y0) + 1, int(bb.x0):int(bb.x1) + 1]
            bg = np.median(crop.reshape(-1, 3), axis=0); ink = np.abs(crop - bg).max(axis=2) > 80
            ys = np.where(ink.any(axis=1))[0]
            em = txt.get_fontsize() * 150 / 72
            rows.append((name, em, ys[-1] - ys[0] + 1 if len(ys) else 0, 0.729 * em))
        print("size on real 1920x1080 frames (em = font size; ink = height of the drawn line; caps = capital letters):")
        for name, em, ink, cap in rows: print(f"  {name:<30} em {em:5.1f} px   ink {ink:3d} px   caps {cap:4.1f} px")
        return rows

    def hold_report(self, fig):
        """Speed plan: every step must end on a still, finished picture. Render the frame at (end - hold) and the
        last frame of the step as real 1920x1080 images; they must be the same picture (max pixel difference 0)."""
        from PIL import Image
        rows = []
        for i, sc in enumerate(self.STEPS):
            need = HOLD.get(sc[0], 2.0); end = self.STARTS[i + 1] - 1 / 24
            ims = []
            for t_ in (end - need, end):
                self.frame(fig, t_); fn = "/tmp/howit-hold.png"; fig.savefig(fn, dpi=150)
                ims.append(np.asarray(Image.open(fn).convert("RGB")).astype(int))
            diff = int(np.abs(ims[0] - ims[1]).max())
            rows.append((sc[2], sc[1], need, diff))
        for key, beat_end, need in BEATS:                   # still picture at the end of each inner beat
            i = self.KEYS.index(key); end = self.STARTS[i] + beat_end - 1 / 24
            ims = []
            for t_ in (end - need, end):
                self.frame(fig, t_); fn = "/tmp/howit-hold.png"; fig.savefig(fn, dpi=150)
                ims.append(np.asarray(Image.open(fn).convert("RGB")).astype(int))
            rows.append((f"{self.SCENES[i][2]} beat 1 (0-{beat_end:.0f} s)", beat_end, need, int(np.abs(ims[0] - ims[1]).max())))
        print("still finished picture at the end of each step (speed plan) and of step 2's first beat:")
        for name, dur, need, diff in rows:
            print(f"  {name:<26} {dur:>2.0f} s  hold >= {need:.0f} s: {'OK' if diff == 0 else 'NOT STILL (diff ' + str(diff) + ')'}")
        return rows

    def check(self, fig):
        worst = (99, None, None); probs = {}
        for t_ in np.arange(0.05, self.TOTAL, 0.25):
            self.frame(fig, t_)
            for txt in fig.findobj(lambda o: hasattr(o, "get_fontsize") and hasattr(o, "get_text")):
                if txt.get_text().strip() and txt.get_visible():
                    fs = txt.get_fontsize()
                    if fs < worst[0]: worst = (fs, t_, txt.get_text()[:40])
            for b in self.layout_problems(fig): probs.setdefault(b, round(t_, 2))
        px = worst[0] * 150 / 72
        print(f"smallest text: {worst[0]} pt = {px:.1f} px at t = {worst[1]:.1f} s: {worst[2]!r}")
        print(f"total length {self.TOTAL} s, {len(self.STEPS)} steps + recap; steps: " +
              ", ".join(f"{sc[2]} {sc[1]} s" for sc in self.STEPS))
        for b, t_ in probs.items(): print("LAYOUT", t_, b)
        rows = self.size_report(fig)
        assert worst[0] >= MIN_PT and px >= 24, "text smaller than the floor"
        assert all(em >= MIN_PT * 150 / 72 - 1e-6 for _, em, _, _ in rows)
        assert not probs, "layout problems"
        assert 60 <= self.TOTAL <= 120 and 8 <= len(self.STEPS) <= 12          # back inside his SOP
        assert [(sc[2], sc[1]) for sc in self.SCENES] == SPEED_PLAN and self.TOTAL == 113    # his speed plan, exactly
        holds = self.hold_report(fig)
        assert all(diff == 0 for *_, diff in holds), "a step does not hold its finished picture long enough"
        assert dict((sc[0], sc[1]) for sc in self.STEPS)["consensus"] in range(10, 13)
        assert dict((sc[0], sc[1]) for sc in self.STEPS)["tamper"] in range(10, 13)


A = HowAnim(SCENES, DRAW, "Blockchain (GE 5B-05) · Unit I · Lecture 2 · SKF", PREFIX)


def numbers():
    s1 = lambda b: f"block {b['i']}: nonce {b['nonce']:>5} ({inr(b['tries'])} tries)  root {b['root']}\n          hash {b['hash']}"
    L = [f"{PREFIX} animation: numbers on screen (recomputed by make_how_it_works_animation.py numbers;",
         "made by u1_numbers.py, the one source, with Python hashlib SHA-256 and the cryptography package, ECDSA secp256k1)", "",
         "Header text hashed for each block: " + N["header_format"], f"Target: the hash starts with \"{TARGET}\".",
         "Merkle tree: leaf = SHA-256(payment text); parent = SHA-256(left hex + right hex).", "",
         "Step 1 Genesis, step 2 Parts+Hash (block 0 card)",
         f"  block 0: prev = 64 zeros, time {G['time']}, payment \"{G['txs'][0]}\"", "  " + s1(G).replace("\n", "\n  "), "",
         "Step 2 Parts+Hash: the fingerprint demo",
         f"  SHA-256(\"{HD['a']}\") = {HD['ha']}", f"  SHA-256(\"{HD['b']}\") = {HD['hb']}",
         f"  characters that differ: {HD['changed']} of 64", "",
         "Step 3 Keys+Sign (demo keys: private key = SHA-256(\"<name> demo private key\") mod n; address = first 10 hex of SHA-256(public key))"]
    for q, v in P.items(): L.append(f"  {q:<5} private {v['private']}\n        public  {v['public']}\n        address {v['address']}")
    L += ["", "Step 3 Keys+Sign and step 4 Verify (ECDSA, SHA-256, deterministic signing)",
          f"  signature of \"{SD['msg']}\" by Riya ({SD['sig_bytes']} bytes): {SD['sig']}",
          f"  verify with Riya's public key: {'valid' if SD['ok_same'] else 'fails'}",
          f"  verify \"{SD['changed_msg']}\" with the same signature: {'valid' if SD['ok_changed'] else 'fails'}",
          f"  verify with Arif's public key: {'valid' if SD['ok_wrong_key'] else 'fails'}", "",
          "Step 5 Pool (each payment signed by its payer; all verify as valid)",
          "  balances after genesis: " + ", ".join(f"{k} {v}" for k, v in N["balances_after_genesis"].items())]
    for o in N["order_b1"]: L.append(f"  order: \"{o['tx']}\" works because \"{o['paid_by_earlier']}\" comes first in block 1 (balance before: {o['balance_before']})")
    for tx in N["pool"]: L.append(f"  {tx:<22} sig {SIGS[tx]}")
    L += ["  balances after block 1 (replayed in order): " + ", ".join(f"{k} {v}" for k, v in N["balances_after_b1"].items()), "",
          "Step 6 Merkle (block 1)"]
    for k, tx in enumerate(B1["txs"]): L.append(f"  h{k + 1} = SHA-256(\"{tx}\") = {B1['tree'][0][k]}")
    L += [f"  h12 = {B1['tree'][1][0]}", f"  h34 = {B1['tree'][1][1]}", f"  root = {B1['root']}", "",
          "Step 7 Mine (block 1, miner A; the block reward payment is left out of this toy block)", "  " + s1(B1).replace("\n", "\n  "),
          "  first tries: " + ", ".join(f"nonce {k} -> {TRY[k][:12]}…" for k in range(4)),
          f"  header: {B1['header']}", "",
          "Step 8 Consensus",
          f"  nodes 1-3: block 1 hash starts 000, 4 of 4 signatures valid, balances OK -> accept",
          f"  node 4: fake block 1 with \"{FK['tx']}\" signed by {FK['signed_by']}, checked with {FK['checked_with']}'s public key: "
          f"{'valid' if FK['ok'] else 'fails'}; its proof of work is fine (nonce {FK['nonce']}, hash {FK['hash'][:12]}…) -> reject", "",
          "Step 9 Fork",
          f"  miner B's block 1: payments {B1B['txs']}", "  " + s1(B1B).replace("\n", "\n  "),
          f"  block 2 (on miner A's block 1): payments {B2['txs']}", "  " + s1(B2).replace("\n", "\n  "),
          f"  \"{B3['txs'][0]}\" goes back to the pool (it later lands in block 3)", "",
          f"Step 10 Chain: block 1 prev = block 0 hash; block 2 prev = block 1 hash; block 1 has {CONF_C} confirmations (its own block + one on top)", "",
          "  times (one date): " + ", ".join(f"block {b['i']} {b['time']}" for b in (G, B1, B2, B3)), "",
          f"Step 11 Tamper (block 1 then has {CONF_T} confirmations: its own block + 2 on top)",
          f"  block 1 with \"{TM['txs'][0]}\" (nonce {B1['nonce']} kept): root {TM['root']}",
          f"  hash {TM['hash']} (does not start 000); block 2 still stores prev {B2['prev'][:12]}…",
          f"  Riya's signature checked against \"{TM['txs'][0]}\": {'valid' if TM['sig_ok'] else 'fails'}",
          f"  block 3 (honest, new): payments {B3['txs']}", "  " + s1(B3).replace("\n", "\n  "),
          "  redo to hide it: " + ", ".join(f"block {r['i']} nonce {r['nonce']} ({inr(r['tries'])} tries)" for r in TM["redo"])
          + f"; total {inr(TM['redo_total'])} tries",
          f"  even after the redo, Riya's signature on \"{TM['txs'][0]}\": {'valid' if TM['sig_ok'] else 'fails'}", "",
          "Every block in full (his last check 1): rebuild any hash with Python,",
          "  import hashlib; hashlib.sha256(header.encode()).hexdigest()   -> the hash line",
          "  Merkle root: leaves = SHA-256 of each payment text; parent = SHA-256(left hex + right hex); 1 payment: root = its leaf",
          "  (code/verify_1-02b_numbers.py re-hashes every header and payment list below and checks every hash, root and link)", ""]
    for x in AB:
        tr = f"({inr(x['tries'])} tries)" if x["tries"] is not None else "(old nonce kept, not mined again)"
        L += [f"[{x['label']}]", f"  payments {json.dumps(x['txs'])}", f"  root     {x['root']}",
              f"  nonce    {x['nonce']} {tr}", f"  header   {x['header']}", f"  hash     {x['hash']}"]
    L += ["", "Redo work to hide the 5000 edit (blocks 1, 2, 3 mined again, in order): "
          + " + ".join(inr(r["tries"]) for r in TM["redo"]) + f" = {inr(TM['redo_total'])} tries", "",
          f"Length {A.TOTAL} s: {len(A.STEPS)} steps + 5 s recap (" + ", ".join(f"{sc[2]} {sc[1]} s" for sc in A.STEPS) + "). Fact on screen (please check): " + N["facts"][0]["fact"]
          + " — " + N["facts"][0]["source"]]
    out = os.path.join(OUT, f"{PREFIX}-animation-numbers.txt"); open(out, "w").write("\n".join(L) + "\n"); print("\n".join(L))

if __name__ == "__main__":
    A.main(sys.argv[1] if len(sys.argv) > 1 else "contact", ["partshash", "keyssign", "merkle", "mine", "consensus", "tamper"], numbers)
