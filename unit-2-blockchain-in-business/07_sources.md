# Unit II · Sources (Blockchain, GE 5B-05, Lectures 5–8)

## Books (session plan and syllabus)
- Anshul Kaushik, *Block Chain & Crypto Currencies*, 2nd ed., Khanna Publishing, 2021 (session plan text book).
  Read-more slides name a chapter by topic only ("chapter on blockchain applications", "chapter on blockchain vs
  databases", "chapter on blockchain in business"); please check the real chapter names.
- David Furlonger & Christophe Uzureau, *The Real Business of Blockchain*, 1st ed., Harvard Business Review Press, 2019
  (session plan reference). Used for the five elements and the blockchain spectrum (Lecture 7) and as the base of the
  six action principles. Chapter names on the Read-more slides ("the blockchain spectrum", "judging use cases",
  "building a strategy") are written from memory: please check.
- Clayton M. Christensen, *The Innovator's Dilemma*, Harvard Business School Press, 1997 (origin of "sustaining" and
  "disruptive" innovation; named in speaker notes only).

## Papers and articles
- K. Wüst and A. Gervais, "Do you need a Blockchain?", 2018 Crypto Valley Conference on Blockchain Technology (CVCBT),
  DOI 10.1109/CVCBT.2018.00011. https://eprint.iacr.org/2017/375 and https://discovery.ucl.ac.uk/10182342/1/2017-375.pdf
  (read 19 Dec 2026). Figure 1 (six-question flow) and Table I (throughput, latency, writers) used in Lecture 6, the
  interactive page and the Python slide.
- M. Iansiti and K. R. Lakhani, "The Truth About Blockchain", Harvard Business Review, Jan–Feb 2017 (reprint R1701J).
  Copy read at https://enterprisersproject.com/sites/default/files/the_truth_about_blockchain.pdf (19 Dec 2026).
  Novelty × coordination 2×2 and its four examples; "foundational, not disruptive" (Lecture 5).

## Web facts (read on 19 Dec 2026 unless the row says 20 Dec 2026; facts change, please check before class)
| Fact on a slide | Lecture | Source |
|---|---|---|
| Walmart mango trace: about 7 days → 2.2 seconds; Hyperledger Fabric with IBM; pilots announced Oct 2016 | 5 | https://lfdecentralizedtrust.org/case-studies/walmart-case-study |
| IBBIC: 15 Indian banks, letters of credit on blockchain (2021) | 5 | https://www.fintechfutures.com/blockchain-crypto-digital-assets/major-indian-banks-join-trade-finance-blockchain-project-ibbic |
| Estonia: E-Health Foundation project (2016) uses blockchain for health-record activity logs | 5 | https://e-estonia.com/blockchain-healthcare-estonian-experience/ |
| Georgia: NAPR + Bitfury, title-document hashes on the Bitcoin blockchain; MOUs Apr 2016, Feb 2017 | 5 | https://www.newamerica.org/insights/blockchain-for-property-rights-georgia/ |
| MIT: digital diplomas (Blockcerts) for 111 graduates, 2017; employers verify online | 5 | https://news.mit.edu/2017/mit-debuts-secure-digital-diploma-using-bitcoin-blockchain-technology-1017 |
| Steam stopped bitcoin payments, 6 Dec 2017; fee ~20 US cents → ~20 US dollars; price swings | 5, 8 | https://www.engadget.com/2017/12/06/steam-no-longer-accepts-bitcoin/ |
| ASX stopped its blockchain-based CHESS replacement after an Accenture review; A$245–255m pre-tax write-off (Nov 2022) | 6, 8 | https://www.itnews.com.au/news/asx-axes-blockchain-based-core-replacement-587904 |
| we.trade: 12 banks set it up in 2017, Hyperledger, commercial launch 2019, shutting down June 2022 | 7, 8 | https://www.fintechfutures.com/blockchain-crypto-digital-assets/blockchain-based-trade-finance-platform-we-trade-shuts-shop |
| Furlonger & Uzureau five elements and spectrum (inspired / complete / enhanced) | 7 | book; summary at https://blog.irvingwb.com/blog/2020/10/the-real-business-of-blockchain.html |
| Broadridge DLR (Distributed Ledger Repo): banks settle repo trades (short loans backed by bonds) on a shared ledger; average $385 billion a day in Oct 2025, up 492% from $65 billion a day in Oct 2024 (press release 10 Nov 2025). Read 20 Dec 2026 | 5 | https://www.nasdaq.com/press-release/broadridges-distributed-ledger-repo-platform-processes-385-billion-average-daily |
| IBBIC is now IBDIC (Indian Banks' Digital Infrastructure Company), 18 banks; Lok Sabha answer: still scoping domestic letters of credit on blockchain, so the deck says "planned". Read 20 Dec 2026 | 5 | https://eparlib.nic.in/bitstream/123456789/2972522/1/AU209.pdf |

The same facts, with the date read, are in the `FACTS` table of `04_visuals/code/u2_numbers.py` (and `u2_numbers.json`).

## Teaching examples (made up, labelled on the slides)
- Ganga Jute Co-op (course-wide example business): all its numbers are example numbers (trace time 5 days and 6 calls,
  ₹150 / ₹250 weaver share of a ₹1,000 bag, criteria scores 12 and 2 of 12, pilot ₹1,20,000 cost and ₹15,000 a month,
  payback month 8, governance answers, the one-page plan).
- College library register, the sweet shop plan, UPI payment (Riya pays Arif ₹500, course-wide example).
- Bag B123 and weaver W07 in the Lecture 5 Python toy ledger.

## Images and licences
All pictures are drawn by `04_visuals/code/make_u2_figs.py` with matplotlib. No photos, logos or copied images.
Hashes on the Lecture 5 Python slide come from Python hashlib, run here.
