"""u2_numbers.py — every number used in Blockchain (GE 5B-05) Unit II (Lectures 5-8), and the real output of
each Python slide. Writes u2_numbers.json next to this file; make_u2_figs.py, make_slides.js, the interactive and
its node check read it, so no number is typed by hand.

Running business case: "Ganga Jute Co-op" (a made-up teaching example): 40 jute-bag weavers in Hooghly selling
through a Kolkata exporter to shops abroad that want proof of origin and fair pay. All co-op numbers are
EXAMPLE NUMBERS and every slide that shows them says so.
Real-world facts: FACTS table below, each with its source and the date read.
Run: python3 u2_numbers.py   (CPU, about 1 second)
"""
import io, json, os, contextlib, textwrap, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
READ = "2026-12-19"
READ2 = "2026-12-20"   # facts added or re-checked after the teacher's review
N = {}


def run(code):
    """Run a Python slide's code exactly as shown and keep what it prints."""
    code = textwrap.dedent(code).strip("\n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return {"code": code, "out": buf.getvalue().rstrip("\n")}


# ============================== real-world facts (sourced) ==============================
FACTS = [
    # key, fact, number, source, date read
    ("walmart_trace", "Walmart's mango pilot (with IBM, on Hyperledger Fabric): finding the farm of a mango pack",
     "about 7 days before, 2.2 seconds after; pilots announced Oct 2016",
     "https://lfdecentralizedtrust.org/case-studies/walmart-case-study", READ),
    ("iansiti", "Iansiti & Lakhani, 'The Truth About Blockchain', Harvard Business Review, Jan-Feb 2017: blockchain is "
     "'not a disruptive technology' but 'a foundational technology'; framework axes novelty x complexity (coordination); "
     "quadrants single use (bitcoin payments), localization (private ledgers for financial transactions), "
     "substitution (retailer gift cards based on bitcoin), transformation (self-executing smart contracts)",
     "Jan-Feb 2017", "https://enterprisersproject.com/sites/default/files/the_truth_about_blockchain.pdf (HBR reprint R1701J)", READ),
    ("christensen", "Sustaining vs disruptive innovation: Christensen, The Innovator's Dilemma (Harvard Business School Press, 1997)",
     "1997", "book (named in Iansiti & Lakhani 2017)", READ),
    ("wust", "Wust & Gervais, 'Do you need a Blockchain?', 2018 Crypto Valley Conference on Blockchain Technology (CVCBT); "
     "flowchart: store state? multiple writers? always-online trusted third party? all writers known? all writers trusted? "
     "public verifiability? -> database / permissionless / public permissioned / private permissioned; Table I: throughput "
     "low / high / very high, latency slow / medium / fast (permissionless / permissioned / central database)",
     "2018", "https://eprint.iacr.org/2017/375 ; https://discovery.ucl.ac.uk/10182342/1/2017-375.pdf", READ),
    ("asx", "ASX (Australian stock exchange) stopped its blockchain-based CHESS replacement after an Accenture review; "
     "write-off A$245-255 million before tax", "Nov 2022, A$245-255m",
     "https://www.itnews.com.au/news/asx-axes-blockchain-based-core-replacement-587904", READ),
    ("wetrade", "we.trade, a bank-owned blockchain trade-finance platform (12 banks set it up in 2017, built on "
     "Hyperledger, commercial launch 2019), was shutting down; liquidator proposed", "June 2022, 12 banks",
     "https://www.fintechfutures.com/blockchain-crypto-digital-assets/blockchain-based-trade-finance-platform-we-trade-shuts-shop", READ),
    ("steam", "Steam (Valve) stopped accepting bitcoin: fees rose from about 20 US cents to about 20 US dollars, and the "
     "price swung", "6 Dec 2017", "https://www.engadget.com/2017/12/06/steam-no-longer-accepts-bitcoin/", READ),
    ("furlonger", "Furlonger & Uzureau (2019): five elements (distribution, encryption, immutability, tokenization, "
     "decentralization); spectrum blockchain-inspired (first 3 elements) -> blockchain-complete (all 5) -> enhanced "
     "(plus AI, IoT, identity)", "5 elements, 3-stage spectrum",
     "Furlonger & Uzureau, The Real Business of Blockchain (HBR Press 2019); summary read at "
     "https://blog.irvingwb.com/blog/2020/10/the-real-business-of-blockchain.html", READ),
    ("mit", "MIT issued blockchain-verifiable digital diplomas (Blockcerts, Bitcoin blockchain) to 111 graduates in a "
     "2017 pilot; employers check a diploma online without calling the registrar", "111 graduates, 2017",
     "https://news.mit.edu/2017/mit-debuts-secure-digital-diploma-using-bitcoin-blockchain-technology-1017", READ),
    ("ibbic", "15 Indian banks formed IBBIC (Indian Banks' Blockchain Infrastructure Co.) to digitise letters of credit "
     "on blockchain", "15 banks, 2021",
     "https://www.fintechfutures.com/blockchain-crypto-digital-assets/major-indian-banks-join-trade-finance-blockchain-project-ibbic", READ),
    ("ibdic", "IBBIC is now IBDIC (Indian Banks' Digital Infrastructure Company), 18 banks; a Lok Sabha answer says it is "
     "scoping domestic letters of credit on blockchain, so the deck calls it a planned use, not a live system",
     "18 banks, scoping", "https://eparlib.nic.in/bitstream/123456789/2972522/1/AU209.pdf", READ2),
    ("dlr", "Broadridge DLR (Distributed Ledger Repo): banks settle repo trades (short loans backed by bonds) on a shared "
     "ledger; average $385 billion a day in October 2025, up 492% from $65 billion a day in October 2024",
     "$385 bn a day (Oct 2025) vs $65 bn (Oct 2024)",
     "https://www.nasdaq.com/press-release/broadridges-distributed-ledger-repo-platform-processes-385-billion-average-daily "
     "(Broadridge press release, 10 Nov 2025)", READ2),
    ("georgia", "Georgia's National Agency of Public Registry and Bitfury: land-title document hashes published to the "
     "Bitcoin blockchain; MOUs April 2016 and Feb 2017", "2016-2017",
     "https://www.newamerica.org/insights/blockchain-for-property-rights-georgia/", READ),
    ("estonia", "Estonian E-Health Foundation project (2016) uses blockchain to protect the activity logs of health "
     "records", "2016", "https://e-estonia.com/blockchain-healthcare-estonian-experience/", READ),
]
N["facts"] = [dict(key=k, fact=f, number=n, source=s, read=d) for k, f, n, s, d in FACTS]
N["walmart"] = {"before_days": 7, "after_s": 2.2, "before_s": 7 * 24 * 3600}
N["asx_writeoff"] = "A$245-255 million"
# Lecture 5 "Where this is used today" (replaces the Walmart picture, whose main use is Unit I Lecture 4)
N["dlr"] = {"adv_2024_bn": 65, "adv_2025_bn": 385, "month": "October", "release": "10 Nov 2025"}
N["dlr"]["growth_pct"] = round(100 * (N["dlr"]["adv_2025_bn"] - N["dlr"]["adv_2024_bn"]) / N["dlr"]["adv_2024_bn"])
assert N["dlr"]["growth_pct"] == 492, N["dlr"]["growth_pct"]   # the press release says 492%

# ============================== Lecture 5: disrupt or sustain ==============================
L5 = {}
L5["coop"] = {"weavers": 40, "parties": ["Weaver", "Co-op", "Exporter", "Shop abroad"]}
# example numbers: time for a shop abroad to get an answer to "where was this bag made, was the weaver paid?"
L5["trace_before_days"] = 5        # phone calls and paper slips through 4 parties (example)
L5["trace_calls"] = 6
L5["trace_after_min"] = 1          # one read of the shared record (example)
# example numbers: weaver's share of a bag's shop price (in rupees, for a bag the shop sells for Rs 1,000)
L5["shop_price"] = 1000
L5["weaver_now"] = 150             # selling through the exporter (example)
L5["weaver_direct"] = 250          # selling direct to shops with proof attached (example)
L5["share_now"] = round(100 * L5["weaver_now"] / L5["shop_price"])
L5["share_direct"] = round(100 * L5["weaver_direct"] / L5["shop_price"])
L5["py"] = run('''
import hashlib
def fp(text):                  # short SHA-256 fingerprint
    return hashlib.sha256(text.encode()).hexdigest()[:10]
steps = ["Weaver W07 wove bag B123", "Co-op checked bag B123",
         "Exporter shipped bag B123", "Shop abroad received B123"]
prev, ledger = "0" * 10, []
for s in steps:                # each record seals the one before it
    prev = fp(prev + s)
    ledger.append((prev, s))
for code, s in ledger:         # the shop traces bag B123 in one read
    print(code, s)
print("Records read:", len(ledger), "| phone calls: 0")
''')
N["L5"] = L5

# ============================== Lecture 6: when is blockchain the answer? ==============================
QUESTIONS = [  # Wust & Gervais (2018) flowchart, in order; 'stop' = answer that ends the walk with a database
    ("state", "Do you need to store data (a record)?"),
    ("writers", "Are there several writers?"),
    ("ttp", "Can one always-online trusted party keep it?"),
    ("known", "Are all writers known?"),
    ("trusted", "Do all writers trust each other?"),
    ("public", "Must outsiders verify it (public check)?"),
]


def wg_decide(a):
    """Wust & Gervais 2018 decision flow. a: dict of six yes/no answers. Returns (result, questions asked)."""
    asked = []
    for key, stop_on in (("state", False), ("writers", False), ("ttp", True)):
        asked.append(key)
        if a[key] == stop_on:
            return "Use a normal database", asked
    asked.append("known")
    if not a["known"]:
        return "Permissionless blockchain", asked
    asked.append("trusted")
    if a["trusted"]:
        return "Use a normal database", asked
    asked.append("public")
    return ("Public permissioned blockchain" if a["public"] else "Private permissioned blockchain"), asked


CASES = {  # teaching cases; answers in the order of QUESTIONS
    "College library register": dict(state=True, writers=False, ttp=False, known=True, trusted=True, public=False),
    "UPI payment (Riya pays Arif Rs 500)": dict(state=True, writers=True, ttp=True, known=True, trusted=False, public=False),
    "Ganga Jute Co-op proof of origin": dict(state=True, writers=True, ttp=False, known=True, trusted=False, public=True),
    "Open digital cash for anyone": dict(state=True, writers=True, ttp=False, known=False, trusted=False, public=True),
    "Four banks share a private trade file": dict(state=True, writers=True, ttp=False, known=True, trusted=False, public=False),
}
L6 = {"questions": QUESTIONS, "cases": {}}
for name, a in CASES.items():
    res, asked = wg_decide(a)
    L6["cases"][name] = {"answers": a, "result": res, "asked": asked}
# criteria score sheet (course's own check, built from Wust & Gervais 2018): 0 no, 1 partly, 2 yes. EXAMPLE NUMBERS.
CRITERIA = ["Shared record needed", "Several writers", "Writers don't fully trust", "No trusted middle party",
            "Tamper-evident history", "Outsiders must verify"]
L6["criteria"] = CRITERIA
L6["score_coop"] = [2, 2, 2, 2, 2, 2]   # Q3 of the flow is a clear "no": no trusted middle party, so 2
L6["score_lib"] = [1, 0, 0, 0, 1, 0]
L6["max"] = 2 * len(CRITERIA)
L6["tot_coop"], L6["tot_lib"] = sum(L6["score_coop"]), sum(L6["score_lib"])
L6["rule_hi"], L6["rule_lo"] = 8, 4   # rule of thumb (course's own): >= 8 look at blockchain, <= 4 database
L6["coop_writers"] = ["40 weavers", "co-op office", "exporter", "shops abroad"]
L6["py"] = run('''
def decide(state, writers, ttp, known, trusted, public):
    if not state or not writers or ttp:   # Wust & Gervais, Q1-Q3
        return "normal database"
    if not known:                         # Q4: strangers may write
        return "permissionless blockchain"
    if trusted:                           # Q5: all writers trust
        return "normal database"
    return "public permissioned" if public else "private permissioned"
cases = {"Library register": (1, 0, 0, 1, 1, 0),
         "UPI payment":      (1, 1, 1, 1, 0, 0),
         "Ganga Jute Co-op": (1, 1, 0, 1, 0, 1)}
for name, a in cases.items():
    print(f"{name:17} -> {decide(*a)}")
''')
# keep the slide code and the flow function in step
for name, short in (("College library register", "Library register"), ("UPI payment (Riya pays Arif Rs 500)", "UPI payment"),
                    ("Ganga Jute Co-op proof of origin", "Ganga Jute Co-op")):
    want = L6["cases"][name]["result"].replace("Use a ", "").replace(" blockchain", "").lower()
    line = [l for l in L6["py"]["out"].splitlines() if l.startswith(short)][0]
    assert want.split()[0] in line.lower(), (name, want, line)
N["L6"] = L6

# ============================== Lecture 7: action principles ==============================
L7 = {}
L7["principles"] = [
    ("Start from the problem", "Name the pain, not the tech."),
    ("Check the criteria", "Lecture 6 flow first."),
    ("Bring partners in early", "One writer = a database."),
    ("Decide governance early", "Who rules, pays, joins, fixes."),
    ("Start small, measure", "A pilot with before/after numbers."),
    ("Plan for scale and rules", "Volume, law, exit."),
]
# pilot for the co-op: EXAMPLE NUMBERS
L7["pilot"] = {"weavers": 5, "exporter": 1, "shops": 2, "bags": 200, "weeks": 8}
L7["pilot_cost"] = 120000          # Rs, set-up + 8 weeks (example)
L7["monthly_gain"] = 15000         # Rs per month: fewer calls + better price for proven bags (example)
L7["trace_before_h"] = 5 * 24      # hours to answer an origin question before (5 days, as in L5)
L7["trace_after_h"] = 0.25         # 15 minutes during the pilot, data typed by the co-op office (example)
months = 0
while months * L7["monthly_gain"] < L7["pilot_cost"]:
    months += 1
L7["payback_months"] = months
L7["cum"] = [m * L7["monthly_gain"] for m in range(0, 13)]
L7["py"] = run('''
pilot_cost = 1_20_000    # rupees: set-up + 8 weeks (example)
monthly_gain = 15_000    # rupees saved or earned each month (example)
before_h, after_h = 120, 0.25   # hours to answer "where was it made?"
saved, month = 0, 0
while saved < pilot_cost:       # add one month of gain at a time
    month += 1
    saved += monthly_gain
print("Answer time:", before_h, "h ->", after_h, "h")
print("Pays back in month", month, "| saved Rs", saved / 1_00_000, "lakh")
''')
assert str(months) in L7["py"]["out"]
N["L7"] = L7

# ============================== Lecture 8: action plan workshop ==============================
FIELDS = ["Problem", "Who writes", "Who reads", "Why not a database", "Pilot", "Partners", "Value measure", "Risks"]
PLAN_COOP = {
    "Problem": "Shops abroad can't check origin or fair pay",
    "Who writes": "Weavers (via co-op office), exporter, shops",
    "Who reads": "Shops, their customers, co-op members",
    "Why not a database": "No one party all trust; outsiders verify",
    "Pilot": "5 weavers, 200 bags, 2 shops, 8 weeks",
    "Partners": "Kolkata exporter, 2 shops, a tech firm",
    "Value measure": "Answer time 120 h -> 0.25 h; price per bag",
    "Risks": "Wrong data typed in; partners drop out",
}
L8 = {"fields": FIELDS, "plan_coop": PLAN_COOP,
      "workshop": [("Recap Unit II", 5), ("Example plan: jute co-op", 10), ("Draft your plan (pairs)", 20),
                   ("Faculty input, 3 plans", 15), ("Wrap-up + test notice", 10)]}
assert sum(m for _, m in L8["workshop"]) == 60
L8["py"] = run('''
fields = ["Problem", "Who writes", "Who reads", "Why not a database",
          "Pilot", "Partners", "Value measure", "Risks"]
my_plan = {"Problem": "Sweet shop orders get lost",
           "Who writes": "Only the shop owner",
           "Who reads": "Owner and two staff",
           "Pilot": "One week, 50 orders"}
empty = [f for f in fields if not my_plan.get(f)]
print("Filled:", len(fields) - len(empty), "of", len(fields))
print("Still empty:", ", ".join(empty))
if my_plan["Who writes"].startswith("Only"):
    print("One writer: a normal database is enough (Lecture 6, Q2)")
''')
N["L8"] = L8
N["surprise_test"] = "date given in class, Units I-II"

with open(os.path.join(HERE, "u2_numbers.json"), "w") as f:
    json.dump(N, f, indent=1, ensure_ascii=False)
print("wrote u2_numbers.json:", len(N["facts"]), "facts")
for k in ("L5", "L6", "L7", "L8"):
    print("----", k); print(N[k]["py"]["out"])
