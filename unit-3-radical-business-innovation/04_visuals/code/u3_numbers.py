"""u3_numbers.py — every number used in Blockchain (GE 5B-05) Unit III (Lectures 9-12) and the real output of
each Python slide. Writes u3_numbers.json next to this file; make_u3_figs.py, make_slides.js, the escrow animation
and the token-sale interactive read it, so no number is typed by hand on a slide.

Two kinds of numbers:
  1. FACTS: real-world facts (dates, amounts). Each has its source URL and the date it was read.
  2. Example numbers for the made-up "Ganga Jute Co-op" (40 jute-bag weavers in Hooghly selling through a Kolkata
     exporter to shops abroad), a Durga Puja committee's coupons and an SKF certificate office. Every slide that
     uses them says "example numbers" or "example business".
Run: python3 u3_numbers.py
"""
import io, json, os, contextlib, textwrap, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
READ = "19 Dec 2026"
N = {"read_on": READ}


def run(code):
    """Run a Python slide's code exactly as shown and keep what it prints."""
    code = textwrap.dedent(code).strip("\n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return {"code": code, "out": buf.getvalue().rstrip("\n")}


def sha(text): return hashlib.sha256(text.encode()).hexdigest()


# =============================== FACTS (real world, sourced) ===============================
FACTS = [
    # key, fact (plain words), number, source URL, date read
    ("eth_sale", "Ethereum's ether sale (crowd sale): 42 days ending 2 Sep 2014; price started at 2000 ETH per BTC for "
                 "14 days, then fell linearly to 1337 ETH per BTC; two endowment pools, each 0.099x the ether sold "
                 "(early contributors; foundation)", "2000 -> 1337 ETH per BTC; 0.099x + 0.099x",
     "https://blog.ethereum.org/2014/07/22/launching-the-ether-sale", READ),
    ("eth_raised", "Ethereum crowd sale July-August 2014 raised about 31,000 BTC (about USD 18 million then); main "
                   "network launched (genesis block) 30 July 2015", "31,000 BTC ~ USD 18 million; 30 Jul 2015",
     "https://ethereum.org/ethereum-history-founder-and-ownership/", READ),
    ("ey_2017", "EY study of the top 141 ICOs of 2017 (87% of all ICO money): 86% below listing price, 30% lost "
                "substantially all value, only 29% had prototypes or working products (published Oct 2018)",
     "141; 86%; 30%; 29%",
     "https://www.ey.com/en_cz/news/2018/10/i-c-o-portfolio-is-down-by-sixty-six-percent-in-the-first-half-according-to-ey-study", READ),
    ("bitconnect", "SEC charged BitConnect (1 Sep 2021): an unregistered, fraudulent 'Lending Program' offered from early "
                   "2017 to January 2018, promising very high returns from a 'trading bot'; retail investors defrauded "
                   "of about USD 2 billion (alleged)", "USD 2 billion",
     "https://www.sec.gov/news/press-release/2021-172", READ),
    ("sec_dao", "SEC Report of Investigation (25 July 2017): tokens sold by The DAO were securities; US securities laws "
                "apply to such token sales", "25 Jul 2017",
     "https://www.sec.gov/news/press-release/2017-131", READ),
    ("dao_numbers", "The DAO (2016) sold about 1.15 billion DAO Tokens for about 12 million ETH (about USD 150 million); "
                    "from 17 June 2016 an attacker diverted about 3.6 million ETH (one third); Ethereum hard fork "
                    "active 20 July 2016", "12 million ETH; USD 150 million; 3.6 million ETH; 17 Jun 2016; 20 Jul 2016",
     "https://api.iosco.org/library/ico-statements/United%20States%20-%20SEC%20-%20Report%20of%20Investigation%20into%20the%20DAO.pdf", READ),
    ("finma", "Swiss regulator FINMA's ICO guidelines (16 Feb 2018) sort tokens into payment tokens (cryptocurrencies), "
              "utility tokens (access to an app or service) and asset tokens (like shares, bonds, claims)",
     "3 types; 16 Feb 2018", "https://www.finma.ch/en/news/2018/02/20180216-mm-ico-wegleitung/", READ),
    ("vda_tax", "India: income from transfer of virtual digital assets taxed at 30% (plus surcharge and cess), only cost "
                "deductible, losses not set off (sec. 115BBH); 1% TDS on transfers (sec. 194S); Finance Act 2022",
     "30%; 1% TDS", "https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda-", READ),
    ("amb", "Amazon Managed Blockchain (blockchain as a service) generally available 30 Apr 2019 (Hyperledger Fabric "
            "first; Ethereum added later)", "30 Apr 2019",
     "https://aws.amazon.com/about-aws/whats-new/2019/04/introducing-amazon-managed-blockchain", READ),
    ("azure_bc", "Microsoft retired Azure Blockchain Service: customers told to migrate their data by 10 Sep 2021",
     "10 Sep 2021", "https://azure.microsoft.com/da-dk/solutions/architecture/blockchain-workflow-application/", READ),
    ("fabric", "Hyperledger Fabric: open-source system for permissioned blockchains, one of the Hyperledger projects "
               "hosted by the Linux Foundation (Androulaki et al., EuroSys 2018)", "permissioned",
     "https://arxiv.org/abs/1801.10228", READ),
    ("tradelens", "Maersk and IBM to discontinue TradeLens (shipping data platform announced 2018): 'full global industry "
                  "collaboration has not been achieved'; platform offline by end of Q1 2023 (announced 29 Nov 2022)",
     "2018 -> Q1 2023", "https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens", READ),
    ("up_p2p", "UPPCL launches peer-to-peer (P2P) solar power trading pilot in Lucknow (22 Dec 2020), led by India Smart "
               "Grid Forum on Power Ledger software: 12 participants (9 with rooftop solar, 3 buyers); first three "
               "months simulated trading", "12 = 9 + 3; 22 Dec 2020",
     "https://www.powerledger.io/media/uttar-pradesh-power-corporation-limited-launches-first-p2p-solar-power-trading-in-south-asia", READ),
    ("ddl_p2p", "Tata Power-DDL live P2P solar energy trading pilot in Delhi (9 Mar 2021) with Power Ledger and ISGF: "
                "65 prosumers and 75 consumers, 140 buildings; trial until June 2021",
     "65 + 75 = 140; 9 Mar 2021",
     "https://www.tatapower-ddl.com/pr-details/199/1658486/tata-power-ddl-rolls-out-live-peer-to-peer-(p2p)-solar-energy-trading,-a-first-of-its-kind-pilot-project-in-delhi", READ),
    ("szabo", "Nick Szabo named and described smart contracts in his 1994 essay 'Smart Contracts'; his 1997 essay "
              "'Formalizing and Securing Relationships on Public Networks' uses the vending machine as the first, simple "
              "example", "1994 (name); 1997 (vending-machine essay)",
     "Szabo, 'Smart Contracts' (1994): https://www.fon.hum.uva.nl/rob/Courses/InformationInSpeech/CDROM/Literature/"
     "LOTwinterschool2006/szabo.best.vwh.net/smart.contracts.html ('Copyright (c) 1994 by Nick Szabo'); Szabo, First "
     "Monday 2(9), 1997: https://www.firstmonday.org/ojs/index.php/fm/article/view/548/0", "20 Dec 2026"),
]
N["facts"] = [dict(key=k, fact=f, number=n, source=s, read=r) for k, f, n, s, r in FACTS]
F = {k: n for k, f, n, s, r in FACTS}

# =============================== Lecture 9: platforms and models ===============================
# Example business: Ganga Jute Co-op. All numbers below are teaching examples.
L9 = {}
L9["weavers"] = 40
L9["shipments_per_year"] = 12
# conventional: exporter checks each weaver's paper certificate for every shipment
L9["paper_cost_each"] = 150          # rupees per weaver per shipment (courier, visit, stamp)
L9["paper_days"] = 8                 # days to collect and check papers
L9["conv_per_shipment"] = L9["weavers"] * L9["paper_cost_each"]
L9["conv_year"] = L9["conv_per_shipment"] * L9["shipments_per_year"]
# platform: each weaver writes the batch on a shared ledger rented as a service
L9["entry_fee"] = 5                  # rupees per ledger entry
L9["baas_month"] = 2500              # rupees per month, rented service
L9["plat_days"] = 1
L9["plat_per_shipment"] = L9["weavers"] * L9["entry_fee"]
L9["plat_year"] = L9["plat_per_shipment"] * L9["shipments_per_year"] + 12 * L9["baas_month"]
L9["saving_year"] = L9["conv_year"] - L9["plat_year"]
assert (L9["conv_year"], L9["plat_year"], L9["saving_year"]) == (72000, 32400, 39600)
# shared infrastructure among competitors: three Kolkata exporters
L9["exporters"] = 3
L9["own_system_year"] = 90000        # each runs its own tracking system
L9["shared_year"] = 120000           # one shared network, cost split
L9["shared_each"] = L9["shared_year"] // L9["exporters"]
assert L9["shared_each"] == 40000
# when does it beat a conventional model? break-even shipments per year
L9["breakeven_shipments"] = round(12 * L9["baas_month"] / (L9["conv_per_shipment"] - L9["plat_per_shipment"]), 2)
L9["py"] = run('''
import hashlib
def fp(text):            # fingerprint (SHA-256), first 12 characters
    return hashlib.sha256(text.encode()).hexdigest()[:12]
entries = ["Weaver 7: 50 bags made, 12 Aug",
           "Exporter: 50 bags received, 14 Aug",
           "Shop abroad: paid exporter, 30 Aug"]
link = "0" * 12          # start of the chain
for e in entries:
    link = fp(link + e)  # each entry is tied to the one before
    print(e, "->", link)
copies = {"co-op": link, "exporter": link, "shop": link}
print("All three copies agree:", len(set(copies.values())) == 1)
''')
link = "0" * 12
for e in ["Weaver 7: 50 bags made, 12 Aug", "Exporter: 50 bags received, 14 Aug", "Shop abroad: paid exporter, 30 Aug"]:
    link = sha(link + e)[:12]
L9["final_link"] = link
bad = "0" * 12
for e in ["Weaver 7: 60 bags made, 12 Aug", "Exporter: 50 bags received, 14 Aug", "Shop abroad: paid exporter, 30 Aug"]:
    bad = sha(bad + e)[:12]
L9["tampered_link"] = bad
assert bad != link
N["L9"] = L9

# =============================== Lecture 10: tokens and ICOs ===============================
L10 = {}
L10["eth_start"], L10["eth_end"] = 2000, 1337          # ETH per BTC (eth_sale fact)
L10["eth_days"], L10["eth_flat_days"] = 42, 14
L10["btc_per_eth_start"] = round(1 / 2000, 6)
L10["btc_per_eth_end"] = round(1 / 1337, 6)
L10["late_premium_pct"] = round(100 * (2000 / 1337 - 1), 1)   # how much more a late buyer paid per ether
L10["endow"] = 0.099
L10["buyers_share_pct"] = round(100 / (1 + 2 * 0.099), 1)
L10["endow_share_pct"] = round(100 - L10["buyers_share_pct"], 1)
assert (L10["late_premium_pct"], L10["buyers_share_pct"]) == (49.6, 83.5)
# price curve for the figure: day -> ETH per BTC
L10["curve"] = [[d, 2000 if d <= 14 else round(2000 - (2000 - 1337) * (d - 14) / 28, 1)] for d in range(0, 43)]
L10["ey"] = {"tracked": 141, "below_listing": 86, "lost_all": 30, "working_product": 29}
# Durga Puja coupon (example numbers)
L10["coupon_price"], L10["coupons_sold"] = 100, 500
L10["coupon_raised"] = L10["coupon_price"] * L10["coupons_sold"]
# Ganga Jute token sale (example numbers) and the interactive's three check cases
def token_sale(price, sold, founders_pct, buyer_tokens=1000):
    supply = sold / (1 - founders_pct / 100)
    founders = supply - sold
    return {"price": price, "sold": sold, "founders_pct": founders_pct,
            "supply": round(supply), "raised": round(price * sold), "founders_tokens": round(founders),
            "founders_paper_value": round(price * founders), "buyer_tokens": buyer_tokens,
            "buyer_pct": round(100 * buyer_tokens / supply, 4)}
L10["cases"] = [token_sale(2, 800000, 20), token_sale(5, 200000, 50), token_sale(1, 1000000, 0)]
L10["main"] = L10["cases"][0]
assert L10["main"]["raised"] == 1600000 and L10["main"]["supply"] == 1000000 and L10["main"]["buyer_pct"] == 0.1
L10["py"] = run(r'''
import re
def inr(n):                   # Indian commas: 200000 -> 2,00,000
    return re.sub(r"(\d)(?=(\d\d)*\d{3}$)", r"\1,", str(n))
supply = 10_00_000            # tokens made for the co-op project
founders_share = 0.20         # founders keep 20 %
price = 2                     # rupees per token
balances = {"founders": int(supply * founders_share)}
for buyer, n in [("Buyer A", 5_000), ("Buyer B", 1_000)]:
    balances[buyer] = n       # tokens sold to each buyer
sold = sum(n for who, n in balances.items() if who != "founders")
print("Money raised: Rs", inr(sold * price))
for who, n in balances.items():
    print(f"{who:9s}{inr(n):>9s} tokens = {100 * n / supply:5.2f} % of all")
''')
assert "founders  2,00,000 tokens = 20.00 % of all" in L10["py"]["out"]
N["L10"] = L10

# =============================== Lecture 11: smart contracts and exchanges ===============================
L11 = {}
L11["bags"], L11["bag_price"] = 500, 100
L11["amount"] = L11["bags"] * L11["bag_price"]
L11["buyer_start"] = 80000
L11["deadline_day"], L11["ship_day"], L11["confirm_day"] = 10, 3, 6
L11["deal"] = "Buyer pays Ganga Jute Co-op Rs 50000 for 500 bags; ship by day 10"
L11["deal_hash"] = sha(L11["deal"])[:16]
L11["deal_hash_full"] = sha(L11["deal"])
L11["deal_bad"] = L11["deal"].replace("50000", "5000")
L11["deal_bad_hash"] = sha(L11["deal_bad"])[:16]


def escrow(shipped_day, confirmed_day, grab_attempt=True):
    """Toy escrow state machine. Returns the list of (step key, day, state, wallets, note)."""
    w = {"buyer": L11["buyer_start"], "co-op": 0, "contract": 0}
    log = [("agree", 0, "AGREED", dict(w), "terms agreed")]
    log.append(("hash", 0, "AGREED", dict(w), "fingerprint " + L11["deal_hash"]))
    w["buyer"] -= L11["amount"]; w["contract"] += L11["amount"]
    log.append(("lock", 1, "LOCKED", dict(w), "money locked"))
    if shipped_day is not None and shipped_day <= L11["deadline_day"]:
        log.append(("ship", shipped_day, "SHIPPED", dict(w), "bags shipped"))
        if grab_attempt:
            log.append(("grab", shipped_day + 1, "SHIPPED", dict(w), "early withdrawal rejected"))
        log.append(("confirm", confirmed_day, "CONFIRMED", dict(w), "buyer confirms"))
        w["contract"] -= L11["amount"]; w["co-op"] += L11["amount"]
        log.append(("pay", confirmed_day, "PAID", dict(w), "paid to co-op"))
    else:
        log.append(("noship", L11["deadline_day"], "LOCKED", dict(w), "nothing shipped"))
        log.append(("deadline", L11["deadline_day"] + 1, "EXPIRED", dict(w), "deadline passed"))
        w["contract"] -= L11["amount"]; w["buyer"] += L11["amount"]
        log.append(("refund", L11["deadline_day"] + 1, "REFUNDED", dict(w), "refund to buyer"))
    for _, _, _, ww, _ in log:
        assert sum(ww.values()) == L11["buyer_start"]   # money is never made or lost
    return log
L11["path_ok"] = escrow(3, 6)
L11["path_refund"] = escrow(None, None)
assert L11["path_ok"][-1][3] == {"buyer": 30000, "co-op": 50000, "contract": 0}
assert L11["path_refund"][-1][3] == {"buyer": 80000, "co-op": 0, "contract": 0}
L11["py"] = run('''
import hashlib
deal = "Buyer pays Ganga Jute Co-op Rs 50000 for 500 bags; ship by day 10"
print("Deal fingerprint:", hashlib.sha256(deal.encode()).hexdigest()[:16])
wallet = {"buyer": 80_000, "co-op": 0, "contract": 0}
def move(src, dst, amount):          # one transfer, nothing else
    wallet[src] -= amount; wallet[dst] += amount
move("buyer", "contract", 50_000); state = "LOCKED"
shipped_day, confirmed, deadline = 3, True, 10
if shipped_day <= deadline and confirmed:
    move("contract", "co-op", 50_000); state = "PAID"
else:
    move("contract", "buyer", 50_000); state = "REFUNDED"
print(state, wallet)
''')
assert L11["deal_hash"] in L11["py"]["out"]
# P2P solar trade (example numbers; tariffs are made up for teaching)
L11["kwh"], L11["p2p_price"], L11["grid_buy"], L11["grid_export"] = 5, 6, 8, 3
L11["buyer_saves"] = L11["kwh"] * (L11["grid_buy"] - L11["p2p_price"])
L11["seller_extra"] = L11["kwh"] * (L11["p2p_price"] - L11["grid_export"])
assert (L11["buyer_saves"], L11["seller_extra"]) == (10, 15)
L11["dao"] = {"raised_eth_m": 12, "raised_usd_m": 150, "drained_eth_m": 3.6, "share": "1/3",
              "attack": "17 Jun 2016", "fork": "20 Jul 2016", "sec": "25 Jul 2017"}
assert abs(L11["dao"]["drained_eth_m"] / L11["dao"]["raised_eth_m"] - 0.3) < 0.04
L11["up"] = {"total": 12, "prosumers": 9, "buyers": 3}
L11["ddl"] = {"prosumers": 65, "consumers": 75, "buildings": 140}
assert L11["up"]["prosumers"] + L11["up"]["buyers"] == L11["up"]["total"]
assert L11["ddl"]["prosumers"] + L11["ddl"]["consumers"] == L11["ddl"]["buildings"]
N["L11"] = L11

# =============================== Lecture 12: synthesis ===============================
L12 = {}
L12["questions"] = ["Many parties write to the record?",
                    "No middle party all of them trust?",
                    "A shared, tamper-evident record is needed?",
                    "Rules can be written as if-then?",
                    "Partners will join and share the cost?",
                    "Legal and token rights are clear?"]
L12["ideas"] = {
    "Jute escrow + origin ledger": [1, 1, 1, 1, 1, 1],
    "Jute co-op ICO": [0, 1, 1, 1, 0, 0],
    "SKF certificate check": [0, 0, 1, 0, 0, 1],
}
L12["gates"] = 3          # questions 1-3 are gates, like Lecture 6's flow: any "no" there -> normal database


def verdict(yes):
    if 0 in yes[:3]:
        return "use a normal database"
    return "pilot it" if sum(yes) >= 5 else "small test first"
L12["scores"] = {k: sum(v) for k, v in L12["ideas"].items()}
L12["gates_pass"] = {k: 0 not in v[:3] for k, v in L12["ideas"].items()}
L12["verdicts"] = {k: verdict(v) for k, v in L12["ideas"].items()}
assert L12["scores"] == {"Jute escrow + origin ledger": 6, "Jute co-op ICO": 3, "SKF certificate check": 2}
assert L12["verdicts"] == {"Jute escrow + origin ledger": "pilot it", "Jute co-op ICO": "use a normal database",
                           "SKF certificate check": "use a normal database"}
L12["py"] = run('''
answers = {   # 1 = yes, 0 = no, for the six canvas questions
    "Jute escrow + origin ledger": [1, 1, 1, 1, 1, 1],
    "Jute co-op ICO":              [0, 1, 1, 1, 0, 0],
    "SKF certificate check":       [0, 0, 1, 0, 0, 1],
}
for idea, yes in answers.items():
    score = sum(yes)                 # count the yes answers
    if 0 in yes[:3]:                 # questions 1-3 are gates
        advice = "use a normal database"
    elif score >= 5: advice = "pilot it"
    else:            advice = "small test first"
    print(f"{idea:28s} {score}/6  {advice}")
''')
assert "Jute co-op ICO               3/6  use a normal database" in L12["py"]["out"]
N["L12"] = L12

json.dump(N, open(os.path.join(HERE, "u3_numbers.json"), "w"), indent=1, ensure_ascii=False)
for k in ("L9", "L10", "L11", "L12"):
    print(f"--- {k} python output ---\n" + N[k]["py"]["out"])
print("deal hash", L11["deal_hash"], "| L9 final link", L9["final_link"], "tampered", L9["tampered_link"])
print("break-even shipments/yr", L9["breakeven_shipments"])
print("wrote u3_numbers.json with", len(FACTS), "facts")
