# Unit IV · Risks, return and regulation · lesson-plan corrections and points to check

Blockchain (GE 5B-05), Lectures 13–16, CO4. Source: the session plan (Blockchain_Session_Plan_GE5B-05.docx), lecture
list as summarised in session-plan-lectures.md. Web facts read on 19 Dec 2026.

## Where the decks differ from, or add to, the session plan
1. L13 (ILO 4.1, 4.2). The plan says "identifying and managing risks, problems and challenges" and "a
   risk-identification framework". It names no framework. The deck uses a common one: five risk families, a
   likelihood × impact matrix (1 to 5 each; 15+ High, 5–14 Medium, below 5 Low), and a risk register with an owner and
   an action per risk. The band cut-offs are a teaching choice. One slide separates risk, problem and challenge.
2. L14 (ILO 4.3, 4.4). The plan says "value-assessment methods" without naming them. The deck uses four simple ones:
   cost vs saving per year, payback period, NPV at a stated 10% rate over 5 years, and a 4-line value scorecard
   (weights 30/25/25/20). The go / no-go rule (value high = NPV > 0, payback within the years counted and score ≥ 60;
   risk high = any risk ≥ 15; GO / PILOT FIRST / WAIT / NO-GO) is a teaching rule made for this unit, not a standard.
3. L15 (ILO 4.5, 4.6). The plan names "stakeholder buy-in and senior leadership support". The deck adds a
   power × interest stakeholder map (cut at 6 on a 1–10 scale), five buy-in steps (map, listen, pilot, pitch,
   sponsor), a pilot and a one-page pitch. These tools are common practice; the plan does not name them.
4. L16 (ILO 4.7, 4.8). The plan says "shared governance models". The deck uses three: open / public, consortium with a
   board, founder-led. Regulation: India first (as read on 19 Dec 2026), one global example (EU MiCA). Unit IV
   wrap-up is the last picture before the bridge.
5. Python in a business unit. His SOP says "no code beyond SHA-256 demo and a toy chain". These four lectures have no
   hashing or chain step, so each Python slide is a short calculator (≤ 15 lines) tied to the lecture: L13 ranks the
   risk register, L14 computes payback and NPV, L15 places stakeholders on the map, L16 computes the toy VDA tax.
   Please confirm this is acceptable, or I can replace them with a toy-ledger snippet.
6. No animation in Unit IV (no process that changes over time), as planned. The one interactive is
   04_visuals/4-14-risk-value-interactive.html (Lecture 14), checked against Python for 3 cases (MATCH).
7. "Where this is used today" for Unit IV is in Lecture 16: MeitY's National Blockchain Framework (PIB). Walmart's
   2.2-second mango trace is now one line in the Lecture 14 notes (its main use is Lecture 4).
8. Hooks are local: Puja pandal risks (L13), a ₹6 lakh loom (L14), a Kolkata wholesale trader (L15), the Puja
   committee (L16). The Riya tax sum reuses the course name "Riya" only; it is a separate toy example (not the ₹500
   fish payment).

## Book chapters (please check)
No chapter numbers are written on any slide. Read-more lines give chapter or part names from memory:
Furlonger & Uzureau "parts on risk / business value / leading change / governance"; Kaushik "security chapter",
"applications chapters", "regulation material"; Narayanan "mining and attacks", "community and regulation";
Hegadekatti "use cases"; Jacobs "business uses". Please check these match the books you hold, especially whether
Kaushik (2nd ed.) has a regulation section.

## Web facts (please check; facts change)
Each one is in the facts table of 04_visuals/code/u4_numbers.py and in 07_sources.md with its URL.
- The DAO, June 2016, about 3.6 million ETH; fork 20 July 2016 at block 1,920,000; Ethereum Classic continued —
  https://www.theblock.co/news/ecosystems/2026-06-18-ethereum-130-million-security-fund-the-dao-hack-10-years-405248
- Ethereum Classic 51% attacks, Aug 2020, about USD 5.6 million double-spent —
  https://www.theblock.co/news/ecosystems/2020-08-06-ethereum-classic-another-51-attack-74130
- Mango Markets, Oct 2022, price feed pushed up 13-fold, over USD 110 million — https://www.cftc.gov/PressRoom/PressReleases/8647-23
- QuadrigaCX: 76,000+ clients, at least CAD 169 million, mostly the co-founder's fraud; the deck's speaker notes also
  say he died in Dec 2018 and clients could not withdraw — https://osc.ca/quadrigacxreport/index.html
- TradeLens closure, press release 29 Nov 2022, quote on industry collaboration —
  https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens
- ASX CHESS replacement paused 17 Nov 2022, write-off AUD 245–255 million —
  https://mondovisione.com/media-and-resources/news/chess-replacement-asx-reassessing-financial-derecognition-20221117/
- Walmart mango trace, about 7 days to 2.2 seconds — https://lfdecentralizedtrust.org/case-studies/walmart-case-study
- RBI circular 6 Apr 2018 set aside by the Supreme Court on 4 Mar 2020 —
  https://api.sci.gov.in/supremecourt/2018/19230/19230_2018_4_1501_21151_Judgement_04-Mar-2020.pdf
- 30% tax on VDA income, section 115BBH (Finance Act 2022); losses not set off — https://www.incometaxindia.gov.in/w/section-115bbh
- 1% TDS on VDA transfers from 1 Jul 2022, section 194S — https://www.incometaxindia.gov.in/w/section-194s
- Income-tax Act 2025 in force from 1 Apr 2026; a news report (22 Sep 2026) says 30% and 1% unchanged; a tax website
  maps them to sections 194 and 393 of the new Act. The slides do NOT show new section numbers; please confirm with
  the official text — https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026 ;
  https://www.analyticsinsight.net/news/india-keeps-30-crypto-tax-as-new-vda-reporting-rules-take-effect
- VDA service providers under PMLA (March 2023), FIU-IND registration; 31 registered, 9 offshore notices (PIB 28 Dec
  2023) — https://pib.gov.in/PressReleasePage.aspx?PRID=1991372
- RBI e₹-W pilot from 1 Nov 2022 (9 banks) — https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616
- RBI e₹-R pilot from 1 Dec 2022 — https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54773
- MeitY National Blockchain Framework launched 4 Sep 2024 — https://pib.gov.in/PressReleasePage.aspx?PRID=2051934
- 34 crore documents verified, TRAI DLT 1.13 lakh entities (PIB, 24 Oct 2025) — https://pib.gov.in/PressReleasePage.aspx?PRID=2182023
- No full crypto law in India as of Dec 2026: Parliament's Standing Committee on Finance adopted its crypto/VDA report on
  16 Dec 2026; its chair said it does not recommend legalising crypto now (The Crypto Times, 17 Dec 2026, read 20 Dec 2026) —
  https://www.cryptotimes.io/2026/12/17/india-shouldnt-legalise-crypto-yet-parliament-panel-clears-vda-report-chief-flags-wrong-step/
- EU MiCA (EU) 2023/1114: applies from 30 Dec 2024, stablecoin titles from 30 Jun 2024 —
  https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-149-entry-force-and-application
- Two plain statements in speaker notes are general knowledge, not from the table: MiCA "licenses crypto service
  providers across the EU", and NPCI runs UPI / SEBI regulates markets (MCQ distractor notes).

## Please confirm
- The tax slide and MCQ say "flat 30% (plus cess)" and "1% TDS". If the 2027 Budget or the new Act changes these
  before you teach Lecture 16, update u4_numbers.py (facts tax30, tds1, ita2025) and rebuild.
- The DAO now appears in Unit IV only as one line in speaker notes (L13, L16). Its source is The Block, article dated
  18 Jun 2026 (a 10-year look back), read 20 Dec 2026; you may prefer an older primary source.
- Example-business numbers (costs, benefits, scores, pilot, board votes) are invented for teaching and labelled
  "example numbers" on every slide that uses them.

## Changes after your review (20 Dec)
- Item 2: build labels removed from the speaker notes. "Smooth start:" is gone from note 3 of L13–L16. Other line openers
  that read like labels ("Real case:", "Failure case.", "Lesson:", "Formal name:", "Point:", "Fix:", "Weakness:") are now
  plain speech ("Here is a real case…", "The formal name is…").
- Item 9: the L16 governance picture no longer uses The Block. Its sources now read "MIT Technology Review (article
  1 Aug 2017) and Fox Business (article 8 Aug 2017), read 20 Dec 2026". The Block's DAO article is dated 18 Jun 2026 (checked);
  where it is still cited (L13 Read more) it says "article 18 Jun 2026". "As of July 2026 no full crypto law" is now
  "As of Dec 2026" on the L16 India cards, the MiCA notes and the India timeline picture, with the source: The Crypto Times,
  17 Dec 2026 (Parliament's Standing Committee on Finance adopted its crypto report on 16 Dec 2026 and does not recommend
  legalising crypto yet), read 20 Dec 2026.
- Item 14: Indian digit grouping checked on all slides, pictures and notes. The L14 Python now prints money in lakh
  (2.5, 3.48), so its real output has no big ungrouped numbers. Parity's 513,774 ETH is written 5,13,774 ETH. The
  interactive page shows each rupee input again in Indian style under its box (e.g. "= ₹6,00,000").
- Item 18: interactive 4-14 sliders now read "likelihood" and "impact" (page and its picture). Node check re-run: MATCH.
- Item 19: new MCQ answer letters: L13 C, D, B · L14 B, A, D · L15 D, B, A · L16 A, C, D.
- Item 20 (L15): the TradeLens case slide and MCQ 3 are replaced by B3i, the insurers' blockchain group: begun 2016 by five
  insurers (Aegon, Allianz, Munich Re, Swiss Re, Zurich), 10 more in 2017, B3i Services AG (Zurich) in 2018, about 20 insurer
  investors by 2020; funding rounds failed and it stopped and filed for insolvency in July 2022 ("not sufficient support to
  continue"). Source: Insurance Journal, 29 Jul 2022 — https://www.insurancejournal.com/news/international/2022/07/29/677926.htm
  TradeLens is now one line in the B3i notes ("closed the same way, Lecture 11").
- Item 21:
  - L14: the ASX write-off slide is replaced by Project Jasper (Bank of Canada, Payments Canada, R3 and seven banks): on
    25 May 2017 the Bank of Canada said "a stand-alone DLT wholesale system is unlikely to match the efficiency and net
    benefits of a centralized system". Source: Payments Canada —
    https://www.payments.ca/public-private-sector-digital-currency-experiment-releases-results-phase-ii . Please note: this is
    a value test that said "do not build", not a project that was built and then written off. ASX is one line in its notes.
  - L14: the Walmart slide is now a cards slide "Value is not only money" (time saved, trust gained, fewer fights); Walmart's
    mango trace is one line in its notes (main use Lecture 4).
  - L13: "Why risk comes first" now uses the Parity wallet freeze (6 Nov 2017, 5,13,774 ETH frozen in 587 wallets) in place of
    The DAO; the real-failures picture shows Parity in place of The DAO. Source: Parity Technologies' postmortem —
    https://medium.com/paritytech/a-postmortem-on-the-parity-multi-sig-library-self-destruct-63daca3a4cf7 . The DAO is one
    line in that picture's notes. QuadrigaCX stays the main failure case.
  - L16: the DAO fork picture is replaced by the Bitcoin block-size dispute: on 1 Aug 2017 Bitcoin Cash split off with 8 MB
    blocks; Bitcoin kept 1 MB. Sources: https://www.technologyreview.com/2017/08/01/150196/wait-bitcoin-just-did-what/ and
    https://www.foxbusiness.com/features/why-blockchains-fork-a-tale-of-two-cryptocurrencies . The DAO is one line in its notes.
- Unchanged on purpose: the L13 risk map (impact across, likelihood up, 15 or more = High), which Unit V copies.
- Please check: the new web facts above (Parity, Project Jasper, B3i, Bitcoin Cash, India's Dec 2026 status), all read
  20 Dec 2026. The Parliament committee report was to be tabled in the Winter Session; its text may change the L16 notes.
