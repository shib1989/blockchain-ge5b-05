"""u4_numbers.py — every number used on the Unit IV slides (Lectures 13-16) and the real output of each Python slide.

Blockchain (GE 5B-05) · Unit IV · Risks, return and regulation.
Writes u4_numbers.json next to this file. make_u4_figs.py, make_slides.js and the interactive page read it,
so no number is typed by hand on a slide.

Two kinds of numbers:
  1. FACTS: real-world facts (dates, amounts, rules). Each has its source URL and the date it was read.
     Rules change: the slides say "as read on <date>, check the latest".
  2. Example numbers for the made-up "Ganga Jute Co-op" (40 jute-bag weavers in Hooghly, an example business)
     and for Riya's toy tax sum. Every slide that uses them says "example numbers".
Run: python3 u4_numbers.py
"""
import io, json, os, contextlib, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
READ = "19 Dec 2026"
READ2 = "20 Dec 2026"   # facts added or re-checked after his review of 20 Dec 2026
N = {"read_on": READ, "read_on2": READ2}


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
    ("dao", "The DAO smart contract drained by a re-entrancy bug on 17 June 2016; Ethereum hard fork on 20 July 2016 "
            "(block 19,20,000); the old chain continued as Ethereum Classic. Source: The Block, article dated 18 Jun 2026 "
            "(a 10-year look back). Main use of this case is Unit III Lecture 11; Unit IV gives it one line in L13 and L16",
     "about 3.6 million ETH (about one third of the fund)",
     "https://www.theblock.co/news/ecosystems/2026-06-18-ethereum-130-million-security-fund-the-dao-hack-10-years-405248", READ2),
    ("parity", "Parity multi-sig wallets (Ethereum), 6 Nov 2017: a shared library contract had never been set up, so a user "
               "took ownership of it and destroyed it; every wallet that depended on it was frozen. Parity Technologies' "
               "own postmortem (Nov 2017)",
     "5,13,774 ETH frozen in 587 wallets",
     "https://medium.com/paritytech/a-postmortem-on-the-parity-multi-sig-library-self-destruct-63daca3a4cf7", READ2),
    ("etc51", "Ethereum Classic 51% attacks (block history rewritten) on 1 Aug 2020 and 6 Aug 2020",
     "first attack: about USD 5.6 million double-spent; second: more than 4,000 blocks reorganised",
     "https://www.theblock.co/news/ecosystems/2020-08-06-ethereum-classic-another-51-attack-74130", READ),
    ("mango", "Mango Markets (Oct 2022): a trader pushed up the price feed (oracle) of the MNGO token more than 13-fold in "
              "about 30 minutes, then borrowed against the fake value; CFTC press release 8647-23 dated 9 Jan 2023",
     "over USD 110 million taken",
     "https://www.cftc.gov/PressRoom/PressReleases/8647-23", READ),
    ("quadriga", "QuadrigaCX (Canadian crypto exchange): Ontario Securities Commission review (2020): after the co-founder died "
                 "(Dec 2018) clients could not withdraw; most of the shortfall came from his fraud, not from lost keys",
     "76,000+ clients; at least CAD 169 million lost",
     "https://osc.ca/quadrigacxreport/index.html", READ),
    ("tradelens", "Maersk and IBM to discontinue TradeLens (announced 2018); press release 29 Nov 2022: "
                  "'the need for full global industry collaboration has not been achieved'; offline by end of Q1 2023",
     "announced 2018, closed 2023",
     "https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens", READ),
    ("b3i", "B3i (Blockchain Insurance Industry Initiative): begun in 2016 by five insurers and reinsurers (Aegon, Allianz, "
            "Munich Re, Swiss Re, Zurich); 10 more joined in 2017; B3i Services AG formed in Zurich in 2018; about 20 insurer "
            "investors by 2020. Funding rounds failed; in July 2022 it ceased activities and filed for insolvency: "
            "'there was not sufficient support to continue with the venture at this stage'. Swiss Re's CFO: "
            "'we did not see the volumes in the demand' (Insurance Journal, 29 Jul 2022)",
     "begun 2016 (5 insurers), 20 investors by 2020, insolvent Jul 2022",
     "https://www.insurancejournal.com/news/international/2022/07/29/677926.htm", READ2),
    ("asx", "ASX (Australian stock exchange) paused its blockchain-based CHESS replacement on 17 Nov 2022 after an "
            "independent review found 'significant challenges with the solution design'",
     "pre-tax write-off AUD 245-255 million",
     "https://mondovisione.com/media-and-resources/news/chess-replacement-asx-reassessing-financial-derecognition-20221117/", READ),
    ("jasper", "Project Jasper phase 2 (Bank of Canada, Payments Canada, R3 and seven commercial banks) tested a wholesale "
               "payment system on a distributed ledger. Results released 25 May 2017; Bank of Canada Senior Deputy Governor: "
               "'a stand-alone DLT wholesale system is unlikely to match the efficiency and net benefits of a centralized "
               "system'",
     "7 banks; results 25 May 2017",
     "https://www.payments.ca/public-private-sector-digital-currency-experiment-releases-results-phase-ii", READ2),
    ("bch", "Bitcoin block-size dispute: years of argument over raising the 1 MB block limit ended in a hard fork on "
            "1 Aug 2017; Bitcoin Cash split off with an 8 MB limit, Bitcoin kept 1 MB. The split was backed mainly by "
            "investors and entrepreneurs; Bitcoin's code maintainers resisted bigger blocks (MIT Technology Review, "
            "1 Aug 2017; Fox Business, 8 Aug 2017)",
     "1 Aug 2017; 1 MB vs 8 MB",
     "https://www.technologyreview.com/2017/08/01/150196/wait-bitcoin-just-did-what/ ; "
     "https://www.foxbusiness.com/features/why-blockchains-fork-a-tale-of-two-cryptocurrencies", READ2),
    ("walmart", "Walmart with IBM on Hyperledger Fabric: time to trace where a mango came from",
     "about 7 days before, 2.2 seconds after",
     "https://lfdecentralizedtrust.org/case-studies/walmart-case-study", READ),
    ("rbi2018", "RBI circular of 6 April 2018 told banks to stop serving virtual-currency businesses; the Supreme Court "
                "set it aside on 4 March 2020 (Internet and Mobile Association of India v. RBI)",
     "ban 2018, set aside 2020",
     "https://api.sci.gov.in/supremecourt/2018/19230/19230_2018_4_1501_21151_Judgement_04-Mar-2020.pdf ; "
     "https://cms.law/en/int/legal-updates/supreme-court-of-india-lifts-ban-on-cryptocurrency-exchanges", READ),
    ("tax30", "Income from transfer of a VDA (virtual digital asset) taxed at a flat 30% (plus surcharge and cess); only "
              "cost of buying may be deducted; losses cannot be set off. Section 115BBH, inserted by Finance Act 2022, "
              "w.e.f. 1-4-2023 (assessment year 2023-24, so income of FY 2022-23)",
     "30%",
     "https://www.incometaxindia.gov.in/w/section-115bbh ; https://www.incometaxindia.gov.in/documents/20117/42998/"
     "Taxation-of-Virtual-Digital-Asset-VDA_2026-01-06_06-43-57_cfe04a_en.pdf/153706c8-7b5c-77d4-fc56-624c50ece1b0", READ),
    ("tds1", "1% TDS (tax deducted at source) on payment for transfer of a VDA, Section 194S, w.e.f. 1-7-2022; "
             "no TDS up to Rs 50,000 a year for specified persons, Rs 10,000 for others",
     "1%",
     "https://www.incometaxindia.gov.in/w/section-194s", READ),
    ("ita2025", "Income-tax Act, 2025 in force from 1 April 2026 (replaces the 1961 Act). A news report of 22 Sep 2026 says "
                "the 30% tax and 1% TDS are unchanged; a tax-law website maps VDA tax to section 194 and VDA TDS to "
                "section 393 of the new Act (please check with the official text)",
     "from 1 Apr 2026",
     "https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026 ; "
     "https://www.aaptaxlaw.com/income-tax-act-2025/crypto-vda-tax-income-tax-act-2025-section-194-tds-393-reporting-509.html ; "
     "https://www.analyticsinsight.net/news/india-keeps-30-crypto-tax-as-new-vda-reporting-rules-take-effect", READ),
    ("fiu", "VDA service providers (crypto exchanges, wallet keepers) brought under the anti-money-laundering law PMLA in "
            "March 2023; they must register with FIU-IND (Financial Intelligence Unit-India), offshore ones too. "
            "PIB 28 Dec 2023: 31 registered; show-cause notices to 9 offshore exchanges",
     "March 2023; 31 registered; 9 notices",
     "https://pib.gov.in/PressReleasePage.aspx?PRID=1991372", READ),
    ("erw", "RBI wholesale digital rupee pilot (e₹-W) began 1 Nov 2022 with 9 banks (settling government bond trades)",
     "1 Nov 2022, 9 banks",
     "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616", READ),
    ("err", "RBI retail digital rupee pilot (e₹-R) began 1 Dec 2022 in Mumbai, New Delhi, Bengaluru, Bhubaneswar; "
            "4 banks in the first phase",
     "1 Dec 2022",
     "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54773", READ),
    ("nbf", "MeitY launched the National Blockchain Framework (Vishvasya stack, NBFLite sandbox, Praamaanik) on "
            "4 Sep 2024; hosted at NIC data centres in Bhubaneswar, Pune and Hyderabad",
     "4 Sep 2024",
     "https://pib.gov.in/PressReleasePage.aspx?PRID=2051934", READ),
    ("nbf_use", "PIB backgrounder 24 Oct 2025: more than 34 crore documents verified on the framework (as of 21 Oct 2025); "
                "TRAI's telecom DLT (for business SMS senders) covers more than 1.13 lakh entities",
     "34 crore documents; 1.13 lakh entities",
     "https://pib.gov.in/PressReleasePage.aspx?PRID=2182023", READ),
    ("nolaw", "As of Dec 2026 India has no dedicated crypto law: VDAs are covered by tax and anti-money-laundering rules "
              "(30% tax and 1% TDS carried into the Income-tax Act 2025). On 16 Dec 2026 Parliament's Standing Committee on "
              "Finance adopted a report on crypto and VDAs; its chair said the panel does not recommend legalising VDAs at "
              "present (The Crypto Times, 17 Dec 2026). Earlier, in Jul 2026, a panel had backed an interim framework through "
              "self-regulatory bodies (Inc42, 25 Jul 2026)",
     "no full law yet (Dec 2026)",
     "https://www.cryptotimes.io/2026/12/17/india-shouldnt-legalise-crypto-yet-parliament-panel-clears-vda-report-chief-flags-wrong-step/ ; "
     "https://inc42.com/features/can-parliamentary-panels-latest-recommendations-break-crypto-policy-deadlock/", READ2),
    ("mica", "EU MiCA (Markets in Crypto-Assets Regulation, (EU) 2023/1114): applies from 30 Dec 2024; its stablecoin "
             "titles (III and IV) from 30 Jun 2024",
     "30 Dec 2024",
     "https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-149-entry-force-and-application", READ),
]
N["facts"] = [dict(key=k, fact=f, number=n, source=s, read=d) for k, f, n, s, d in FACTS]
FK = {k: dict(fact=f, number=n, source=s, read=d) for k, f, n, s, d in FACTS}

# =============================== L13: risk register (example numbers) ===============================
# likelihood L and impact I on a 1-5 scale; score = L x I (1..25)
def band(score):
    return "High" if score >= 15 else ("Medium" if score >= 5 else "Low")

RISKS = [  # id, short name, family, L, I, owner, action, L after action, I after action
    ("R1", "Wrong data typed in", "People", 4, 4, "Co-op secretary", "Photo + supervisor check", 2, 4),
    ("R2", "Exporter will not join", "Business", 3, 5, "Co-op board", "Pilot + share savings", 2, 5),
    ("R3", "Payment-rule bug", "Technical", 2, 5, "IT partner", "Outside code audit", 1, 5),
    ("R4", "Weaver loses phone key", "Security", 4, 2, "Co-op secretary", "Key backup at co-op", 2, 2),
    ("R5", "Token rules change", "Legal", 2, 3, "Co-op board", "Pay in rupees by UPI", 1, 3),
    ("R6", "51% attack on chain", "Security", 1, 4, "IT partner", "Known members only", 1, 4),
]
reg = []
for rid, name, fam, l, i, own, act, l2, i2 in RISKS:
    reg.append(dict(id=rid, name=name, family=fam, L=l, I=i, score=l * i, band=band(l * i), owner=own, action=act,
                    L2=l2, I2=i2, score2=l2 * i2, band2=band(l2 * i2)))
N["L13"] = dict(risks=reg, top=max(reg, key=lambda r: r["score"])["id"],
                max_before=max(r["score"] for r in reg), max_after=max(r["score2"] for r in reg),
                total_before=sum(r["score"] for r in reg), total_after=sum(r["score2"] for r in reg),
                n_high=sum(r["band"] == "High" for r in reg), n_high_after=sum(r["band2"] == "High" for r in reg))
assert [r["score"] for r in reg] == [16, 15, 10, 8, 6, 4]
assert N["L13"]["max_after"] == 10 and N["L13"]["n_high_after"] == 0

N["L13"]["py"] = run('''
# Risk register for the example co-op: score = likelihood x impact (1 to 5 each)
risks = {"Wrong data typed in": (4, 4), "Exporter will not join": (3, 5),
         "Payment-rule bug": (2, 5), "Weaver loses phone key": (4, 2),
         "Token rules change": (2, 3), "51% attack on chain": (1, 4)}

def band(score):                      # the colour on the risk matrix
    return "High" if score >= 15 else "Medium" if score >= 5 else "Low"

ranked = sorted(risks.items(), key=lambda kv: -kv[1][0] * kv[1][1])
for name, (lik, imp) in ranked:
    s = lik * imp
    print(f"{name:24s} {lik} x {imp} = {s:2d}  {band(s)}")
''')
assert len(N["L13"]["py"]["code"].splitlines()) <= 15

# =============================== L14: value (example numbers) ===============================
SETUP = 600000        # one-time: app, two servers, training 40 weavers (Rs)
RUN = 150000          # every year: hosting, support, data checks (Rs)
BAGS = 24000          # bags sold per year by the co-op
PREMIUM = 10          # extra price per bag that buyers pay for proven origin (Rs)
BEN = {"Price premium": BAGS * PREMIUM, "Less paperwork": 60000, "Fewer disputes": 100000}
BENEFIT = sum(BEN.values())
NET = BENEFIT - RUN
PAYBACK = SETUP / NET
RATE, YEARS = 0.10, 5
DF = [1 / (1 + RATE) ** t for t in range(1, YEARS + 1)]
PV = [NET * d for d in DF]
NPV = -SETUP + sum(PV)
CUM = [-SETUP + NET * t for t in range(0, YEARS + 1)]
assert BENEFIT == 400000 and NET == 250000 and abs(PAYBACK - 2.4) < 1e-9

SCORE = [("Buyers want proof", 30, 4), ("Saves money", 25, 3), ("Partners ready", 25, 2), ("Rules are clear", 20, 4)]
VALUE_SCORE = sum(w * s for _, w, s in SCORE) / 5          # out of 100
assert VALUE_SCORE == 65

# the failure case of the method: buyers pay no premium (same costs)
NET0 = BENEFIT - BAGS * PREMIUM - RUN
PAYBACK0 = SETUP / NET0
NPV0 = -SETUP + sum(NET0 * d for d in DF)


def decide(npv, payback, years, value_score, max_risk):
    """Go / no-go rule used on the slides and in the interactive page."""
    value_high = npv > 0 and payback <= years and value_score >= 60
    risk_high = max_risk >= 15
    if value_high and not risk_high: return "GO"
    if value_high and risk_high: return "PILOT FIRST"
    if not value_high and not risk_high: return "WAIT"
    return "NO-GO"


N["L14"] = dict(setup=SETUP, run=RUN, bags=BAGS, premium=PREMIUM, benefits=BEN, benefit=BENEFIT, net=NET,
                payback=round(PAYBACK, 2), rate=RATE, years=YEARS, df=[round(d, 3) for d in DF],
                pv=[round(p) for p in PV], npv=round(NPV), cum=CUM, score=SCORE, value_score=VALUE_SCORE,
                net0=NET0, payback0=round(PAYBACK0, 1), npv0=round(NPV0),
                dec_before=decide(NPV, PAYBACK, YEARS, VALUE_SCORE, N["L13"]["max_before"]),
                dec_after=decide(NPV, PAYBACK, YEARS, VALUE_SCORE, N["L13"]["max_after"]),
                dec_zero=decide(NPV0, PAYBACK0, YEARS, VALUE_SCORE, N["L13"]["max_after"]))
assert N["L14"]["npv"] == 347697 and N["L14"]["dec_before"] == "PILOT FIRST" and N["L14"]["dec_after"] == "GO"
assert N["L14"]["dec_zero"] == "WAIT"

N["L14"]["py"] = run('''
# Payback and NPV for the example co-op (all amounts in rupees)
setup, running = 600000, 150000           # one-time cost, cost every year
benefit = 240000 + 60000 + 100000         # premium + paperwork + disputes
net = benefit - running                   # money saved each year
print("Net saving per year (lakh):", net / 100000)
print("Payback (years):", setup / net)

rate, npv = 0.10, -setup                  # 10% a year, a stated rate
for year in range(1, 6):                  # five years
    npv += net / (1 + rate) ** year       # later money is worth less today
print("NPV at 10% over 5 years (lakh):", round(npv / 100000, 2))
''')
assert len(N["L14"]["py"]["code"].splitlines()) <= 15

# three interactive check cases: (setup, run, benefit, rate, years, scores[4], risks[(L,I)x3])
N["L14"]["cases"] = [
    dict(name="example co-op, after actions", setup=600000, run=150000, benefit=400000, rate=0.10, years=5,
         scores=[4, 3, 2, 4], risks=[[2, 4], [2, 5], [1, 5]]),
    dict(name="example co-op, before actions", setup=600000, run=150000, benefit=400000, rate=0.10, years=5,
         scores=[4, 3, 2, 4], risks=[[4, 4], [3, 5], [2, 5]]),
    dict(name="no price premium, risky", setup=600000, run=150000, benefit=160000, rate=0.10, years=5,
         scores=[2, 2, 2, 3], risks=[[4, 4], [3, 5], [2, 5]]),
]


def evaluate(c):
    net = c["benefit"] - c["run"]
    payback = c["setup"] / net if net > 0 else None
    npv = -c["setup"] + sum(net / (1 + c["rate"]) ** t for t in range(1, c["years"] + 1))
    score = sum(w * s for (_, w, _), s in zip(SCORE, c["scores"])) / 5
    mx = max(l * i for l, i in c["risks"])
    dec = decide(npv, payback if payback is not None else 1e9, c["years"], score, mx)
    return dict(net=net, payback=None if payback is None else round(payback, 4), npv=round(npv, 2), score=score,
                max_risk=mx, decision=dec)


N["L14"]["case_results"] = [evaluate(c) for c in N["L14"]["cases"]]
assert [r["decision"] for r in N["L14"]["case_results"]] == ["GO", "PILOT FIRST", "NO-GO"]

# =============================== L15: buy-in (example numbers) ===============================
STAKE = [  # name, power 1-10, interest 1-10, gains or loses, why
    ("Co-op board", 8, 9, "gains", "proof of origin wins orders"),
    ("Kolkata exporter", 9, 4, "loses", "price gap becomes visible"),
    ("Shops abroad", 8, 3, "gains", "proof without paperwork"),
    ("40 weavers", 3, 8, "gains", "see fair pay on time"),
    ("Co-op secretary", 4, 7, "loses", "more data work at first"),
    ("Local bank", 3, 3, "gains", "cleaner records for loans"),
]


def quadrant(p, i):
    if p >= 6 and i >= 6: return "Manage closely"
    if p >= 6: return "Keep satisfied"
    if i >= 6: return "Keep informed"
    return "Monitor"


N["L15"] = dict(stake=[dict(name=n, power=p, interest=i, side=s, why=w, quad=quadrant(p, i)) for n, p, i, s, w in STAKE])
PILOT = dict(weavers=5, months=3, bags=600,
             rows=[("Hours to answer a buyer's 'where was this made?'", 72, 0.5),
                   ("Disputes about a shipment", 4, 1),
                   ("Weavers paid within 7 days (%)", 60, 95)])
N["L15"]["pilot"] = dict(weavers=5, months=3, bags=600, rows=[list(r) for r in PILOT["rows"]])
N["L15"]["pilot_cost"] = 150000
N["L15"]["py"] = run('''
# Power-interest map: where does each example stakeholder sit? (1 to 10)
people = {"Co-op board": (8, 9), "Kolkata exporter": (9, 4),
          "Shops abroad": (8, 3), "40 weavers": (3, 8),
          "Co-op secretary": (4, 7), "Local bank": (3, 3)}

def box(power, interest):
    if power >= 6 and interest >= 6: return "Manage closely"
    if power >= 6: return "Keep satisfied"
    if interest >= 6: return "Keep informed"
    return "Monitor"

for name, (p, i) in people.items():
    print(f"{name:17s} power {p}, interest {i} -> {box(p, i)}")
''')
assert len(N["L15"]["py"]["code"].splitlines()) <= 15
assert [s["quad"] for s in N["L15"]["stake"]] == ["Manage closely", "Keep satisfied", "Keep satisfied",
                                                  "Keep informed", "Keep informed", "Monitor"]

# =============================== L16: governance + tax (example numbers) ===============================
N["L16"] = dict(board=["Co-op", "Exporter", "Shop A", "Shop B", "Bank"], upgrade_need=4, join_need=3, seats=5,
                dispute_days=30)
# Riya's toy tax sum (teaching example, not tax advice)
BUY, SELL, OTHER_LOSS = 50000, 60000, 2000
GAIN = SELL - BUY
TAX = 0.30 * GAIN
TDS = 0.01 * SELL
N["L16"]["tax"] = dict(buy=BUY, sell=SELL, gain=GAIN, tax=round(TAX), tds=round(TDS), other_loss=OTHER_LOSS,
                       balance=round(TAX - TDS))
assert (GAIN, round(TAX), round(TDS)) == (10000, 3000, 600)
N["L16"]["py"] = run('''
# Riya's toy crypto sum under India's VDA rules (teaching example, not tax advice)
bought, sold = 50000, 60000      # rupees
other_coin_loss = 2000           # a loss on another coin

gain = sold - bought             # only the buying cost may be subtracted
tax = 0.30 * gain                # flat 30% (plus cess, not shown)
tds = 0.01 * sold                # 1% cut at the time of sale
print("Gain:", gain)
print("Tax at 30%:", round(tax))
print("TDS already cut:", round(tds))
print("Still to pay:", round(tax - tds))
print("Loss on other coin set off?", "No - not allowed")
''')
assert len(N["L16"]["py"]["code"].splitlines()) <= 15


# each Python slide's code also saved as its own .py file; run it standalone and check the output matches the slide
import subprocess, sys
os.makedirs(os.path.join(HERE, "py"), exist_ok=True)
for k, fname in (("L13", "l13_rank_risks.py"), ("L14", "l14_payback_npv.py"), ("L15", "l15_power_interest.py"), ("L16", "l16_vda_tax.py")):
    fp = os.path.join(HERE, "py", fname)
    open(fp, "w").write(N[k]["py"]["code"] + "\n")
    got = subprocess.run([sys.executable, fp], capture_output=True, text=True, check=True).stdout.rstrip("\n")
    assert got == N[k]["py"]["out"], fname

json.dump(N, open(os.path.join(HERE, "u4_numbers.json"), "w"), indent=1, ensure_ascii=False)
print("wrote u4_numbers.json")
for k in ("L13", "L14", "L15", "L16"):
    print("----", k); print(N[k]["py"]["out"])
print("L14 cases:", N["L14"]["case_results"])
print("L14 npv", N["L14"]["npv"], "payback", N["L14"]["payback"], "pv", N["L14"]["pv"], "npv0", N["L14"]["npv0"], "payback0", N["L14"]["payback0"])
