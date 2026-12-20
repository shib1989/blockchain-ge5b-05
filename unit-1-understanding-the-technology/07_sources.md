# Unit I · Sources (Blockchain GE 5B-05, Lectures 1–4)

All web pages were read on 19 December 2026. Review changes of 20 December 2026 added no new web facts (only number style and slide wording changed). Facts change (tax rules, market estimates, pilots): check before quoting.

## Books (from the session plan and syllabus)
- Anshul Kaushik, *Block Chain & Crypto Currencies*, 2nd ed., Khanna Publishing, 2021 (session plan text book). Chapters named by topic on the Read-more slides; please check chapter names and numbers in the copy you use.
- Hegadekatti, *Fundamentals of Blockchain Technology*, 1st ed., Khanna Publishing, 2021.
- Tailor Jacobs, *Blockchain: A Step-by-step Guide for Beginners*, 1st ed., CreateSpace, 2017 (syllabus text book).
- David Furlonger & Christophe Uzureau, *The Real Business of Blockchain*, 1st ed., Harvard Business Review Press, 2019.
- Narayanan, Bonneau, Felten, Miller & Goldfeder, *Bitcoin and Cryptocurrency Technologies*, 1st ed., Princeton University Press, 2016 (chapters cited by name: Introduction to Cryptography and Cryptocurrencies; Mechanics of Bitcoin; Bitcoin Mining; Bitcoin and Anonymity).

## Primary sources and standards
- Satoshi Nakamoto, *Bitcoin: A Peer-to-Peer Electronic Cash System* (2008), https://bitcoin.org/bitcoin.pdf
- NIST FIPS 180-4, *Secure Hash Standard* (2015): SHA-256. All hashes in the decks, figures, animation and interactive are computed with Python hashlib (and checked against the page's own JavaScript SHA-256).
- Castro & Liskov, *Practical Byzantine Fault Tolerance*, OSDI 1999.
- Digital Personal Data Protection Act 2023, India Code: https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf

## Web facts used on slides (fact · number · source · date read)

| Key | Fact | Number | Source | Read |
|---|---|---|---|---|
| whitepaper | Bitcoin white paper posted by Satoshi Nakamoto (pen-name) | 31 Oct 2008 | https://www.weforum.org/stories/all/bitcoin-is-ten-years-old-this-is-how-it-began-and-where-its-headed/ ; paper: https://bitcoin.org/bitcoin.pdf | 2026-12-19 |
| genesis | Bitcoin genesis block (block 0) mined; carries The Times headline 'Chancellor on brink of second bailout for banks' | 3 Jan 2009 | https://help.blockstream.com/education/fundamentals/getting-started/who-created-bitcoin | 2026-12-19 |
| ethereum | Ethereum main network launched (genesis block mined) | 30 Jul 2015 | https://ethereum.org/en/ethereum-history-founder-and-ownership/ ; https://blog.ethereum.org/2015/07/30/ethereum-launches/ | 2026-12-19 |
| hyperledger | Linux Foundation announces the Hyperledger project: open-source ledger for business (founding names incl. Accenture, IBM, Intel, J.P. Morgan) | 17 Dec 2015 | https://www.linuxfoundation.org/press/press-release/linux-foundation-unites-industry-leaders-to-advance-blockchain-technology | 2026-12-19 |
| merge | Ethereum moves from proof of work to proof of stake (The Merge); energy use cut by about 99.95% | 15 Sep 2022 | https://ethereum.org/content/roadmap/merge/index.md | 2026-12-19 |
| erupee_w | RBI digital rupee wholesale pilot (e₹-W) starts; government-securities settlement; 9 banks | 1 Nov 2022 | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54616 | 2026-12-19 |
| erupee_r | RBI digital rupee retail pilot (e₹-R) starts; digital token that represents legal tender; 4 banks, 4 cities first | 1 Dec 2022 | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=54773 | 2026-12-19 |
| vda_tax | Income from transfer of virtual digital assets taxed at 30% (plus surcharge and cess), no deduction except cost; losses not set off (sec. 115BBH, Finance Act 2022); 1% TDS (sec. 194S) | 30% | https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda- | 2026-12-19 |
| upi_nov26 | UPI payments in November 2026 (NPCI data) | 24.72 billion, ₹31.13 lakh crore | https://inc42.com/buzz/upi-transactions-fall-2-9-mom-to-24-72-bn-in-november/ | 2026-12-19 |
| mkt_fbi | Blockchain market 2025, Fortune Business Insights; North America 43.80% | USD 31.18 bn | https://www.fortunebusinessinsights.com/industry-reports/blockchain-technology-market-100072 | 2026-12-19 |
| mkt_gvr | Blockchain market 2025, Grand View Research; North America 37.2% | USD 57.7 bn | https://www.grandviewresearch.com/industry-analysis/blockchain-technology-market | 2026-12-19 |
| mkt_mordor | Blockchain market 2025, Mordor Intelligence; North America 34.05%; Asia-Pacific fastest (63.4% CAGR to 2031) | USD 24.46 bn | https://www.mordorintelligence.com/industry-reports/blockchain-technology-market | 2026-12-19 |
| mkt_gmi | Blockchain market 2025, Global Market Insights; North America 39.00%; Asia Pacific fastest growing | USD 38.00 bn | https://www.gminsights.com/industry-analysis/blockchain-technology-market | 2026-12-19 |
| longbc | Long Island Iced Tea Co. announced a 'pivot' to blockchain (renamed Long Blockchain, Dec 2017); stock spiked more than 380% intraday; SEC later charged insider trading (2021) | 380% | https://www.sec.gov/news/press-release/2021-121 | 2026-12-19 |
| etc51 | 51% attack on Ethereum Classic detected by Coinbase on 5 Jan 2019: 12 double spends, 2,19,500 ETC (~USD 1.1 million) | 2,19,500 ETC | https://medium.com/the-coinbase-blog/ethereum-classic-etc-is-currently-being-51-attacked-33be13ce32de | 2026-12-19 |
| lost_btc | Chainalysis estimate (2017): 2.78 to 3.79 million bitcoins lost, 17% to 23% of bitcoins then existing | 2.78-3.79 million | https://fortune.com/2017/11/25/lost-bitcoins | 2026-12-19 |
| dpdp12 | Digital Personal Data Protection Act 2023, section 12: right to correction and erasure of personal data | sec. 12 | https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf | 2026-12-19 |
| walmart | Walmart with IBM on Hyperledger Fabric: tracing US mangoes went from almost 7 days to 2.2 seconds (projects announced Oct 2016) | 7 days -> 2.2 s | https://lfdecentralizedtrust.org/case-studies/walmart-case-study | 2026-12-19 |
| tradelens | Maersk and IBM discontinue TradeLens: 'full global industry collaboration has not been achieved'; offline by end of Q1 2023 | 29 Nov 2022 | https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens | 2026-12-19 |
| pbft | PBFT (practical Byzantine fault tolerance), Castro & Liskov, OSDI 1999: works with n = 3f + 1 members when at most f are faulty | 3f + 1 | Castro & Liskov, Practical Byzantine Fault Tolerance, OSDI 1999 (pmg.csail.mit.edu/papers/osdi99.pdf) | 2026-12-19 |
| btc_conf | Bitcoin white paper: a new block about every 10 minutes; the paper's table shows the attacker's chance falls fast as more blocks are added (z = 6 gives under 0.1% at 10% attacker power) | 10 min; 6 blocks | https://bitcoin.org/bitcoin.pdf (sections 4 and 11) | 2026-12-19 |

## Made-up teaching examples (not real records)
- Riya, Arif, Mina, Tapan, Bapi, Rina, Sonu, Mitu and their payments; the toy chain of the Lecture 2 animation 1-02b (genesis block 0 + blocks 1–3, a rival block 1, a fake block 1, target "000"), its Merkle roots, nonces, hashes, demo keys, addresses and ECDSA signatures are made by `04_visuals/code/u1_numbers.py` (the one source since 20 Dec 2026).
- Python `cryptography` package (ECDSA on secp256k1, deterministic signing, RFC 6979) for the demo keys and signatures; the keys come from fixed numbers so every run is the same (never make real keys this way).
- Bitcoin genesis block date in the 1-02b animation (step 1): https://en.bitcoin.it/wiki/Genesis_block (please check; same date as the facts table above).
- The crypto-tax worked example (buy ₹20,000, sell ₹30,000), proof-of-stake stakes (50/30/20) and picks (seed 0), the 4-member vote.
- The SKF mark-sheet record (roll 23, marks 68/88) and its hashes.
- Ganga Jute Co-op (40 weavers, 400-bag batch, 380 counted, 8-week pilot): example business.
- Pseudonymous addresses: first 10 letters of SHA-256 of example key text.

## Images
- No photos, logos or third-party images. Every picture is drawn with matplotlib by `make_u1_figs.py` / `make_how_it_works_animation.py` (the old 1-02 video's script is kept in `04_visuals/old/code/`). The animation's corner watermark is the lecturer's own photo (shared/anim_base.py).
