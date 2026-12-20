"""u1_numbers.py — every number used in Blockchain (GE 5B-05) Unit I (Lectures 1-4), and the real output of
each Python slide. Writes u1_numbers.json next to this file; make_u1_figs.py, make_slides.js, the animation and the
interactive read it, so no number is typed by hand.

The toy chain: Riya pays Arif 500 rupees for fish at the Chinsurah market (a made-up teaching example).
Four blocks (the chain of the animation 1-02b), each header text
"block i | prev <64 hex> | time <time> | root <Merkle root> | target 000 | nonce n", mined until its SHA-256 hash
starts with "000" (Python hashlib, run here). Other units may read  toy_chain  from the JSON. Running this file prints
every block in full (header, payments, root, nonce, hash), so anyone can rebuild each hash (see verify_1-02b_numbers.py).
Real-world facts: FACTS table below, each with its source URL and the date read (19 Dec 2026).
Run: python3 u1_numbers.py   (CPU, about 10 seconds)
"""
import io, json, os, contextlib, textwrap, hashlib, random

HERE = os.path.dirname(os.path.abspath(__file__))
N = {}
READ = "2026-12-19"


def sha(text): return hashlib.sha256(text.encode()).hexdigest()


def inr(n):
    """Indian digit grouping: 3 digits, then 2s (11,38,124; 10,48,576)."""
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    while len(head) > 2: tail = head[-2:] + "," + tail; head = head[:-2]
    return (head + "," + tail) if head else tail


assert inr(1138124) == "11,38,124" and inr(1048576) == "10,48,576" and inr(16187) == "16,187" and inr(618) == "618"


def run(code):
    """Run a Python slide's code exactly as shown and keep what it prints."""
    code = textwrap.dedent(code).strip("\n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): exec(code, {})
    return {"code": code, "out": buf.getvalue().rstrip("\n")}


# ============================== real-world facts (sourced) ==============================
FACTS = [
    # key, fact, number, source, date read
    ("whitepaper", "Bitcoin white paper posted by Satoshi Nakamoto (pen-name)", "31 Oct 2008",
     "https://www.weforum.org/stories/all/bitcoin-is-ten-years-old-this-is-how-it-began-and-where-its-headed/ ; paper: https://bitcoin.org/bitcoin.pdf", READ),
    ("genesis", "Bitcoin genesis block (block 0) mined; carries The Times headline 'Chancellor on brink of second bailout for banks'",
     "3 Jan 2009", "https://help.blockstream.com/education/fundamentals/getting-started/who-created-bitcoin", READ),
    ("ethereum", "Ethereum main network launched (genesis block mined)", "30 Jul 2015",
     "https://ethereum.org/en/ethereum-history-founder-and-ownership/ ; https://blog.ethereum.org/2015/07/30/ethereum-launches/", READ),
    ("hyperledger", "Linux Foundation announces the Hyperledger project: open-source ledger for business (founding names incl. Accenture, IBM, Intel, J.P. Morgan)",
     "17 Dec 2015", "https://www.linuxfoundation.org/press/press-release/linux-foundation-unites-industry-leaders-to-advance-blockchain-technology", READ),
    ("merge", "Ethereum moves from proof of work to proof of stake (The Merge); energy use cut by about 99.95%",
     "15 Sep 2022", "https://ethereum.org/content/roadmap/merge/index.md", READ),
    ("erupee_w", "RBI digital rupee wholesale pilot (e₹-W) starts; government-securities settlement; 9 banks",
     "1 Nov 2022", "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616", READ),
    ("erupee_r", "RBI digital rupee retail pilot (e₹-R) starts; digital token that represents legal tender; 4 banks, 4 cities first",
     "1 Dec 2022", "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54773", READ),
    ("vda_tax", "Income from transfer of virtual digital assets taxed at 30% (plus surcharge and cess), no deduction except cost; losses not set off (sec. 115BBH, Finance Act 2022); 1% TDS (sec. 194S)",
     "30%", "https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda-", READ),
    ("upi_nov26", "UPI payments in November 2026 (NPCI data)", "24.72 billion, ₹31.13 lakh crore",
     "https://inc42.com/buzz/upi-transactions-fall-2-9-mom-to-24-72-bn-in-november/", READ),
    ("mkt_fbi", "Blockchain market 2025, Fortune Business Insights; North America 43.80%", "USD 31.18 bn",
     "https://www.fortunebusinessinsights.com/industry-reports/blockchain-technology-market-100072", READ),
    ("mkt_gvr", "Blockchain market 2025, Grand View Research; North America 37.2%", "USD 57.7 bn",
     "https://www.grandviewresearch.com/industry-analysis/blockchain-technology-market", READ),
    ("mkt_mordor", "Blockchain market 2025, Mordor Intelligence; North America 34.05%; Asia-Pacific fastest (63.4% CAGR to 2031)", "USD 24.46 bn",
     "https://www.mordorintelligence.com/industry-reports/blockchain-technology-market", READ),
    ("mkt_gmi", "Blockchain market 2025, Global Market Insights; North America 39.00%; Asia Pacific fastest growing", "USD 38.00 bn",
     "https://www.gminsights.com/industry-analysis/blockchain-technology-market", READ),
    ("longbc", "Long Island Iced Tea Co. announced a 'pivot' to blockchain (renamed Long Blockchain, Dec 2017); stock spiked more than 380% intraday; SEC later charged insider trading (2021)",
     "380%", "https://www.sec.gov/news/press-release/2021-121", READ),
    ("etc51", "51% attack on Ethereum Classic detected by Coinbase on 5 Jan 2019: 12 double spends, 2,19,500 ETC (~USD 1.1 million)",
     "2,19,500 ETC", "https://medium.com/the-coinbase-blog/ethereum-classic-etc-is-currently-being-51-attacked-33be13ce32de", READ),
    ("lost_btc", "Chainalysis estimate (2017): 2.78 to 3.79 million bitcoins lost, 17% to 23% of bitcoins then existing",
     "2.78-3.79 million", "https://fortune.com/2017/11/25/lost-bitcoins", READ),
    ("dpdp12", "Digital Personal Data Protection Act 2023, section 12: right to correction and erasure of personal data",
     "sec. 12", "https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf", READ),
    ("walmart", "Walmart with IBM on Hyperledger Fabric: tracing US mangoes went from almost 7 days to 2.2 seconds (projects announced Oct 2016)",
     "7 days -> 2.2 s", "https://lfdecentralizedtrust.org/case-studies/walmart-case-study", READ),
    ("tradelens", "Maersk and IBM discontinue TradeLens: 'full global industry collaboration has not been achieved'; offline by end of Q1 2023",
     "29 Nov 2022", "https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens", READ),
    ("pbft", "PBFT (practical Byzantine fault tolerance), Castro & Liskov, OSDI 1999: works with n = 3f + 1 members when at most f are faulty",
     "3f + 1", "Castro & Liskov, Practical Byzantine Fault Tolerance, OSDI 1999 (pmg.csail.mit.edu/papers/osdi99.pdf)", READ),
    ("btc_conf", "Bitcoin white paper: a new block about every 10 minutes; the paper's table shows the attacker's chance falls fast as more blocks are added (z = 6 gives under 0.1% at 10% attacker power)",
     "10 min; 6 blocks", "https://bitcoin.org/bitcoin.pdf (sections 4 and 11)", READ),
]
N["facts"] = [dict(key=k, fact=f, number=n, source=s, read=d) for k, f, n, s, d in FACTS]

# market estimates (from the facts above)
N["market"] = dict(
    year=2025,
    est=[["Mordor Intelligence", 24.46], ["Fortune Business Insights", 31.18], ["Global Market Insights", 38.00], ["Grand View Research", 57.7]],
    na_share=[["Mordor Intelligence", 34.05], ["Grand View Research", 37.2], ["Global Market Insights", 39.00], ["Fortune Business Insights", 43.80]],
    apac_fastest=["Mordor Intelligence", "Global Market Insights"],
)
est = [v for _, v in N["market"]["est"]]
N["market"]["low"], N["market"]["high"] = min(est), max(est)
N["market"]["ratio"] = round(max(est) / min(est), 1)
assert N["market"]["ratio"] == 2.4
# players: how many of the four reports' key-player lists name each company
LISTS = {
    "Fortune Business Insights": ["Wipro", "Accenture", "Infosys", "IBM", "Oracle", "Tech Mahindra", "TCS", "Toshiba", "Consensys",
                                  "LeewayHertz", "NTT", "Ripple", "EY", "AWS", "Alibaba Cloud", "HPE", "SAP", "Block", "Nadcab Labs"],
    "Grand View Research": ["IBM", "Microsoft", "Linux Foundation", "Blockchain Tech", "Chain", "Circle", "Deloitte", "Digital Asset",
                            "Global Arena", "Monax", "Ripple"],
    "Mordor Intelligence": ["AWS", "Microsoft", "IBM", "Oracle", "SAP"],
    "Global Market Insights": ["IBM", "AWS", "Microsoft", "Accenture", "Oracle"],
}
cnt = {}
for lst in LISTS.values():
    for c in lst: cnt[c] = cnt.get(c, 0) + 1
N["players"] = dict(lists=LISTS, count=cnt,
                    top=sorted([c for c in cnt if cnt[c] >= 2], key=lambda c: (-cnt[c], c)),
                    india_it=["TCS", "Infosys", "Wipro", "Tech Mahindra"])
assert cnt["IBM"] == 4 and cnt["AWS"] == 3 and cnt["Microsoft"] == 3 and cnt["Oracle"] == 3

# ============================== the toy chain (one source for the whole unit) ==============================
# The chain of the animation 1-02b "how a blockchain works" (it replaced the old 1-02 video on 20 Dec 2026).
# Genesis block 0 gives Riya 1000 new coins; block 1 collects four signed payments; a second miner finds a rival
# block 1 at the same moment (short fork); block 2 lands on miner A's block 1; block 3 shows the honest chain growing.
# Real values, made here and nowhere else:
# - hashes: SHA-256 from Python hashlib (hex text);
# - keys and signatures: ECDSA on the secp256k1 curve (the curve Bitcoin uses), `cryptography` package, private keys
#   made from fixed numbers and deterministic signing, so every run prints the same values (never make real keys so);
# - Merkle root: SHA-256 of two child hashes written side by side (hex text), 4 leaves -> 2 -> 1 root;
# - block hash: SHA-256 of the header text
#   "block i | prev <64 hex> | time <time> | root <64 hex> | target 000 | nonce n", mined until it starts with "000".
# Simplifications (said in the corrections note): Bitcoin hashes binary headers twice, fingerprints the whole
# transaction (with its signature), and makes addresses with Base58 and RIPEMD-160.
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature

TARGET = "000"
ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141   # secp256k1 group order
ZEROS = "0" * 64
HEADER_FORMAT = "block i | prev <64 hex> | time <time> | root <64 hex> | target 000 | nonce n"

# ---------- keys (demo keys from fixed numbers: never make real keys this way) ----------
PEOPLE = ["Riya", "Arif", "Mina", "Tapan"]
KEY = {p: ec.derive_private_key(int(sha(f"{p} demo private key"), 16) % ORDER, ec.SECP256K1()) for p in PEOPLE}
def pub_hex(p):
    return KEY[p].public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint).hex()
def priv_hex(p): return f"{KEY[p].private_numbers().private_value:064x}"
def address(p): return hashlib.sha256(bytes.fromhex(pub_hex(p))).hexdigest()[:10]
def sign(p, msg): return KEY[p].sign(msg.encode(), ec.ECDSA(hashes.SHA256(), deterministic_signing=True)).hex()
def verify(p, msg, sig_hex):
    try:
        KEY[p].public_key().verify(bytes.fromhex(sig_hex), msg.encode(), ec.ECDSA(hashes.SHA256())); return True
    except InvalidSignature:
        return False
def payer(tx): return tx.split()[0]


# ---------- Merkle root and mining ----------
def merkle(txs):
    level = [sha(t) for t in txs]; tree = [level]
    while len(level) > 1:
        assert len(level) % 2 == 0, "this toy uses 1, 2 or 4 payments per block"
        level = [sha(level[k] + level[k + 1]) for k in range(0, len(level), 2)]; tree.append(level)
    return level[0], tree


def header(i, prev, time, root, nonce):
    return f"block {i} | prev {prev} | time {time} | root {root} | target {TARGET} | nonce {nonce}"


def mine(i, prev, time, txs, keep=4):
    root, tree = merkle(txs)
    n, first = 0, []
    while True:
        h = sha(header(i, prev, time, root, n))
        if len(first) < keep: first.append({"nonce": n, "hash": h})
        if h.startswith(TARGET): break
        n += 1
    return {"i": i, "prev": prev, "time": time, "txs": txs, "root": root, "tree": tree, "nonce": n, "tries": n + 1,
            "hash": h, "header": header(i, prev, time, root, n), "first_tries": first}


# ---------- the story ----------
G_TX = ["new coins to Riya 1000"]                    # genesis gives the starting money
B1_TX = ["Riya pays Arif 500", "Arif pays Mina 200", "Mina pays Tapan 100", "Tapan pays Riya 50"]
B1B_TX = ["Riya pays Arif 500", "Riya pays Mina 30"]  # miner B's rival block 1 (picked other payments)
B2_TX = ["Arif pays Tapan 100", "Mina pays Riya 20"]  # newer payments, built on miner A's block 1
B3_TX = ["Riya pays Mina 30"]                       # came back to the pool from miner B's losing block 1
POOL = B1_TX + ["Riya pays Mina 30"]                  # what the waiting pool holds before block 1

g = mine(0, ZEROS, "2026-12-20 09:50", G_TX)          # all on one date (his fix 5, 20 Dec 2026)
b1 = mine(1, g["hash"], "2026-12-20 10:00", B1_TX)
b1b = mine(1, g["hash"], "2026-12-20 10:00", B1B_TX)
b2 = mine(2, b1["hash"], "2026-12-20 10:10", B2_TX)
b3 = mine(3, b2["hash"], "2026-12-20 10:20", B3_TX)
CHAIN = [g, b1, b2, b3]


def replay(blocks):
    """Replay every payment in order; nobody may go below zero."""
    bal = {p: 0 for p in PEOPLE}; steps = []
    for b in blocks:
        for tx in b["txs"]:
            w = tx.split()
            if w[0] == "new": bal[w[3]] += int(w[4])
            else:
                assert bal[w[0]] >= int(w[3]), f"not enough money: {tx}"
                bal[w[0]] -= int(w[3]); bal[w[2]] += int(w[3])
            steps.append({"tx": tx, "after": dict(bal)})
    return bal, steps
bal_after_b1, steps_b1 = replay([g, b1])
bal_after_b2, _ = replay([g, b1, b2])
bal_after_b3, _ = replay(CHAIN)
replay([g, b1b])                                     # the rival block is valid too

# order inside block 1 (his fix 4): only Riya has coins after genesis; Arif, Mina and Tapan can pay only because the
# payment to them comes earlier in the same block. Check it payment by payment.
bal_g, _ = replay([g])
assert bal_g == {"Riya": 1000, "Arif": 0, "Mina": 0, "Tapan": 0}
ORDER_NOTES = []
bal = dict(bal_g)
for k, tx in enumerate(B1_TX):
    w = tx.split(); who, amt, to = w[0], int(w[3]), w[2]
    if bal_g[who] < amt:                                 # could not pay from genesis money alone
        earlier = [B1_TX[j] for j in range(k) if B1_TX[j].split()[2] == who]
        assert earlier and bal[who] >= amt, f"order fails: {tx}"
        ORDER_NOTES.append({"tx": tx, "paid_by_earlier": earlier[0], "balance_before": bal[who]})
    bal[who] -= amt; bal[to] += amt
assert [o["tx"] for o in ORDER_NOTES] == B1_TX[1:]       # Arif, Mina and Tapan each rely on the payment before
bal = dict(bal_g)                                        # the same order works in the pool (pool order = arrival order)
for tx in POOL:
    w = tx.split(); assert bal[w[0]] >= int(w[3]), f"pool order fails: {tx}"; bal[w[0]] -= int(w[3]); bal[w[2]] += int(w[3])
bal = dict(bal_g); assert bal[B1_TX[1].split()[0]] < int(B1_TX[1].split()[3])   # a swapped order would fail

# signatures of every payment in the pool and in blocks 1, 1B, 2, 3
SIGS = {}
for tx in POOL + B2_TX + B3_TX:
    SIGS[tx] = sign(payer(tx), tx); assert verify(payer(tx), tx, SIGS[tx])

# hashing step of the video: change one character, count how many hash characters change
ha5, hb5 = sha("Riya pays Arif 500"), sha("Riya pays Arif 501")
changed = sum(x != y for x, y in zip(ha5, hb5))

# signing / checking step
MSG = "Riya pays Arif 500"
SIG = SIGS[MSG]
ok_same, ok_changed, ok_wrong_key = verify("Riya", MSG, SIG), verify("Riya", "Riya pays Arif 5000", SIG), verify("Arif", MSG, SIG)
assert ok_same and not ok_changed and not ok_wrong_key

# consensus: a cheater's fake block 1 with "Arif pays Tapan 300" signed by Tapan (not Arif); proof of work is fine
FAKE_TX = "Arif pays Tapan 300"
FAKE_SIG = sign("Tapan", FAKE_TX)
fake_ok = verify("Arif", FAKE_TX, FAKE_SIG); assert not fake_ok
fake = mine(1, g["hash"], b1["time"], [B1_TX[0], FAKE_TX, B1_TX[2], B1_TX[3]]); assert fake["hash"].startswith(TARGET)

# tamper test: 500 -> 5000 inside block 1 (nonce kept), then what it costs to redo blocks 1, 2 and 3
T_TX = ["Riya pays Arif 5000"] + B1_TX[1:]
t_root, _ = merkle(T_TX)
t_header = header(1, g["hash"], b1["time"], t_root, b1["nonce"])
t_hash = sha(t_header)
assert not t_hash.startswith(TARGET) and b2["prev"] == b1["hash"] != t_hash
t_sig_ok = verify("Riya", T_TX[0], SIG); assert not t_sig_ok
r1 = mine(1, g["hash"], b1["time"], T_TX); r2 = mine(2, r1["hash"], b2["time"], B2_TX); r3 = mine(3, r2["hash"], b3["time"], B3_TX)
redo = [{"i": r["i"], "nonce": r["nonce"], "tries": r["tries"], "hash": r["hash"],
         "prev": r["prev"], "time": r["time"], "txs": r["txs"], "root": r["root"], "header": r["header"]} for r in (r1, r2, r3)]
redo_total = sum(r["tries"] for r in redo)

# checks the story relies on
for b in (g, b1, b1b, b2, b3):
    assert b["hash"] == sha(b["header"]) and b["hash"].startswith(TARGET)
    assert not any(t["hash"].startswith(TARGET) for t in b["first_tries"] if t["nonce"] < b["nonce"])
assert g["prev"] == ZEROS and len(b1["tree"]) == 3 and b1["tree"][0][0] == ha5
assert b1["hash"] != b1b["hash"] and b1b["prev"] == g["hash"] and b2["prev"] == b1["hash"] and b3["prev"] == b2["hash"]
assert g["root"] == sha(G_TX[0])                      # one payment: the root is its own fingerprint
def confirmations(chain, b): return len(chain) - chain.index(b)      # the block itself counts as 1 (as in Bitcoin)
assert confirmations(CHAIN[:3], b1) == 2 and confirmations(CHAIN, b1) == 3

# everything the animation 1-02b shows (make_how_it_works_animation.py reads N["how"])
N["how"] = {
    "target": TARGET, "header_format": HEADER_FORMAT,
    "people": {p: {"private": priv_hex(p), "public": pub_hex(p), "address": address(p)} for p in PEOPLE},
    "hash_demo": {"a": "Riya pays Arif 500", "b": "Riya pays Arif 501", "ha": ha5, "hb": hb5, "changed": changed},
    "sign_demo": {"msg": MSG, "sig": SIG, "sig_bytes": len(SIG) // 2, "ok_same": ok_same,
                  "changed_msg": "Riya pays Arif 5000", "ok_changed": ok_changed, "ok_wrong_key": ok_wrong_key},
    "sigs": SIGS, "pool": POOL,
    "genesis": g, "b1": b1, "b1b": b1b, "b2": b2, "b3": b3,
    "balances_after_genesis": bal_g, "order_b1": ORDER_NOTES,
    "balances_after_b1": bal_after_b1, "balances_after_b2": bal_after_b2, "replay_b1": steps_b1,
    "fake": {"tx": FAKE_TX, "sig": FAKE_SIG, "signed_by": "Tapan", "checked_with": "Arif", "ok": fake_ok,
             "nonce": fake["nonce"], "hash": fake["hash"], "root": fake["root"],
             "tries": fake["tries"], "txs": fake["txs"], "prev": fake["prev"], "time": fake["time"], "header": fake["header"]},
    "tamper": {"txs": T_TX, "root": t_root, "hash": t_hash, "sig_ok": t_sig_ok, "redo": redo, "redo_total": redo_total,
               "header": t_header, "nonce": b1["nonce"], "prev": g["hash"], "time": b1["time"]},
    "facts": [{"fact": "Bitcoin's genesis block was mined on 3 January 2009 (by Satoshi Nakamoto, the pen-name)",
               "source": "https://en.bitcoin.it/wiki/Genesis_block", "read": "please check"}],
}

# every block in full, so anyone can rebuild each hash with hashlib (his last check 1, 20 Dec 2026):
# blocks 0, 1, miner B's 1, 2, 3, the fake block 1, the tampered block 1 and the redo of blocks 1, 2, 3
def full(label, b, tries=True):
    return {"label": label, "i": b["i"], "prev": b["prev"], "time": b["time"], "txs": b["txs"], "root": b["root"],
            "nonce": b["nonce"], "tries": b["tries"] if tries else None, "header": b["header"], "hash": b["hash"]}
T_BLOCK = {"i": 1, "prev": g["hash"], "time": b1["time"], "txs": T_TX, "root": t_root, "nonce": b1["nonce"],
           "header": t_header, "hash": t_hash}
ALL_BLOCKS = [full("block 0 (genesis)", g), full("block 1 (miner A, kept in the chain)", b1),
              full("block 1 (miner B, rival; loses the fork)", b1b), full("block 2 (on miner A's block 1)", b2),
              full("block 3 (honest chain grows)", b3), full("fake block 1 (cheat: Arif pays Tapan 300, signed by Tapan)", fake),
              full("tampered block 1 (500 -> 5000, old nonce kept; NOT valid)", T_BLOCK, tries=False),
              full("redo block 1 (tampered payments, mined again)", r1), full("redo block 2 (on the redone block 1)", r2),
              full("redo block 3 (on the redone block 2)", r3)]
for x in ALL_BLOCKS:
    assert sha(x["header"]) == x["hash"] and merkle(x["txs"])[0] == x["root"]
    assert x["header"] == header(x["i"], x["prev"], x["time"], x["root"], x["nonce"])
    assert x["hash"].startswith(TARGET) == (x["tries"] is not None)       # only the tampered block misses the target
assert [r["tries"] for r in (r1, r2, r3)] == [8545, 851, 6791] and redo_total == 16187
N["how"]["all_blocks"] = ALL_BLOCKS


def block_lines(x):
    """Plain-text listing of one block (used by this script and by the animation's numbers file)."""
    tr = f"({x['tries']:,} tries)" if x["tries"] is not None else "(old nonce kept, not mined again)"
    return [f"[{x['label']}]", f"  payments {json.dumps(x['txs'])}", f"  root     {x['root']}",
            f"  nonce    {x['nonce']} {tr}", f"  header   {x['header']}", f"  hash     {x['hash']}"]


# the same chain in the short form the decks, figures and the interactive use
def summary(b):
    return dict(i=b["i"], prev=b["prev"], time=b["time"], txs=b["txs"], root=b["root"], nonce=b["nonce"], tries=b["tries"],
                hash=b["hash"], text=b["header"], head=b["header"].rsplit(" | nonce ", 1)[0],
                tx=b["txs"][0] if len(b["txs"]) == 1 else f"{len(b['txs'])} payments")
N["toy_chain"] = dict(target=TARGET, format=HEADER_FORMAT,
                      note="Teaching example: Riya pays Arif 500 rupees for fish at the Chinsurah market (made-up names). "
                           "Same chain as the animation 1-02b-how-a-blockchain-works.",
                      blocks=[summary(b) for b in CHAIN], balances=bal_after_b3)
B1S = N["toy_chain"]["blocks"][1]                    # block 1: holds "Riya pays Arif 500" (the payment of the unit)
assert B1S["txs"][0] == "Riya pays Arif 500" and sha(B1S["text"]) == B1S["hash"]   # others verify: one hash

# tamper test for the decks (same numbers as the video): 500 -> 5000 inside block 1, nonce unchanged
N["tamper"] = dict(block=1, text=t_header, root=t_root, hash=t_hash, sig_ok=t_sig_ok, redo=redo, redo_tries=redo_total)
assert [r["i"] for r in redo] == [1, 2, 3]            # the redo covers blocks 1, 2 and 3

# difficulty ladder (the interactive's numbers): the same block 1 header text, the check asks for 1..5 leading zeros
def mine_text(head, zeros):
    n = 0
    while not sha(f"{head} | nonce {n}").startswith("0" * zeros): n += 1
    return n, sha(f"{head} | nonce {n}")
ladder = []
for z in range(1, 6):
    n, h = mine_text(B1S["head"], z)
    ladder.append(dict(zeros=z, nonce=n, tries=n + 1, hash=h, expected=16 ** z))
N["ladder"] = ladder
assert ladder[2]["nonce"] == B1S["nonce"] and ladder[2]["hash"] == B1S["hash"]

# first nonce tries for block 1 (shown on the L2 worked-example slide)
N["tries2"] = [dict(nonce=t["nonce"], hash=t["hash"]) for t in b1["first_tries"][:3]]
assert not any(t["hash"].startswith(TARGET) for t in N["tries2"])

# pseudonymous addresses: the same demo addresses as the animation (first 10 hex of SHA-256 of each public key)
N["addresses"] = {p: address(p) for p in PEOPLE}

# L3 worked example: an SKF mark sheet checked by its hash (example record, made up)
MS_REAL = "SKF | Roll 23 | Blockchain GE 5B-05 | Marks 68"
MS_FAKE = "SKF | Roll 23 | Blockchain GE 5B-05 | Marks 88"
N["marksheet"] = dict(real=MS_REAL, fake=MS_FAKE, h_real=sha(MS_REAL), h_fake=sha(MS_FAKE))
assert N["marksheet"]["h_real"] != N["marksheet"]["h_fake"]

# hash avalanche
A_IN, B_IN, C_IN = "Riya pays Arif 500", "riya pays Arif 500", "Riya pays Arif 5000"
ha, hb, hc = sha(A_IN), sha(B_IN), sha(C_IN)
def bits(x, y): return bin(int(x, 16) ^ int(y, 16)).count("1")
def same_hex(x, y): return sum(p == q for p, q in zip(x, y))
N["avalanche"] = dict(a=A_IN, b=B_IN, c=C_IN, ha=ha, hb=hb, hc=hc, bits_ab=bits(ha, hb), bits_ac=bits(ha, hc),
                      same_ab=same_hex(ha, hb), same_ac=same_hex(ha, hc),
                      short=sha("500"), long_in="Riya pays Arif 500 for fish at the Chinsurah market on Sunday morning",
                      long=sha("Riya pays Arif 500 for fish at the Chinsurah market on Sunday morning"))


# proof of stake example: stakes and 1,000 picks (seed 0)
stakes = {"Validator A": 50, "Validator B": 30, "Validator C": 20}
rng = random.Random(0)
picks = {k: 0 for k in stakes}
for _ in range(1000):
    picks[rng.choices(list(stakes), weights=list(stakes.values()))[0]] += 1
N["pos"] = dict(stakes=stakes, picks=picks, rounds=1000, seed=0)
# voting (PBFT-like): n = 4 members tolerate f = 1 faulty; a decision needs 2f + 1 = 3 votes
N["vote"] = dict(n=4, f=1, need=3)

# L1 India tax worked example (example numbers)
buy, sell = 20000, 30000
N["tax"] = dict(buy=buy, sell=sell, gain=sell - buy, tax=round(0.30 * (sell - buy)), tds=round(0.01 * sell),
                loss_other=4000)

# L4 Ganga Jute Co-op (example business, example numbers)
G = dict(weavers=40, bags_each=10, fields=5, parties=["Co-op", "Exporter (Kolkata)", "Shop A (abroad)", "Shop B (abroad)"],
         weeks=8, signoffs=2, old_books=["weaver register (paper)", "co-op accounts (Tally)", "exporter's spreadsheet"])
G["bags_batch"] = G["weavers"] * G["bags_each"]
G["entries_batch"] = G["bags_batch"] * G["fields"]
G["bags_pilot"] = G["bags_batch"] * G["weeks"]
G["typed"], G["counted"] = 400, 380
assert G["bags_batch"] == 400 and G["entries_batch"] == 2000 and G["bags_pilot"] == 3200
N["ganga"] = G

# ============================== Python slides (real output) ==============================
N["py1"] = run('''
from collections import Counter
# one shared notebook page, kept by three people
page = ["new coins to Riya 1000", "Riya pays Arif 500"]
copies = {"Riya": list(page), "Arif": list(page), "Mina": list(page)}
copies["Mina"][1] = "Riya pays Arif 5000"   # one copy secretly edited
# the copies vote: the version most people hold wins
votes = Counter(tuple(c) for c in copies.values())
agreed, n = votes.most_common(1)[0]
for name, c in copies.items():
    print(name, "agrees" if tuple(c) == agreed else "edited -> caught")
print("Accepted:", agreed[1], f"({n} of 3 copies)")
''')
N["py2"] = run('''
import hashlib
def sha(text): return hashlib.sha256(text.encode()).hexdigest()
def root(pays):                         # Merkle root: 4 fingerprints -> 2 -> 1
    h = [sha(p) for p in pays]
    while len(h) > 1: h = [sha(h[k] + h[k + 1]) for k in range(0, len(h), 2)]
    return h[0]
chain = [("2026-12-20 09:50", ["new coins to Riya 1000"]),
         ("2026-12-20 10:00", ["Riya pays Arif 500", "Arif pays Mina 200",
                               "Mina pays Tapan 100", "Tapan pays Riya 50"])]
prev = "0" * 64                         # block 0 (genesis) has no parent
for i, (time, pays) in enumerate(chain):
    head, n = f"block {i} | prev {prev} | time {time} | root {root(pays)}", 0
    while not sha(f"{head} | target 000 | nonce {n}").startswith("000"): n += 1
    prev = sha(f"{head} | target 000 | nonce {n}")      # the next block points here
    print(f"block {i}: nonce {n:>4} ({n + 1:>4} tries)  hash {prev[:16]}...")
''')
N["py3"] = run('''
import hashlib
def sha(text): return hashlib.sha256(text.encode()).hexdigest()
a = sha("Riya pays Arif 500")
b = sha("riya pays Arif 500")          # one letter changed: R -> r
print("R:", a[:32] + "...")
print("r:", b[:32] + "...")
same = sum(x == y for x, y in zip(a, b))
changed = bin(int(a, 16) ^ int(b, 16)).count("1")
print("hex letters still equal:", same, "of 64")
print("bits changed:", changed, "of 256")
''')
N["py4"] = run('''
import hashlib
def sha(text): return hashlib.sha256(text.encode()).hexdigest()
record = "Ganga Jute batch 17: 400 bags"   # typed at the co-op
stamp = sha(record)                        # fingerprint kept on the chain
# months later the shop abroad checks the record
same = sha(record) == stamp
print("Chain check:", "record unchanged" if same else "record edited")
counted = 380                              # bags actually in the truck
print("Record says 400, truck has", counted)
print("Chain is right about the record; the record is wrong by", 400 - counted)
''')
assert "Mina edited -> caught" in N["py1"]["out"]
assert N["py2"]["out"].splitlines() == [f"block {b['i']}: nonce {b['nonce']:>4} ({b['tries']:>4} tries)  hash {b['hash'][:16]}..." for b in (g, b1)]
assert str(N["avalanche"]["bits_ab"]) in N["py3"]["out"]

json.dump(N, open(os.path.join(HERE, "u1_numbers.json"), "w"), indent=1, ensure_ascii=False)
json.dump(N["how"], open(os.path.join(HERE, "how_numbers.json"), "w"), indent=1)   # copy of N["how"] (same numbers)
if __name__ == "__main__":
    for b in CHAIN: print(f"block {b['i']}: nonce {b['nonce']:>5} ({b['tries']} tries) hash {b['hash'][:16]}  {b['txs']}")
    print("block 1B nonce", b1b["nonce"], b1b["hash"][:16], " fake nonce", fake["nonce"], fake["hash"][:16], "fake sig ok", fake_ok)
    print("tamper hash", t_hash[:16], "redo", [(r["i"], r["tries"]) for r in redo], "total", redo_total, "sig ok", t_sig_ok)
    print("ladder", [(l["zeros"], l["tries"]) for l in ladder])
    print("hash demo changed", changed, "of 64; sig", SIG[:16], len(SIG) // 2, "bytes")
    print("avalanche bits", N["avalanche"]["bits_ab"], N["avalanche"]["bits_ac"], "same hex", N["avalanche"]["same_ab"])
    print("addresses", N["addresses"], "balances after block 3", bal_after_b3)
    print("pos", picks)
    for k in ("py1", "py2", "py3", "py4"): print("----", k); print(N[k]["out"])
    print("---- every block in full (SHA-256 of the header line = the hash line; root = Merkle root of the payments)")
    for x in ALL_BLOCKS: print("\n".join(block_lines(x)))
    print("---- redo work to hide the 5000 edit: " + " + ".join(f"{r['tries']:,}" for r in redo) + f" = {redo_total:,} tries")
