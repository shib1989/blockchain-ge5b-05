"""u5_numbers.py — every number used on the Unit V slides (Lectures 17-19) and the real output of each Python slide.

Blockchain (GE 5B-05) · Unit V · The future of blockchain.
Writes u5_numbers.json next to this file. make_u5_figs.py, make_slides.js and the interactive page read it,
so no number is typed by hand on a slide.

Two kinds of numbers:
  1. FACTS: real-world facts (dates, amounts, rules). Each has its source URL and the date it was read.
     Facts change: the slides say "as of" the date of the source.
  2. Example numbers for the made-up "Ganga Jute Co-op" (40 jute-bag weavers in Hooghly, an example business)
     and for small teaching sums. Every slide that uses them says "example numbers".
Run: python3 u5_numbers.py
"""
import io, json, os, contextlib, textwrap, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
READ = "19 Dec 2026"
READ2 = "20 Dec 2026"     # facts re-checked or added after his review
N = {"read_on": READ}


def run(code):
    """Run a Python slide's code exactly as shown and keep what it prints."""
    code = textwrap.dedent(code).strip("\n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return {"code": code, "out": buf.getvalue().rstrip("\n")}


# =============================== FACTS (real world, sourced) ===============================
FACTS = [
    # key, fact (plain words), number, source URL, date read
    # ---- L17 emerging uses
    ("err", "RBI retail digital rupee pilot (e₹-R) began 1 Dec 2022 (4 cities, 4 banks first); wholesale pilot (e₹-W) "
            "began 1 Nov 2022 with 9 banks",
     "1 Dec 2022 / 1 Nov 2022",
     "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54773 ; "
     "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616", READ),
    ("er_retail", "RBI Handbook of Statistics on Indian Economy, Table 152 'eRupee in Circulation' (dated 31 Jul 2026): "
                  "retail e-rupee (e₹-R) in circulation Rs 234.04 crore (2023-24), Rs 1,016.50 crore (2024-25), "
                  "Rs 771.66 crore (2025-26); one measure (retail) for all three years. Wholesale e₹ was Rs 0.08 crore in "
                  "2023-24 and nil after",
     "234.04 / 1,016.50 / 771.66 crore (retail)",
     "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23977", READ2),
    ("er_2025", "RBI Annual Report 2024-25 (news report): retail pilot at 17 banks and 60 lakh users (end-March 2025)",
     "17 banks; 60 lakh users",
     "https://www.deccanherald.com/business/e-rupee-in-circulation-grows-to-rs-1k-cr-rbi-exploring-cross-border-cbdc-pilots-3562394", READ),
    ("er_2026", "RBI Annual Report 2025-26: retail e-rupee in circulation Rs 771.66 crore on 31 March 2026, down from "
                "Rs 1,016.46 crore (a 24% fall); RBI plans cross-border pilots and wider use in benefit transfers in 2026-27",
     "771.66 crore (-24%)",
     "https://www.business-standard.com/finance/news/rbi-cross-border-cbdc-pilots-digital-currency-2026-27-126052900721_1.html ; "
     "https://www.inkl.com/news/retail-central-bank-digital-currency-in-circulation-falls-by-24-in-fy26", READ),
    ("buidl", "BlackRock launched its first tokenised fund, BUIDL (USD Institutional Digital Liquidity Fund), on Ethereum on "
              "20 March 2024; it holds cash, US Treasury bills and repurchase agreements; Securitize is the transfer agent "
              "and tokenisation platform",
     "20 Mar 2024",
     "https://www.nasdaq.com/press-release/blackrock-launches-its-first-tokenized-fund-buidl-on-the-ethereum-network-2024-03-20", READ),
    ("vc2", "W3C made Verifiable Credentials 2.0 a W3C Recommendation (web standard) on 15 May 2025: a digital certificate "
            "whose claims anyone can check, e.g. a university degree or a driving licence",
     "15 May 2025",
     "https://www.w3.org/press-releases/2025/verifiable-credentials-2-0", READ),
    ("nbf_use", "PIB backgrounder 24 Oct 2025: more than 34 crore documents verified on MeitY's National Blockchain Framework "
                "(as of 21 Oct 2025); framework launched 4 Sep 2024",
     "34 crore documents",
     "https://pib.gov.in/PressReleasePage.aspx?PRID=2182023 ; https://pib.gov.in/PressReleasePage.aspx?PRID=2051934", READ),
    ("carrefour", "Carrefour (France) launched what it called Europe's first food blockchain on 7 Mar 2018: free-range "
                  "Auvergne chickens first; a QR code on the pack shows where the bird was reared, its feed and more; "
                  "eight product lines planned by the end of 2018 (eggs, cheese, milk, oranges, tomatoes, salmon, beef)",
     "7 Mar 2018; 8 product lines",
     "https://www.esmmagazine.com/supply-chain/carrefour-unveils-europes-first-food-blockchain-56730", READ2),
    ("walmart", "Walmart with IBM on Hyperledger Fabric: tracing where a mango came from took about 7 days before, "
                "2.2 seconds after",
     "7 days -> 2.2 s",
     "https://lfdecentralizedtrust.org/case-studies/walmart-case-study", READ),
    ("mango", "Mango Markets (Oct 2022): a trader pushed up the price feed of the MNGO token and borrowed against the "
              "fake value; CFTC press release 9 Jan 2023",
     "over USD 110 million taken",
     "https://www.cftc.gov/PressRoom/PressReleases/8647-23", READ),
    ("nft95", "dappGambl study (Sept 2023): 69,795 of 73,257 NFT collections had a market value of 0 ether, "
              "about 95%; about 23 million people held them",
     "95% of 73,257",
     "https://www.digitalmusicnews.com/2023/09/21/nft-prices-september-2023-study/", READ),
    ("dencun", "Ethereum's Dencun upgrade went live 13 March 2024 (13:55 UTC): EIP-4844 adds cheap temporary data 'blobs' "
               "(kept about 18 days) for rollups, which lowers layer-2 fees",
     "13 Mar 2024",
     "https://ethereum.org/roadmap/dencun/", READ),
    # ---- L18 risks and fixes
    ("btc_energy", "Cambridge Centre for Alternative Finance study (28 Apr 2025): Bitcoin mining uses about 138 TWh of "
                   "electricity a year, about 0.5% of the world's; 52.4% from sustainable sources",
     "138 TWh; 0.5%; 52.4%",
     "https://www.jbs.cam.ac.uk/2025/cambridge-study-sustainable-energy-rising-in-bitcoin-mining/", READ),
    ("merge", "Ethereum moved from proof of work to proof of stake (The Merge) on 15 Sep 2022; energy use fell by "
              "about 99.95%",
     "15 Sep 2022; -99.95%",
     "https://ethereum.org/content/roadmap/merge/index.md", READ),
    ("btc_tps", "Bitcoin throughput: the best known earlier bound for average throughput was 7 transactions per second; "
                "the paper's own theoretical upper bound is 27 (Georgiadis, IACR ePrint 2019/416)",
     "about 7 per second",
     "https://eprint.iacr.org/2019/416", READ),
    ("upi_nov26", "UPI payments in November 2026 (NPCI data, news report)",
     "24.72 billion in the month",
     "https://inc42.com/buzz/upi-transactions-fall-2-9-mom-to-24-72-bn-in-november/", READ),
    ("pqc", "NIST released its first three post-quantum standards on 13 Aug 2024: FIPS 203 (ML-KEM, key setup), "
            "FIPS 204 (ML-DSA, digital signatures) and FIPS 205 (SLH-DSA, backup signatures); NIST warns quantum "
            "computers could break today's public-key encryption",
     "13 Aug 2024",
     "https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards", READ),
    ("tax30", "India: income from transfer of a VDA (virtual digital asset) taxed at a flat 30% (section 115BBH, Finance "
              "Act 2022); 1% TDS on transfers (section 194S, from 1 Jul 2022)",
     "30%; 1%",
     "https://www.incometaxindia.gov.in/w/section-115bbh ; https://www.incometaxindia.gov.in/w/section-194s", READ),
    ("fiu", "VDA service providers brought under the anti-money-laundering law PMLA in March 2023; must register with "
            "FIU-IND (Financial Intelligence Unit-India)",
     "March 2023",
     "https://pib.gov.in/PressReleasePage.aspx?PRID=1991372", READ),
    ("nolaw", "As of Dec 2026 India is yet to introduce a dedicated law for crypto (Inc42 news report, 17 Dec 2026: "
              "a parliamentary panel chief says India should hold off on legalising crypto)",
     "no full law (Dec 2026)",
     "https://inc42.com/buzz/india-should-hold-off-on-legalising-crypto-parl-panel-chief/", READ2),
    ("mica", "EU MiCA (Markets in Crypto-Assets Regulation) applies from 30 Dec 2024",
     "30 Dec 2024",
     "https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-149-entry-force-and-application", READ),
    ("scams", "Chainalysis estimate (reported 14 Jan 2026): crypto scams caused over USD 17 billion of losses in 2025, "
              "a record; impersonation scams grew more than 1,400% in a year",
     "USD 17 billion; +1,400%",
     "https://decrypt.co/354624", READ),
    ("ronin", "Ronin bridge (Axie Infinity game network) hacked on 23 Mar 2022, found 29 Mar 2022: stolen keys forged "
              "withdrawals; about USD 625 million taken. The attacker controlled 5 of the 9 validator keys, the "
              "number needed to approve",
     "USD 625 million; 5 of 9 keys",
     "https://techcrunch.com/2022/03/29/axie-infinitys-ronin-network-suffers-%e2%89%88625m-exploit-in-largest-defi-hack-to-date ; "
     "https://halborn.com/explained-the-ronin-hack-march-2022/", READ),
    # ---- L19 (criteria and rules recalled from earlier units)
    ("wust", "Wüst & Gervais, 'Do you need a Blockchain?' (IEEE CVCBT 2018): store state? several writers? an always-online "
             "trusted third party? writers known? all writers trusted? public verifiability?",
     "6 questions",
     "https://eprint.iacr.org/2017/375 (paper)", READ),
    ("pbft", "PBFT (practical Byzantine fault tolerance), Castro & Liskov, OSDI 1999: n = 3f + 1 members tolerate f faulty",
     "3f + 1",
     "Castro & Liskov, Practical Byzantine Fault Tolerance, OSDI 1999 (pmg.csail.mit.edu/papers/osdi99.pdf)", READ),
    ("dpdp12", "Digital Personal Data Protection Act 2023, section 12: right to correction and erasure of personal data",
     "sec. 12",
     "https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf", READ),
]
N["facts"] = [dict(key=k, fact=f, number=n, source=s, read=d) for k, f, n, s, d in FACTS]

# =============================== L17 numbers ===============================
# one measure for all three bars: RETAIL e₹ (e₹-R) in circulation, end of March (RBI Handbook, Table 152)
ER = dict(years=["Mar 2024", "Mar 2025", "Mar 2026"], crore=[234.04, 1016.50, 771.66], measure="retail e₹ (e₹-R) in circulation")
ER["growth_x"] = round(ER["crore"][1] / ER["crore"][0], 1)          # 4.3x
ER["fall_pct"] = round(100 * (ER["crore"][1] - ER["crore"][2]) / ER["crore"][1])   # 24%
assert ER["growth_x"] == 4.3 and ER["fall_pct"] == 24
N["erupee"] = ER

# the eight emerging areas: status (as read) and the earlier unit each one builds on
N["areas"] = [
    dict(name="Digital rupee", status="live pilot", unit="Unit I, IV", note="RBI e₹ pilot\nsince Dec 2022"),
    dict(name="Tokenised assets", status="growing", unit="Unit III", note="BlackRock BUIDL\nfund, Mar 2024"),
    dict(name="Digital identity", status="growing", unit="Unit I", note="W3C credentials\nstandard, May 2025"),
    dict(name="Supply chain", status="in use", unit="Unit II", note="Carrefour chicken\nwith farm QR, 2018"),
    dict(name="DeFi (code finance)", status="risky", unit="Unit III, IV", note="Mango Markets\nhack, Oct 2022"),
    dict(name="NFTs", status="shrank", unit="Unit III", note="95% of collections\nnow worth zero"),
    dict(name="Layer-2 scaling", status="growing", unit="Unit I", note="Ethereum Dencun\nupgrade, Mar 2024"),
    dict(name="AI + IoT links", status="early idea", unit="Unit II", note="no large-scale\nproof yet"),
]

# tokenising one warehouse stock (example numbers)
TOK = dict(value=1000000, tokens=1000)
TOK["per"] = TOK["value"] // TOK["tokens"]
TOK["buy"] = 5
TOK["buy_value"] = TOK["buy"] * TOK["per"]
assert TOK["per"] == 1000 and TOK["buy_value"] == 5000
N["tok"] = TOK

# layer-2 batching (example numbers)
L2 = dict(payments=1000, fee_main=100)
L2["fee_each"] = L2["fee_main"] / L2["payments"]
assert L2["fee_each"] == 0.1
N["l2"] = L2

# Ganga Jute Co-op: which future areas fit? scores 1-5 (example numbers)
FIT_CRIT = ["many parties share it", "buyers need proof", "ready to use now"]
FIT = [("Supply chain", [5, 5, 4]), ("Digital certificates", [4, 4, 4]), ("Digital rupee", [3, 2, 3]),
       ("Layer-2", [2, 2, 3]), ("Tokenised assets", [2, 2, 2]), ("NFTs", [1, 1, 2])]
N["fit"] = dict(criteria=FIT_CRIT, rows=[dict(name=n, s=s, total=sum(s)) for n, s in FIT])
assert N["fit"]["rows"][0]["total"] == 14

# L17 Python: check a certificate by its fingerprint (hashlib)
N["py17"] = run('''
import hashlib
def sha(text): return hashlib.sha256(text.encode()).hexdigest()
cert = "SKF | Roll 23-CS-041 | Blockchain GE 5B-05 | Grade A"
on_chain = sha(cert)          # the college keeps only this fingerprint
print("Stored fingerprint:", on_chain[:20] + "...")
# two copies reach an employer
for copy in [cert, cert.replace("Grade A", "Grade O")]:
    ok = sha(copy) == on_chain
    print(copy[-7:], "->", "genuine" if ok else "edited, reject")
print("On chain:", len(on_chain), "hex letters, no personal data")
''')
assert "Grade A -> genuine" in N["py17"]["out"] and "Grade O -> edited, reject" in N["py17"]["out"]

# =============================== L18 numbers ===============================
upi_month = 24.72e9
secs = 30 * 24 * 3600
N["scale"] = dict(upi_month_bn=24.72, upi_per_sec=round(upi_month / secs), btc_per_sec=7)
N["scale"]["ratio"] = round(N["scale"]["upi_per_sec"] / 7)
assert N["scale"]["upi_per_sec"] == 9537
N["energy"] = dict(eth_before=100, eth_after=0.05, btc_twh=138, btc_share=0.5, btc_green=52.4)

# risk scores for the co-op: likelihood x impact, 1-5 each (example numbers), before and after the fix
RISKS = [
    # name, fix, (L, I) before, (L, I) after
    ("Energy use", "permissioned voting, no mining", (4, 2), (1, 2)),
    ("Too slow / costly", "batch records (layer-2 idea)", (3, 3), (2, 2)),
    ("Quantum threat", "plan move to NIST signatures", (1, 5), (1, 3)),
    ("Rules change", "no token; follow FIU and tax rules", (3, 4), (2, 2)),
    ("Scams on members", "train weavers; never share keys", (4, 4), (2, 3)),
    ("Bridge / link hack", "no bridge; more keys to approve", (2, 5), (1, 4)),
]
def band(score):                       # same bands as Unit IV, Lecture 13
    return "High" if score >= 15 else ("Medium" if score >= 5 else "Low")
N["risks"] = [dict(name=n, fix=f, before=b, after=a, sb=b[0] * b[1], sa=a[0] * a[1], band=band(b[0] * b[1]),
                   band_after=band(a[0] * a[1])) for n, f, b, a in RISKS]
assert [r["band"] for r in N["risks"]].count("High") == 1          # only scams (16) is High before the fixes
assert all(r["band_after"] != "High" for r in N["risks"])
N["risk_total"] = dict(before=sum(r["sb"] for r in N["risks"]), after=sum(r["sa"] for r in N["risks"]))
assert N["risk_total"]["before"] == 8 + 9 + 5 + 12 + 16 + 10

# L18 Python: batch 1,000 payments into one fingerprint (layer-2 idea, hashlib)
N["py18"] = run('''
import hashlib
def sha(text): return hashlib.sha256(text.encode()).hexdigest()
pays = [f"payment {i}: Riya pays Arif 500" for i in range(1, 1001)]
summary = sha("".join(pays))       # one line goes on the main chain
print("Payments off chain:", len(pays))
print("Summary on chain:  ", summary[:20] + "...")
fee_main = 100                     # rupees for one main-chain entry
print("Fee per payment: Rs", fee_main / len(pays))
pays[499] = "payment 500: Riya pays Arif 5000"   # one edit
print("After one edit, summary same?", sha("".join(pays)) == summary)
''')
assert "Fee per payment: Rs 0.1" in N["py18"]["out"] and "summary same? False" in N["py18"]["out"]

# =============================== L19 numbers ===============================
# one batch of the co-op (same batch as Unit I: batch 17, 400 bags)
B = dict(batch=17, bags=400, weavers=40, bags_each=10, pay_bag=120, floor=110)
B["pay_weaver"] = B["bags_each"] * B["pay_bag"]
B["pay_total"] = B["bags"] * B["pay_bag"]
assert B["bags"] == B["weavers"] * B["bags_each"] and B["pay_weaver"] == 1200 and B["pay_total"] == 48000
N["batch"] = B
# validators: PBFT style n = 3f + 1
V = dict(names=["Co-op office", "Kolkata exporter", "Auditor", "Weavers' rep."], f=1)
V["n"] = 3 * V["f"] + 1
assert V["n"] == len(V["names"]) == 4
N["validators"] = V
# Wüst & Gervais walk for the co-op
N["wg_walk"] = [["Need to store records?", "Yes"], ["Several writers?", "Yes: co-op, exporter, auditor"],
                ["One always-online party all trust?", "No"], ["Writers known?", "Yes"],
                ["All writers trust each other?", "No"], ["Outsiders must check?", "Yes: shops abroad"]]
N["wg_result"] = "permissioned, readable by buyers (consortium)"

# peer-review rubric: 5 criteria x 0-2 points
N["rubric"] = [["Problem and users clear", "vague", "named users", "users + numbers"],
               ["Needs a blockchain? (Unit II)", "not checked", "some questions", "all 6 questions"],
               ["On / off chain split (Unit I)", "personal data on", "mixed", "only fingerprints"],
               ["Who validates (Unit I, IV)", "nobody named", "one party", "3f+1 named"],
               ["Risks and fixes (L18)", "none", "1-2 risks", "3+ risks with fixes"]]
N["rubric_max"] = 2 * len(N["rubric"])
N["workshop"] = [["0-10 min", "Recap: five units on one page"], ["10-35 min", "Fill the canvas, draw 3 screens"],
                 ["35-50 min", "Swap with a team; score with the rubric"], ["50-60 min", "Two teams present; wrap-up"]]

# L19 Python: a toy chain of co-op batch records (hashlib)
N["py19"] = run('''
import hashlib
def sha(t): return hashlib.sha256(t.encode()).hexdigest()
recs = [f"batch {b}: paid 48000" for b in (15, 16, 17)]
chain, prev = [], "0" * 64
for rec in recs:
    prev = sha(prev + rec)        # locks the record before
    chain.append([rec, prev])
chain[1][0] = "batch 16: paid 40000"   # pay cut
prev = "0" * 64
for rec, h in chain:              # the shop re-checks
    prev = sha(prev + rec)
    print(rec[:8], "ok" if prev == h else "BROKEN")
''')
assert "batch 16 BROKEN" in N["py19"]["out"] and "batch 17 BROKEN" in N["py19"]["out"]

json.dump(N, open(os.path.join(HERE, "u5_numbers.json"), "w"), indent=1, ensure_ascii=False)
print("facts", len(N["facts"]), "| e-rupee", ER, "| scale", N["scale"], "| risk", N["risk_total"])
for k in ("py17", "py18", "py19"): print("----", k); print(N[k]["out"])
