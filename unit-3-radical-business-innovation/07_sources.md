# Unit III sources · Blockchain (GE 5B-05) · Blockchain and radical business innovation (Lectures 9–12)

## Books (named in the session plan and syllabus)
- Anshul Kaushik, *Block Chain & Crypto Currencies*, 2nd ed., Khanna Publishing, 2021 (session-plan text book). Read more slides of L9–L12 name chapters by topic only (no chapter numbers).
- Furlonger & Uzureau, *The Real Business of Blockchain*, 1st ed., Harvard Business Review Press, 2019 (reference). Chapters named by topic only.
- Narayanan, Bonneau, Felten, Miller & Goldfeder, *Bitcoin and Cryptocurrency Technologies*, 1st ed., Princeton University Press, 2016 (L10 read more: its chapter on altcoins).
- Wüst & Gervais, *Do you need a Blockchain?*, IEEE CVCBT 2018 (L12 read more; the Unit II flowchart).

## Primary sources and papers
- Szabo, N. (1994), 'Smart Contracts' (the essay that named the idea): https://www.fon.hum.uva.nl/rob/Courses/InformationInSpeech/CDROM/Literature/LOTwinterschool2006/szabo.best.vwh.net/smart.contracts.html (read 20 Dec 2026; page reads 'Copyright (c) 1994 by Nick Szabo'). L11.
- Szabo, N. (1997), 'Formalizing and Securing Relationships on Public Networks', First Monday 2(9): https://www.firstmonday.org/ojs/index.php/fm/article/view/548/0 (read 19 Dec 2026). Vending-machine idea of a smart contract (L11).
- Androulaki et al. (2018), 'Hyperledger Fabric: A Distributed Operating System for Permissioned Blockchains', EuroSys 2018: https://arxiv.org/abs/1801.10228 (read 19 Dec 2026). L9 platform slide.
- SHA-256: NIST FIPS 180-4; every hash in this unit is computed with Python hashlib (u3_numbers.py, make_escrow_animation.py).

## Web facts (each is in the FACTS table of 04_visuals/code/u3_numbers.py)

| Key | Fact | Number | Source | Read on |
|---|---|---|---|---|
| eth_sale | Ethereum's ether sale (crowd sale): 42 days ending 2 Sep 2014; price started at 2000 ETH per BTC for 14 days, then fell linearly to 1337 ETH per BTC; two endowment pools, each 0.099x the ether sold (early contributors; foundation) | 2000 -> 1337 ETH per BTC; 0.099x + 0.099x | https://blog.ethereum.org/2014/07/22/launching-the-ether-sale | 19 Dec 2026 |
| eth_raised | Ethereum crowd sale July-August 2014 raised about 31,000 BTC (about USD 18 million then); main network launched (genesis block) 30 July 2015 | 31,000 BTC ~ USD 18 million; 30 Jul 2015 | https://ethereum.org/ethereum-history-founder-and-ownership/ | 19 Dec 2026 |
| ey_2017 | EY study of the top 141 ICOs of 2017 (87% of all ICO money): 86% below listing price, 30% lost substantially all value, only 29% had prototypes or working products (published Oct 2018) | 141; 86%; 30%; 29% | https://www.ey.com/en_cz/news/2018/10/i-c-o-portfolio-is-down-by-sixty-six-percent-in-the-first-half-according-to-ey-study | 19 Dec 2026 |
| bitconnect | SEC charged BitConnect (1 Sep 2021): an unregistered, fraudulent 'Lending Program' offered from early 2017 to January 2018, promising very high returns from a 'trading bot'; retail investors defrauded of about USD 2 billion (alleged) | USD 2 billion | https://www.sec.gov/news/press-release/2021-172 | 19 Dec 2026 |
| sec_dao | SEC Report of Investigation (25 July 2017): tokens sold by The DAO were securities; US securities laws apply to such token sales | 25 Jul 2017 | https://www.sec.gov/news/press-release/2017-131 | 19 Dec 2026 |
| dao_numbers | The DAO (2016) sold about 1.15 billion DAO Tokens for about 12 million ETH (about USD 150 million); from 17 June 2016 an attacker diverted about 3.6 million ETH (one third); Ethereum hard fork active 20 July 2016 | 12 million ETH; USD 150 million; 3.6 million ETH; 17 Jun 2016; 20 Jul 2016 | https://api.iosco.org/library/ico-statements/United%20States%20-%20SEC%20-%20Report%20of%20Investigation%20into%20the%20DAO.pdf | 19 Dec 2026 |
| finma | Swiss regulator FINMA's ICO guidelines (16 Feb 2018) sort tokens into payment tokens (cryptocurrencies), utility tokens (access to an app or service) and asset tokens (like shares, bonds, claims) | 3 types; 16 Feb 2018 | https://www.finma.ch/en/news/2018/02/20180216-mm-ico-wegleitung/ | 19 Dec 2026 |
| vda_tax | India: income from transfer of virtual digital assets taxed at 30% (plus surcharge and cess), only cost deductible, losses not set off (sec. 115BBH); 1% TDS on transfers (sec. 194S); Finance Act 2022 | 30%; 1% TDS | https://incometaxindia.gov.in/w/taxation-of-virtual-digital-asset-vda- | 19 Dec 2026 |
| amb | Amazon Managed Blockchain (blockchain as a service) generally available 30 Apr 2019 (Hyperledger Fabric first; Ethereum added later) | 30 Apr 2019 | https://aws.amazon.com/about-aws/whats-new/2019/04/introducing-amazon-managed-blockchain | 19 Dec 2026 |
| azure_bc | Microsoft retired Azure Blockchain Service: customers told to migrate their data by 10 Sep 2021 | 10 Sep 2021 | https://azure.microsoft.com/da-dk/solutions/architecture/blockchain-workflow-application/ | 19 Dec 2026 |
| fabric | Hyperledger Fabric: open-source system for permissioned blockchains, one of the Hyperledger projects hosted by the Linux Foundation (Androulaki et al., EuroSys 2018) | permissioned | https://arxiv.org/abs/1801.10228 | 19 Dec 2026 |
| tradelens | Maersk and IBM to discontinue TradeLens (shipping data platform announced 2018): 'full global industry collaboration has not been achieved'; platform offline by end of Q1 2023 (announced 29 Nov 2022) | 2018 -> Q1 2023 | https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens | 19 Dec 2026 |
| up_p2p | UPPCL launches peer-to-peer (P2P) solar power trading pilot in Lucknow (22 Dec 2020), led by India Smart Grid Forum on Power Ledger software: 12 participants (9 with rooftop solar, 3 buyers); first three months simulated trading | 12 = 9 + 3; 22 Dec 2020 | https://www.powerledger.io/media/uttar-pradesh-power-corporation-limited-launches-first-p2p-solar-power-trading-in-south-asia | 19 Dec 2026 |
| ddl_p2p | Tata Power-DDL live P2P solar energy trading pilot in Delhi (9 Mar 2021) with Power Ledger and ISGF: 65 prosumers and 75 consumers, 140 buildings; trial until June 2021 | 65 + 75 = 140; 9 Mar 2021 | https://www.tatapower-ddl.com/pr-details/199/1658486/tata-power-ddl-rolls-out-live-peer-to-peer-(p2p)-solar-energy-trading,-a-first-of-its-kind-pilot-project-in-delhi | 19 Dec 2026 |
| szabo | Nick Szabo named and described smart contracts in his 1994 essay 'Smart Contracts'; his 1997 essay 'Formalizing and Securing Relationships on Public Networks' uses the vending machine as the first, simple example | 1994 (name); 1997 (vending-machine essay) | https://www.fon.hum.uva.nl/rob/Courses/InformationInSpeech/CDROM/Literature/LOTwinterschool2006/szabo.best.vwh.net/smart.contracts.html ; https://www.firstmonday.org/ojs/index.php/fm/article/view/548/0 | 20 Dec 2026 |

## Used where
- L9: amb, azure_bc, fabric, eth_raised (launch date).
- L10: eth_sale, eth_raised, ey_2017, bitconnect, sec_dao, finma, vda_tax.
- L11: szabo, dao_numbers, sec_dao, up_p2p, ddl_p2p, tradelens. 'Where this is used today' slide = up_p2p + ddl_p2p.
- L12: re-uses the cases above (TradeLens and The DAO only as one case-map row each).
- L12 canvas rule (changed 20 Dec 2026): questions 1–3 are gates (follow Unit II Lecture 6's flow, Wüst & Gervais 2018); then 5–6 yes pilot, 3–4 small test.

## Teaching examples (made up, labelled 'example' on every slide that uses them)
- Ganga Jute Co-op (40 weavers, Kolkata exporter, shops abroad): yearly costs, break-even, shared network costs (L9); token sale 10,00,000 tokens at ₹2 (L10, interactive); escrow ₹50,000 for 500 bags, deadline day 10 (L11, animation); canvas answers and scores (L12).
- Durga Puja coupons ₹100 × 500 (L10). P2P solar tariffs ₹6 / ₹8 / ₹3 per kWh (L11). SKF certificate check (L12).

## Images and licences
- All pictures are drawn by matplotlib from the numbers files; no photos, logos or copyrighted images. The animation's corner watermark is the lecturer's own photo (shared/anim_base.py).
- Fonts: Inter (SIL Open Font License), DejaVu Sans Mono.
