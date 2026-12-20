# Unit V · The future of blockchain · lesson plan corrections

Blockchain (GE 5B-05), Lectures 17–19, CO5. Source: the session plan (Blockchain_Session_Plan_GE5B-05.docx).
Each item says what the session plan says and what the decks do, where they differ, and what you should check.

## 1. Where the decks go beyond or differ from the session plan
- **L17 (ILO 5.1, 5.2).** The plan says "emerging core uses and new areas" with no list. The deck picks eight areas:
  digital rupee (CBDC), tokenised real-world assets, digital identity / certificates, supply chain, DeFi, NFTs,
  layer-2 scaling, AI + IoT. Each is tied to an earlier unit in a table (ILO 5.2). Please confirm the list.
- **L17, AI + IoT** is shown as an "early idea" only: we found no large-scale real use to cite, so no fact is claimed.
- **L18 (ILO 5.3, 5.4).** The plan names "risks, challenges and solutions" with no list. The deck uses six: energy,
  speed (scaling), quantum threat, changing rules, scams, links between chains (bridges). Rules repeat Unit IV's
  facts briefly, framed as a future risk.
- **L18** uses Unit IV's risk matrix exactly as Lecture 13 (impact across, likelihood up, 1–5 each; 15 or more High) on the co-op, with example numbers.
- **L19 (ILO 5.5–5.7).** Workshop as the plan says. The deck adds an 8-step design canvas, three paper screens,
  a 10-point peer-review rubric and a timed plan for the hour (10 + 25 + 15 + 10 minutes). Please confirm the timing.
- **L19 bridge slide** is titled "Next lecture" (for the checker) but says "Next lecture: none — your prototype
  review", with exam-preparation pointers in the notes.
- **L19 step 3** uses Wüst & Gervais's six questions (taught in Unit II, L6). The interactive page uses the same
  six questions in a simplified order (one writer → database; one always-online trusted party → its system; unknown
  writers → public; all writers trusted → shared database; outsiders must check → consortium, else private).
- **L19 step 6** uses n = 3f + 1 (PBFT). This assumes Unit I taught voting-style agreement (Unit I's facts table
  has PBFT). If Unit I does not cover it, please treat it as a preview word.

## 2. Python on business lectures
Your SOP says "no code beyond SHA-256 demo and a toy chain". All three Python slides use only hashlib:
L17 checks a mark sheet by its fingerprint; L18 bundles 1,000 payments into one fingerprint (the layer-2 idea);
L19 is a toy chain of three co-op batch records. No other code.

## 3. Chapter numbers (please check)
No chapter numbers are written on the slides. Read-more slides name the books and topics only. Please add
Kaushik (2nd ed.) chapter numbers for "applications" and "challenges" if you want them on the slides.

## 4. Web facts (please check: facts change)
All read 19 Dec 2026. Full list with URLs in 07_sources.md and in the facts table of 04_visuals/code/u5_numbers.py.
- RBI e₹ pilots: wholesale 1 Nov 2022, retail 1 Dec 2022 — https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616 , prid=54773
- Retail e₹ (e₹-R) in circulation ₹234.04 cr (2023-24), ₹1,016.50 cr (2024-25), ₹771.66 cr (2025-26) — RBI Handbook of Statistics, Table 152, https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23977 (read 20 Dec 2026)
- 17 banks, 60 lakh users (Mar 2025) — https://www.deccanherald.com/business/e-rupee-in-circulation-grows-to-rs-1k-cr-rbi-exploring-cross-border-cbdc-pilots-3562394 (news report of the RBI Annual Report 2024-25)
- Retail e₹ fell 24% in 2025-26; RBI plans cross-border pilots — https://www.business-standard.com/finance/news/rbi-cross-border-cbdc-pilots-digital-currency-2026-27-126052900721_1.html (news report of the RBI Annual Report 2025-26)
- Carrefour food blockchain, 7 Mar 2018: Auvergne chicken with a farm QR code, 8 product lines planned — https://www.esmmagazine.com/supply-chain/carrefour-unveils-europes-first-food-blockchain-56730 (read 20 Dec 2026)
- BlackRock BUIDL, 20 Mar 2024 — https://www.nasdaq.com/press-release/blackrock-launches-its-first-tokenized-fund-buidl-on-the-ethereum-network-2024-03-20
- W3C Verifiable Credentials 2.0, 15 May 2025 — https://www.w3.org/press-releases/2025/verifiable-credentials-2-0
- National Blockchain Framework: 34 crore documents verified (Oct 2025) — https://pib.gov.in/PressReleasePage.aspx?PRID=2182023
- Walmart mango trace 7 days → 2.2 s (now one line in L17's notes only; its main use is Lecture 4) — https://lfdecentralizedtrust.org/case-studies/walmart-case-study
- Mango Markets, over USD 110 million — https://www.cftc.gov/PressRoom/PressReleases/8647-23
- NFTs: 69,795 of 73,257 collections at zero (dappGambl, Sept 2023) — https://www.digitalmusicnews.com/2023/09/21/nft-prices-september-2023-study/ (news report of the study)
- Ethereum Dencun 13 Mar 2024 — https://ethereum.org/roadmap/dencun/
- Bitcoin 138 TWh a year, 0.5% of world electricity, 52.4% sustainable (Cambridge, 28 Apr 2025) — https://www.jbs.cam.ac.uk/2025/cambridge-study-sustainable-energy-rising-in-bitcoin-mining/
- The Merge 15 Sep 2022, energy −99.95% — https://ethereum.org/content/roadmap/merge/index.md
- Bitcoin about 7 transactions a second (the commonly used bound; the paper's own upper bound is 27) — https://eprint.iacr.org/2019/416
- UPI 24.72 billion payments in Nov 2026 (so about 9,537 a second on average, computed here) — https://inc42.com/buzz/upi-transactions-fall-2-9-mom-to-24-72-bn-in-november/
- NIST post-quantum standards FIPS 203/204/205, 13 Aug 2024 — https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
- India VDA tax 30% (115BBH) and 1% TDS (194S) — https://www.incometaxindia.gov.in/w/section-115bbh , https://www.incometaxindia.gov.in/w/section-194s . Note: the Income-tax Act, 2025 is in force from 1 Apr 2026 and renumbers sections; the slides keep the old section numbers. Please check which numbers you want students to learn.
- FIU-IND registration (PMLA, March 2023) — https://pib.gov.in/PressReleasePage.aspx?PRID=1991372
- No full crypto law in India as of Dec 2026 (Inc42 news report, 17 Dec 2026) — https://inc42.com/buzz/india-should-hold-off-on-legalising-crypto-parl-panel-chief/ (read 20 Dec 2026)
- EU MiCA applies from 30 Dec 2024 — https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-149-entry-force-and-application
- Crypto scams over USD 17 billion in 2025; impersonation +1,400% (Chainalysis, via Decrypt, 14 Jan 2026) — https://decrypt.co/354624
- Ronin bridge: 23 Mar 2022, about USD 625 million, 5 of 9 validator keys — https://techcrunch.com/2022/03/29/axie-infinitys-ronin-network-suffers-%e2%89%88625m-exploit-in-largest-defi-hack-to-date , https://halborn.com/explained-the-ronin-hack-march-2022/
- DPDP Act 2023, section 12 (right to erasure) — https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf

## 5. Choices made (please confirm)
- Co-op batch numbers reuse Unit I's batch 17 of 400 bags (40 weavers × 10 bags). Pay of ₹120 a bag and the
  floor of ₹110 a bag are new example numbers made for L19.
- The e₹ chart shows retail e₹ for all three years, to two decimals (₹234.04, ₹1,016.50, ₹771.66 crore).
- The UPI vs Bitcoin slide compares UPI's actual average with Bitcoin's capacity estimate; the notes say so.
- L17 "Where this is used today" is the RBI e₹ slide (one per unit, as the brief asks).
- L19 failure case is the "rushed design" from the interactive page (names on a public chain, mining among known
  members, a token), not a real company, because no sourced failure fits a paper design better. Real failures
  (NFTs, Ronin) are used in L17 and L18.
- No animation in this unit (no process that changes over time), as planned.

## 6. Changes after your review (20 Dec)
- **Item 1, unit names.** Footers and title slides now read "Unit V · Lecture N". Figure footers, the interactive page's
  title and footer, and its slide picture now say "Unit V" too.
- **Build labels in notes.** Notes no longer open with labels ("Where this is used today:", "Failure case.",
  "Worked example,", "Link:", "Real:", "Lesson:", "Status:"). They now read as plain speech.
- **Item 5, L18 risk map.** Now the same grid as Unit IV Lecture 13: impact across, likelihood up, 1–5 each,
  score = likelihood × impact, 15 or more High (act now), 5–14 Medium, below 5 Low, same colours. With this rule only
  scams (16) is High; rule changes (12) are Medium. The title and notes say so. After the fixes no risk is High.
- **Item 7, interactive 5-19.** "My own idea" now opens with every part empty, and the card reads
  "Fill all 7 parts: 1 of 7 done" with a list of the parts still to fill. No warnings show until all 7 are filled.
  To make "empty" possible, the four yes/no questions in part 3 are now yes/no buttons (they were tick boxes), and
  "Who validates?" starts at "(pick one)". The rules did not change: the Python/JavaScript check still prints MATCH,
  and a new page test (test_page_script_output.txt) checks the empty start and a filled-in design. The page was
  tested in node, not opened in a real browser: please open it once.
- **Item 9.** L18 crypto-law row and notes now say "as of Dec 2026" (Inc42, 17 Dec 2026, read 20 Dec 2026).
- **Item 10, L17 e₹ chart.** All three bars now use one measure: retail e₹ (e₹-R) in circulation at end-March,
  from RBI's Handbook of Statistics, Table 152: ₹234.04, ₹1,016.50 and ₹771.66 crore. The chart, its subtitle,
  axis label and notes all say "retail". (The wholesale e₹ was ₹0.08 crore in 2023-24 and nil after, so total and
  retail are almost the same; the old 2025 news figure ₹1,016.46 crore is replaced by RBI's ₹1,016.50.)
- **Item 12.** L19: the step-4 card says "Consortium (Unit II: public permissioned)", the notes add "Unit II's
  'public permissioned' means the same here: a consortium chain anyone can read", and the interactive page shows
  the same line under "Chain type".
- **Item 13.** L19 step-6 card says "4 validators; not the L16 board"; notes add "The validators are not the same
  group as the governance board (Lecture 16)."
- **Item 14.** Figure numbers are written with an Indian-grouping helper; slides already used Indian style.
  No number in this unit reaches 1,00,000, so the look did not change.
- **Item 19, MCQ letters.** L17 D, C, A · L18 B, C, D · L19 C, B, A.
- **Item 21, Walmart.** The L17 supply-chain slide is now Carrefour's food blockchain (March 2018: Auvergne chickens
  with a farm QR code; eight product lines planned), sourced and read 20 Dec 2026. Walmart stays as one line in that
  slide's notes. The L17 MCQ note now cites Carrefour. No DAO, ASX or TradeLens in this unit.
- **Item 3 (extra line).** L17's credential slide notes add: "One college alone, like SKF, can put the fingerprint on
  its own verification page. A shared ledger is needed only when several colleges issue and check the sheets."
