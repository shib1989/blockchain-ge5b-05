"""verify_1-02b_numbers.py — check the printed numbers of the animation 1-02b "how a blockchain works".

Reads ../1-02b-how-a-blockchain-works-animation-numbers.txt (the file a reader sees) and, with Python's hashlib only:
- re-hashes every printed header line and checks it gives the printed hash line;
- rebuilds every Merkle root from the printed payments and checks the printed root (and that the header holds it);
- checks the nonce in the header, the tries (= nonce + 1), the target "000" (only the tampered block misses it);
- checks the links: block 1 -> block 0, block 2 -> block 1, block 3 -> block 2, miner B and the fake block -> block 0,
  the redo blocks 1 -> 2 -> 3 linked to each other, and the redo total 8,545 + 851 + 6,791 = 16,187 tries.
Run (from 04_visuals/code): python3 verify_1-02b_numbers.py
"""
import hashlib, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(HERE, "..", "1-02b-how-a-blockchain-works-animation-numbers.txt")


def sha(text): return hashlib.sha256(text.encode()).hexdigest()


def merkle_root(payments):
    level = [sha(p) for p in payments]
    while len(level) > 1: level = [sha(level[k] + level[k + 1]) for k in range(0, len(level), 2)]
    return level[0]


lines = open(TXT).read().splitlines()
start = lines.index(next(l for l in lines if l.startswith("Every block in full")))
blocks, cur = [], None
for l in lines[start:]:
    if l.startswith("[") and l.endswith("]"): cur = {"label": l[1:-1]}; blocks.append(cur)
    elif cur is not None and l.startswith("  ") and l[2:].split(" ", 1)[0] in ("payments", "root", "nonce", "header", "hash"):
        key, val = l[2:].split(" ", 1); cur[key] = val.strip()
assert len(blocks) == 10, f"expected 10 blocks, found {len(blocks)}"

for b in blocks:
    pays = json.loads(b["payments"])
    head = b["header"]
    f = dict(re.findall(r"(block|prev|time|root|target|nonce) ([^|]+?)(?: \||$)", head))
    assert sha(head) == b["hash"], f"hash does not match the header: {b['label']}"
    assert merkle_root(pays) == b["root"] == f["root"], f"Merkle root wrong: {b['label']}"
    nonce = int(b["nonce"].split()[0]); assert int(f["nonce"]) == nonce and f["target"] == "000"
    m = re.search(r"\(([\d,]+) tries\)", b["nonce"])
    if m:
        assert int(m.group(1).replace(",", "")) == nonce + 1 and b["hash"].startswith("000"), b["label"]
        assert not any(sha(head.rsplit(" | nonce ", 1)[0] + f" | nonce {n}").startswith("000") for n in range(nonce)), \
            f"an earlier nonce already works: {b['label']}"
    else:
        assert "tampered" in b["label"] and not b["hash"].startswith("000")
    b["prev"] = f["prev"]
    print(f"OK  {b['label']:<62} nonce {nonce:>5}  hash {b['hash'][:16]}…")

g, b1, b1b, b2, b3, fake, tam, r1, r2, r3 = blocks
assert g["prev"] == "0" * 64
assert b1["prev"] == b1b["prev"] == fake["prev"] == tam["prev"] == r1["prev"] == g["hash"]
assert b2["prev"] == b1["hash"] and b3["prev"] == b2["hash"]
assert r2["prev"] == r1["hash"] and r3["prev"] == r2["hash"] and b2["prev"] != tam["hash"]
redo = [int(re.search(r"\(([\d,]+) tries\)", r["nonce"]).group(1).replace(",", "")) for r in (r1, r2, r3)]
total_line = next(l for l in lines if l.startswith("Redo work"))
assert redo == [8545, 851, 6791] and sum(redo) == 16187 and "= 16,187 tries" in total_line
print(f"OK  links 0 <- 1 <- 2 <- 3; rival, fake, tampered and redo block 1 point to block 0; redo 1 <- 2 <- 3")
print(f"OK  redo work {redo[0]:,} + {redo[1]:,} + {redo[2]:,} = {sum(redo):,} tries")
print(f"all {len(blocks)} blocks verified with hashlib")
