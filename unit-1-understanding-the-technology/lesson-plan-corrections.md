# Unit I · Lesson-plan corrections and points to check

Blockchain (GE 5B-05) · Unit I "Understanding the technology" · Lectures 1–4 · CO1.
Source of topics: the session plan (Blockchain_Session_Plan_GE5B-05.docx), as listed in session-plan-lectures.md.

## Where the decks differ from, or add to, the session plan

1. **Syllabus code.** The session plan says GE 5B-05; the syllabus PDF says GE 4B-19 ("Blockchain Technology and
   Practical Use Cases"). The decks use GE 5B-05. The syllabus PDF's table prints some Unit I bullets beside Unit II;
   we follow the session plan's split.
2. **Lecture 1 has extra parts the plan does not name:** the nutshell picture of the whole subject, "why blockchain is
   taught", and India's landscape (RBI e₹ pilots, 30% tax on crypto income). India fits ILO 1.2 ("key geographies")
   but is our choice; please confirm you want it in Lecture 1.
3. **"Major players".** The plan does not say which companies. We counted how often each company is named in the
   "key players" lists of four market reports (IBM in all 4; AWS, Microsoft, Oracle in 3). This is our method, not a
   ranking from any one report.
4. **Lecture 2 "representative protocol".** The plan does not name one. We use a Bitcoin-style public chain with proof
   of work. Since 20 Dec the Lecture 2 animation (1-02b) also shows keys and digital signatures as an overview (what a
   key does, sign, check); Lecture 3 returns to keys under "rights". The toy rule "hash starts with 000" is far easier
   than real Bitcoin.
5. **Consensus.** The plan says "key business protocols". We added proof of stake and voting (PBFT-like) as a
   comparison table, because his SOP §6 asks for a consensus comparison table. The "Used by: consortium chains" cell
   is deliberately general; no product is named for voting.
6. **Lecture 3 "preservation of rights".** We read it as (a) ownership = control of the private key, and (b) the
   right to correction and erasure of personal data (India's DPDP Act 2023, sec. 12) against an unchangeable chain.
   Please confirm this reading.
7. **Lecture 4 framework.** The plan says "challenges and solutions in integration and implementation" but gives no
   named framework. The four steps (who must join → connect old books → check data at entry → pilot, then scale) are
   a teaching framework built for this course, not from a book. Please confirm, or name the framework you prefer
   (Furlonger & Uzureau's book has its own).
8. **Python on business slides.** His SOP allows only a SHA-256 demo and a toy chain. Lecture 1's Python is a
   three-copy vote (toy shared ledger, no hashing); Lectures 2–4 use hashlib. All within the SOP's spirit; please confirm.
9. **"Where this is used today"** for Unit I is in Lecture 4: Walmart with IBM on Hyperledger Fabric (mangoes traced in
   2.2 seconds instead of about 7 days).
10. **Failure cases:** L1 Long Blockchain name hype (SEC 2021); L2 Ethereum Classic 51% attack (Jan 2019); L3 lost
    bitcoins (Chainalysis 2017 estimate); L4 TradeLens shut down (Maersk/IBM, 29 Nov 2022): one slide only; its main
    use is Lecture 11.
11. **Animation length.** The Lecture 2 animation is now 1-02b "how a blockchain works": 113 s, 11 steps + 5 s recap,
    within his SOP (60–120 s, 8–12 steps), timed by his speed plan. Only one animation in the unit (Lecture 2): the old
    1-02 video is moved to 04_visuals/old/.
12. **Interactive** (1-03-proof-of-work-interactive.html): its SHA-256 was checked against Python with node (3 inputs,
    plus the nonces for 1–4 zeros: all the same). It has not been clicked through in a real browser here: please open it
    once in the classroom browser before Lecture 3. With the new block 1 text, 5 zeros needs 33,73,814 tries (about three
    times the average of 10,48,576; luck): about 40 seconds in node here, maybe a minute or two in a classroom browser.

## Please check: chapter names and numbers

The Read-more slides give **chapter names, not numbers**, written from general knowledge of the books:
- Kaushik (2nd ed.): "introduction chapter", "chapter on how blockchain works", "chapter on cryptography and
  hashing", "chapter on blockchain applications" — please check these against your copy and add page numbers.
- Narayanan et al. (2016): Introduction to Cryptography and Cryptocurrencies; Mechanics of Bitcoin; Bitcoin Mining;
  Bitcoin and Anonymity (chapters 1, 3, 5, 6 from memory) — please check.
- Furlonger & Uzureau: "chapters on business adoption" — general; please name the chapter.
- Bitcoin white paper "sections 4–6" (proof of work, network, incentive) — from memory; please check.

## Please check: web facts (read 19 Dec 2026)

| Fact on slide | Source |
|---|---|
| White paper 31 Oct 2008 | https://bitcoin.org/bitcoin.pdf ; World Economic Forum story |
| Genesis block 3 Jan 2009, Times headline | https://help.blockstream.com/education/fundamentals/getting-started/who-created-bitcoin |
| Ethereum launch 30 Jul 2015 | https://ethereum.org/en/ethereum-history-founder-and-ownership/ |
| Hyperledger announced 17 Dec 2015 | https://www.linuxfoundation.org/press/press-release/linux-foundation-unites-industry-leaders-to-advance-blockchain-technology |
| Ethereum Merge 15 Sep 2022, ~99.95% less energy | https://ethereum.org/content/roadmap/merge/index.md |
| RBI e₹-W pilot 1 Nov 2022, 9 banks | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616 |
| RBI e₹-R pilot 1 Dec 2022, 4 banks, 4 cities first | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54773 |
| 30% tax on VDA income, no set-off of losses, 1% TDS (Finance Act 2022) | https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda- |
| UPI Nov 2026: 24.72 bn payments, ₹31.13 lakh crore (NPCI) | https://inc42.com/buzz/upi-transactions-fall-2-9-mom-to-24-72-bn-in-november/ |
| Market 2025: USD 24.46 / 31.18 / 38.00 / 57.7 bn | Mordor Intelligence, Fortune Business Insights, Global Market Insights, Grand View Research (URLs in 07_sources.md) |
| North America share 34.05% / 37.2% / 39.00% / 43.80%; Asia-Pacific fastest | same four reports |
| Long Blockchain: stock up >380% intraday (Dec 2017); SEC charges (2021) | https://www.sec.gov/news/press-release/2021-121 |
| Ethereum Classic 51% attack: 12 double spends, 2,19,500 ETC (~USD 1.1 m) | https://medium.com/the-coinbase-blog/ethereum-classic-etc-is-currently-being-51-attacked-33be13ce32de |
| 2.78–3.79 million bitcoins lost (Chainalysis, 2017) | https://fortune.com/2017/11/25/lost-bitcoins |
| DPDP Act 2023 sec. 12: right to correction and erasure | https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf |
| Walmart + IBM, Hyperledger Fabric: mangoes ~7 days → 2.2 s | https://lfdecentralizedtrust.org/case-studies/walmart-case-study |
| TradeLens discontinued (29 Nov 2022) | https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens |

Extra notes:
- **Tax law:** the new Income-tax Act 2025 replaced the 1961 Act from 1 April 2026, so the section numbers 115BBH and
  194S may have new numbers. The slides avoid section numbers and say "since the Finance Act 2022"; please check the
  current section and the TDS limits before class.
- **Market numbers** are each firm's own estimate; the slides always name the firm and year.
- **UPI hook** uses NPCI's November 2026 figure as reported by Inc42; please check on NPCI's own statistics page.

## Example numbers (made up, labelled on the slides)
Riya/Arif/Mina/Tapan payments and the toy chain; tax example (₹20,000 → ₹30,000); proof-of-stake stakes and picks;
4-member vote; SKF mark sheet (roll 23, marks 68 vs 88); Ganga Jute Co-op (40 weavers, 400 bags, 380 counted,
8-week pilot); pseudonymous addresses.

## Changes after your review (20 Dec)

- **Item 3, SKF mark sheets (L3).** The worked-example slide now says the hash is *published*, and adds your line on the
  slide and in the notes: "SKF can put the hash on its own verification page. A chain is needed only when several
  colleges issue and check the sheets." Q2 now reads "Several colleges share one chain to issue and check mark sheets…";
  its note adds that with SKF as the only issuer, no chain is needed. The erasure picture's footnote now says "one chain
  shared by several colleges' mark-sheet offices". L2's "pick the kind" table row for SKF's own mark sheets now says
  "database or private" (one issuer).
- **Item 6, video 1-02 Tamper step** (video since replaced by 1-02b; see the next section). All four blocks are now on screen (same places as step 10), blocks 2, 3 and 4
  under a red "redo blocks 2, 3 and 4" band, so the caption "redo blocks 2–4: 14,018 tries" matches the screen. The
  number is unchanged and asserted in u1_numbers.py and the animation script.
- **Item 17, video 1-02 at about 22 s.** The red "Riya pays Arif 500" chip now slides in from the right at its final
  height, inside the pool, well below the step bar and the title. Video re-rendered once (84 s, 10 steps + recap);
  contact sheet, storyboard, cover and numbers file remade; the L2 deck uses the new video, cover and contact sheet.
- **Item 15, L1 timeline.** A small tick for every year; year labels only where no event is within half a year. So
  2009, 2016 and 2023 have ticks but no label, and every dot sits at its true date with nothing under it.
- **Item 14, digit grouping.** Indian style everywhere: the proof-of-work picture and interactive now read 11,38,124
  and 10,48,576 (the interactive has its own grouping function, checked against Python with node); the Ethereum Classic
  case reads 2,19,500 ETC on the slide and in the notes. Numbers below 1,00,000 look the same in both styles.
- **Item 19, MCQ letters.** New answer patterns: L1 C, B, D · L2 A, D, B · L3 B, C, A · L4 D, A, C.
- **Item 20, TradeLens.** L4 keeps TradeLens as its one failure-case slide (its note points to Lecture 11, the main
  use). L4 Q2 is no longer about TradeLens: it now asks why the Ganga Jute pilot starts small (step 4).
- **Item 21, Walmart.** L4 keeps it as Unit I's "Where this is used today". No other Unit I slide uses it.
- **Speaker notes.** Lines that opened with a label ("Ask:", "Tell them:", "Failure case.", "Where this is used
  today.", "Formal:", "Source:", "Lesson:", "Homework:" and the like) are reworded as plain speech.
- **Unit numbers.** Footers now print "Unit I · Lecture N" on every slide; figures, the interactive and the video
  footer already used "Unit I".

## 1-02b replaces 1-02 (20 Dec)

His decision: the new animation 1-02b "how a blockchain works" REPLACES the 1-02 "transaction journey" video, and one
chain and one set of numbers is used everywhere in Unit I. His numbers in the list (nonce 4608, 4,609 tries, 0862ea…,
7,213 tries, root 0c34ea60…, prev 00088ebc…) were from the first storyboard; the dates fix (all on 20 Dec 2026, 09:50 /
10:00 / 10:10) changed them. The decks use the current numbers below.

| item | old (1-02 chain) | his note (first 1-02b storyboard) | now (u1_numbers.py) |
|---|---|---|---|
| genesis block 0 "new coins to Riya 1000" | (block 1 "Bank pays Riya 1000", nonce 1075) | nonce 14716, hash 00088ebc… | nonce 566 (567 tries), hash 00072000… |
| block holding "Riya pays Arif 500" | block 2, nonce 617, 618 tries, hash 0003fecd… | block 1, nonce 4608, 4,609 tries, hash 0001f9… | block 1, nonce 1619, 1,620 tries, hash 0000f7db…, root 0c34ea60… |
| tamper ₹500 → ₹5000 | hash e827d8…, redo blocks 2–4: 14,018 tries | 0862ea…, 7,213 tries | hash e62067…, redo blocks 1–3: 16,187 tries (8,545 + 851 + 6,791); Riya's signature fails |
| tries ladder, 1–5 zeros | 6 / 618 / 618 / 52,513 / 11,38,124 (block 2) | — | 14 / 96 / 1,620 / 1,620 / 33,73,814 (block 1 header) |
| demo addresses (L3 privacy) | hash of "<name> public key (example)" | — | the video's addresses: Riya 87ba8517aa, Arif 90397b66be, Mina 1c652e5f29 |

What changed:
1. **One source.** u1_numbers.py now makes the whole 1-02b chain (keys, signatures, Merkle roots, mining, rival and fake
   blocks, tamper test). The video, the four decks, the figures and the 1-03 interactive all read u1_numbers.json.
   how_numbers.py only runs u1_numbers.py; how_numbers.json is a copy of its part "how" (numbers unchanged).
   Every non-chain fact (facts table, market, players, tax, Ganga Jute, avalanche R → r, mark sheet, PoS) is as before.
2. **Video 1-02b (stage 1).** His speed plan: 11 steps, 113 s (8, 12, 10, 8, 8, 10, 10, 12, 10, 8, 12 + 5 s recap). Step
   10 Chain carries his confirmations line. Not rendered yet: it waits for his OK on the new contact sheet.
3. **Lecture 2 deck.** Block anatomy is now block 1 (header of 6 fields + body of 4 payments); transaction flow says
   "signature OK?" and "block 1; nonce 1619"; the definition, worked example (nonce 0, 1, 2 fail, 1619 works, 1,620
   tries), Python slide ("mine blocks 0 and 1", 15 lines, 1-02b header format, real output), consensus picture (tries
   for blocks 0–3: 567, 1,620, 3,191, 572), three things and MCQ 2 (1,620 tries; answer still D) all use the new chain.
   The video slide shows the 1-02b cover frame as a picture until the mp4 exists; the six-frames slide shows the 1-02b
   contact sheet. Notes: "Play the 113-second animation", 11 steps.
4. **Lecture 3 deck.** Recap "block 1, nonce 1619"; tamper picture redrawn (blocks 0–3, edit in block 1, block 2's
   link breaks, Riya's signature fails, 16,187 tries, "the signature check still says no"); ladder picture and notes
   from the new block 1 header; the keys slide's note now says the Lecture 2 animation showed Riya signing.
5. **1-03 interactive.** The default block text is the block 1 header (prev 00072000…, time 2026-12-20 10:00, root
   0c34ea60…, target 000); Mine finds nonce 1619 in 1,620 tries, the same as Python (checked with node, all 5 ladder
   rows too). The table under it comes from the same script.
6. **Lecture 1 and 4.** L1's shared notebook (picture and Python) now starts "new coins to Riya 1000"; the definition
   says block 1. L4's unit summary says "block 1, nonce 1619, hash 0000f7…".
7. **Old files** moved, not deleted, to 04_visuals/old/ (mp4, contact sheet, storyboard, cover, numbers, corrections,
   frame folders; make_tx_animation.py in old/code/). No deck points to them.
8. MCQ letters kept: L1 C, B, D · L2 A, D, B · L3 B, C, A · L4 D, A, C.

Please check / decide:
- Keys and signatures now appear in Lecture 2 (overview), before Lecture 3 teaches keys under "rights". Keep, or move
  the video to Lecture 3?
- With the new block 1 text, 4 zeros needs no extra tries (its hash already starts 0000). The ladder picture says
  "Lucky". Keep this real result, or would you prefer a block text where every step grows (the chain would change)?
- The interactive's ladder keeps "target 000" in the block text and only changes the check; a real chain would write
  the new target into the header.
