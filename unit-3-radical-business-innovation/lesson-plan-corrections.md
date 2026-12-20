# Unit III · lesson-plan corrections and things to check
Blockchain (GE 5B-05) · Unit III "Blockchain and radical business innovation" · Lectures 9–12 · CO3
Made on 19 Dec 2026. Source: the session plan (Blockchain_Session_Plan_GE5B-05.docx) lecture list.

## Where the decks differ from, or add to, the session plan
1. **L9 (ILO 3.1, 3.2).** The plan says "services, platforms and infrastructures". The deck names them as three routes:
   rent (blockchain as a service), build on (Ethereum public, Hyperledger Fabric permissioned), share (rivals split one
   network). "Tokens as incentives" is only a preview card; tokens are taught in L10.
   ILO 3.2 ("conditions where it beats a conventional model") is shown three ways: a cost example, a break-even line
   (about 5 shipments a year) and a 2×2 (writers × trust). The four conditions are my wording; please confirm.
2. **L9 failure case.** I used Microsoft's retirement of Azure Blockchain Service (data to be moved by 10 Sep 2021) as
   the "rented platform can close" case. Not named in the plan.
3. **L10 (ILO 3.3, 3.4).** Cases: Ethereum's 2014 crowd sale (an ICO that built a platform), the 2017 ICO boom (EY study),
   BitConnect (SEC charges, a fraud). Token types use FINMA's 2018 names (payment, utility, asset); slides say
   "security (asset) token". Regulators slide: SEC DAO report (2017), FINMA (2018), India's 30% VDA tax and 1% TDS
   (Finance Act 2022). India has no ICO-specific law; the deck does not claim one.
   ILO 3.4 ("insights for own work") is "four questions before you buy or launch a token".
4. **L10 local example.** Durga Puja coupons (₹100 × 500 = ₹50,000) vs a co-op token sale (₹2 × 8,00,000 = ₹16,00,000).
   Interactive: 04_visuals/3-10-token-sale-interactive.html (checked against Python with node: MATCH).
5. **L11 (ILO 3.5, 3.6).** "Ecosystem resource exchanges" is shown with peer-to-peer solar trading (Lucknow UPPCL pilot,
   Dec 2020; Delhi Tata Power-DDL pilot, Mar 2021) and TradeLens (shipping data; closed, Q1 2023). The P2P pilots are the
   unit's one "Where this is used today" slide. Failure case: The DAO (2016), numbers from the SEC report.
   ILO 3.6 comparison is one table: cryptotoken, ICO, smart contract, resource exchange.
6. **L11 animation.** 3-11-smart-contract-escrow-animation.mp4 (76 s, 10 steps + 5 s recap). Its contact sheet was
   checked before the single render. His SOP says to show him the contact sheet first: please review it; any fix list
   goes into 04_visuals/3-11-smart-contract-escrow-animation-corrections.md and I re-render.
7. **L12 (ILO 3.7, 3.8).** The plan says "synthesising innovation insights ... for business or work". The deck builds a
   six-question "innovation canvas" from the Unit III cases (questions 1–3 are gates: any "no" means a normal
   database; otherwise 5–6 yes pilot it, 3–4 small test first; changed 20 Dec, see below). The six questions and the bands are my synthesis, not from a book; please confirm. A 10-minute pair
   workshop slide is included ("Your turn").
8. **Python for business lectures.** L9 and L11 use hashlib (a toy shared chain; an escrow state machine). L10 uses a
   token balance dictionary. L12 uses a 9-line checklist calculator (adds and compares only), which goes beyond his SOP's
   "SHA-256 demo and toy chain"; I judged it acceptable for a pure business lecture. Remove if you prefer.
9. **Slide counts.** L9 27, L10 26, L11 26, L12 24 (each including the "Answers for self-check" slide).
10. **MCQ answers.** L9 B D C · L10 D A B · L11 C A B · L12 A D C (new pattern, 20 Dec) (every letter A–D used across the unit). MCQs come
    first with no answers; "Answers for self-check" follows them (his 19 Dec rule).

## Please check: book chapters (written from memory, no chapter numbers given)
- Kaushik 2nd ed.: Read more names "chapter on blockchain platforms" (L9), "chapter on cryptocurrencies and ICOs" (L10),
  "chapter on smart contracts" (L11), "chapter on blockchain use cases" (L12). Please replace with the real chapter titles
  and numbers from your copy.
- Furlonger & Uzureau 1st ed.: "chapters on blockchain business models" (L9), "chapters on tokens" (L10), "chapters on
  ecosystems" (L11), "closing chapters on strategy and action" (L12). Please check.
- Narayanan et al. 1st ed.: "chapter on altcoins" (L10). From memory this is chapter 10, "Altcoins and the
  Cryptocurrency Ecosystem". Please check.

## Please check: web facts (facts change; all read on 19 Dec 2026)
- Ethereum ether sale: 42 days ending 2 Sep 2014; 2000 → 1337 ETH per BTC; two endowment pools of 0.099× each —
  https://blog.ethereum.org/2014/07/22/launching-the-ether-sale
- Ethereum crowd sale raised about 31,000 BTC (about USD 18 million then); main network launched 30 Jul 2015 —
  https://ethereum.org/ethereum-history-founder-and-ownership/
- EY study (Oct 2018) of the top 141 ICOs of 2017: 86% below listing price, 30% lost substantially all value, 29% with a
  prototype or working product — https://www.ey.com/en_cz/news/2018/10/i-c-o-portfolio-is-down-by-sixty-six-percent-in-the-first-half-according-to-ey-study
- BitConnect: SEC charges, 1 Sep 2021, about USD 2 billion, early 2017 to Jan 2018 (allegations) —
  https://www.sec.gov/news/press-release/2021-172
- SEC DAO report, 25 Jul 2017 — https://www.sec.gov/news/press-release/2017-131
- The DAO: about 12 million ETH (about USD 150 million); about 3.6 million ETH diverted from 17 Jun 2016; hard fork
  20 Jul 2016 — SEC Report of Investigation (copy at IOSCO):
  https://api.iosco.org/library/ico-statements/United%20States%20-%20SEC%20-%20Report%20of%20Investigation%20into%20the%20DAO.pdf
- FINMA ICO guidelines, 16 Feb 2018 (payment, utility, asset tokens) — https://www.finma.ch/en/news/2018/02/20180216-mm-ico-wegleitung/
- India: 30% tax on VDA income (sec. 115BBH), no loss set-off, 1% TDS (sec. 194S) —
  https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda-
- Amazon Managed Blockchain generally available 30 Apr 2019 —
  https://aws.amazon.com/about-aws/whats-new/2019/04/introducing-amazon-managed-blockchain
- Azure Blockchain Service retired; migrate data by 10 Sep 2021 —
  https://azure.microsoft.com/da-dk/solutions/architecture/blockchain-workflow-application/
- Hyperledger Fabric is a permissioned blockchain system, a Linux Foundation Hyperledger project — https://arxiv.org/abs/1801.10228
- TradeLens: announced 2018; closure announced 29 Nov 2022; offline by end Q1 2023; "full global industry collaboration
  has not been achieved" — https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens
- UPPCL P2P solar pilot, Lucknow, 22 Dec 2020: 12 participants (9 prosumers, 3 buyers), 3 months simulated trading —
  https://www.powerledger.io/media/uttar-pradesh-power-corporation-limited-launches-first-p2p-solar-power-trading-in-south-asia
- Tata Power-DDL live P2P pilot, Delhi, 9 Mar 2021: 65 prosumers + 75 consumers = 140 buildings, trial until June 2021 —
  https://www.tatapower-ddl.com/pr-details/199/1658486/tata-power-ddl-rolls-out-live-peer-to-peer-(p2p)-solar-energy-trading,-a-first-of-its-kind-pilot-project-in-delhi
- Szabo 1994 ('Smart Contracts', the name; read 20 Dec 2026) — https://www.fon.hum.uva.nl/rob/Courses/InformationInSpeech/CDROM/Literature/LOTwinterschool2006/szabo.best.vwh.net/smart.contracts.html
- Szabo 1997 (vending machine) — https://www.firstmonday.org/ojs/index.php/fm/article/view/548/0

## Things only you can decide
- Whether to name BitConnect (a fraud case; the slide calls the SEC's claims "alleged") or use another fraud case.
- Whether the L12 canvas rule (gates 1–3, then 5–6 / 3–4 yes) matches how you want students to judge.
- The tax and regulation lines are as read on 19 Dec 2026; Unit IV covers regulation in depth.

## Changes after your review (20 Dec)
- **Item 1 (unit names, footers).** Every slide footer and title slide now reads "Unit III · Lecture N". The figure
  footers now read "Blockchain (GE 5B-05) · Unit III · Lecture N · SKF" (L9–L12). The escrow animation footer and the
  token-sale interactive already said "Unit III · Lecture 11/10"; no change needed, so the video was not re-rendered.
- **Item 4 (L12 canvas vs L6 score sheet).** Questions 1–3 of the L12 canvas are now gates: any "no" there means
  "use a normal database", whatever the other answers. If all three say yes: 5–6 yes → pilot it, 3–4 yes → small test
  first. One line on the canvas picture and in the notes says the gates follow Lecture 6's flow. Result: the co-op ICO
  (no on question 1, many writers) now comes out "use a normal database" (it has 3/6 yes, but the gate decides), the
  same as Lecture 6. SKF certificates also stop at gate 1. The escrow + origin ledger passes all gates: 6/6, pilot it.
  Changed: u3_numbers.py, the canvas pictures (gates marked), the scores picture (redrawn as a yes/no grid with the
  gate columns shaded), the worked-example slide ("the co-op ICO idea stops at gate 1"), the Python calculator,
  notes, "3 things", and MCQ 1 and 2.
- **Item 11 (Szabo).** Now "Nick Szabo, 1994 (vending-machine essay 1997)" on the L11 vending-machine picture and in
  the notes; Read more names both essays. The 1994 date was checked on the copy of his "Smart Contracts" essay
  ("Copyright (c) 1994 by Nick Szabo"), read 20 Dec 2026; added to the facts table and 07_sources.md.
- **Item 14 (number style).** All numbers use Indian grouping. The L10 Python slide now prints Indian commas itself
  (a 2-line helper inr(); the code also writes 10_00_000), so its output reads 2,00,000; the "still unsold" line was
  dropped to keep the code readable.
- **Item 19 (MCQ letters).** New patterns: L9 B D C · L10 D A B · L11 C A B · L12 A D C. Options were reordered;
  each question still has exactly one correct option.
- **Item 20 (TradeLens).** The main use stays in L11 (slide and Q3). L12 Q2 is now a question on the gate rule. In L12,
  TradeLens appears only as one row of the case map (and its note line); the patterns slide no longer names it.
- **Item 21 (The DAO, ASX, Walmart).** The DAO's main use stays in L11. In L12 it is one case-map row only; L10 keeps
  one card line (SEC: DAO tokens were securities). ASX and Walmart do not appear in Unit III.
- **Speaker notes.** Build-style labels removed ("Failure case:" opening a note line in L11 and L12 is now plain speech).
- **Small fix.** The L9 shared-cost picture's y-axis label was cut at the left edge; moved.
