"""prototype_logic.py — the design checks of the paper-prototype page, in Python.
The page 5-19-paper-prototype-interactive.html runs the same rules in JavaScript; check_interactive.js
compares both on three designs. Rules: Wüst & Gervais (2018) six questions (Unit II), the chain types (Unit I),
privacy and the right to erasure (Unit I), energy (Lecture 18), tax on tokens (Unit IV)."""

WARN = {
    "ONE_WRITER": "Only one party writes: an ordinary database is enough (Unit II).",
    "TRUSTED_PARTY": "One always-online party everyone trusts already exists: use its system (Unit II).",
    "ALL_TRUSTED": "All writers trust each other: a shared database is enough (Unit II).",
    "CHAIN_TYPE": "Chain type does not match the answers above (Unit I, Unit II).",
    "PRIVACY": "Names or phone numbers on chain cannot be erased later (DPDP Act, sec. 12). Keep them off chain.",
    "FILES": "Photos or files on chain are slow and costly. Store only their fingerprint.",
    "EMPTY": "Nothing useful goes on chain. Add fingerprints or amounts.",
    "ENERGY": "Mining (proof of work) among known members wastes energy (Lecture 18). Use a vote.",
    "ONE_BOSS": "One admin approves everything: that is a central database, not a blockchain.",
    "OPEN_VOTE": "A vote needs known members; a public chain cannot vote this way.",
    "TOKEN": "A token brings 30% tax and 1% TDS in India, and price swings (Unit IV). Keep it only if it adds value.",
}


def recommend(c):
    """Return (need_blockchain, recommended_type, early_warning_or_None) from the six questions."""
    if c["writers"] == "one":
        return False, "ordinary database", "ONE_WRITER"
    if c["trustedParty"]:
        return False, "the trusted party's system", "TRUSTED_PARTY"
    if not c["writersKnown"]:
        return True, "public", None
    if c["allTrusted"]:
        return False, "shared database", "ALL_TRUSTED"
    return True, ("consortium" if c["outsidersCheck"] else "private"), None


def evaluate(c):
    need, rec, w0 = recommend(c)
    w = []
    if w0:
        w.append(w0)
    if need and c["chain"] != rec:
        w.append("CHAIN_TYPE")
    oc = c["onchain"]
    if oc["personal"]:
        w.append("PRIVACY")
    if oc["files"]:
        w.append("FILES")
    if not (oc["fingerprints"] or oc["amounts"]):
        w.append("EMPTY")
    if c["consensus"] == "pow" and c["writersKnown"]:
        w.append("ENERGY")
    if c["consensus"] == "admin":
        w.append("ONE_BOSS")
    if c["consensus"] == "vote" and c["chain"] == "public":
        w.append("OPEN_VOTE")
    if c["token"]:
        w.append("TOKEN")
    return {"need": need, "recommended": rec, "warnings": w, "ready": len(w) == 0}


def base(**kw):
    c = dict(writers="several", trustedParty=False, writersKnown=True, allTrusted=False, outsidersCheck=True,
             chain="consortium", onchain=dict(fingerprints=True, amounts=True, personal=False, files=False),
             consensus="vote", token=False)
    c.update(kw)
    return c


# the three designs used on the slides and in the check
CASES = {
    "ganga": base(),
    "certificates": base(writers="one", chain="private", outsidersCheck=True),
    "rushed": base(chain="public", consensus="pow", token=True,
                   onchain=dict(fingerprints=False, amounts=True, personal=True, files=True)),
}

if __name__ == "__main__":
    import json
    print(json.dumps({k: evaluate(v) for k, v in CASES.items()}))
