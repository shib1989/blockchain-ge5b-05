// make_slides.js — Blockchain (GE 5B-05) · Unit I "Understanding the technology" · Lectures 1–4, one deck per lecture.
// Every number comes from u1_numbers.json (made by u1_numbers.py, the one source); every picture from make_u1_figs.py,
// the animation 1-02b from make_how_it_works_animation.py, the interactive picture from make_u1_figs.py (1-03-pow-ladder.png).
// Since 20 Dec 2026 the Lecture 2 video is 1-02b "how a blockchain works" (it replaced 1-02); the toy chain is its chain:
// block 0 (genesis) gives Riya 1000 new coins; block 1 holds Riya pays Arif 500 and three more payments.
// Run: python3 u1_numbers.py && python3 make_u1_figs.py && NODE_PATH=/tmp/pg/node_modules node make_slides.js [1 2 3 4]
// Then: python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
const path = require("path");
const B = require("/mnt/project-files/course-materials/blockchain/shared/bc_base.js");
const UNIT = path.resolve(__dirname, "../..");
const N = require("./u1_numbers.json");
const H = B.init({ unit: "I", unitTitle: "Understanding the technology", unitDir: UNIT,
  steps: [["1", "How it began"], ["2", "Protocols"], ["3", "Design principles"], ["4", "Business framework"]] });
const { nt, assert } = H;
const { BOOKS, DATA } = B;
const F = Object.fromEntries(N.facts.map((f) => [f.key, f]));
const CH = N.toy_chain.blocks, B0 = CH[0], B1 = CH[1], B2 = CH[2];
const T = N.tamper, A = N.avalanche, M = N.market, G = N.ganga, X = N.tax, P = N.pos, V = N.vote, LD = N.ladder, MS = N.marksheet;
const inr = (x) => Number(x).toLocaleString("en-IN");
const h6 = (h) => h.slice(0, 6) + "…", h12 = (h) => h.slice(0, 12) + "…";
const MAP = "Unit I map: four lectures, one chain";
assert(B1.txs[0] === "Riya pays Arif 500" && B1.hash.startsWith("000") && B2.prev === B1.hash && T.block === 1 && T.redo.length === 3);
const HOW = N.how, VID = "1-02b-how-a-blockchain-works-animation", VLEN = 113, VSTEPS = 11;   // speed plan: 11 steps + 5 s recap
const fs = require("fs");

const decks = {};

// ======================================================================= Lecture 1
decks[1] = () => H.build("lecture-01-how-blockchain-began", "Lecture 1: How blockchain began, and the landscape", () => {
  const S = "Lecture 1";
  H.titleSlide(S, "How blockchain began, and the landscape today", 1,
    nt("Welcome to Blockchain, Generic Elective GE 5B-05. This is Lecture 1 of 19.",
       "Today: what a blockchain is, why we study it, where it came from, and how big the business is.",
       "No coding background is needed. One small payment runs through the whole unit: Riya pays Arif ₹500.",
       "By the end you can tell the story from 2008 to India's digital rupee."));
  H.hook(S, "₹500 by UPI: who keeps the record?", "₹500", "Riya pays Arif for fish, Chinsurah market",
    [["Riya's bank"], ["NPCI switch"], ["Arif's bank"]],
    `UPI, November 2026: ${F.upi_nov26.number.split(",")[0]} payments. Each one sits in banks' own books.`,
    nt("You paid ₹500 by UPI. Where is the proof that you paid?",
       "The proof sits in your bank's book and Arif's bank's book, joined by the NPCI switch. You trust them to keep it right.",
       `NPCI data: ${F.upi_nov26.number} in November 2026. It works very well. But a few parties keep all the books.`,
       "Blockchain asks a different question: what if everyone kept the same book, and nobody could quietly edit it?"));
  H.trans(S, "From UPI to a shared record", "What you know: UPI", "Fast. Banks keep the record.",
    "Today: blockchain", "Everyone keeps one shared record.",
    nt("This is the first lecture, so the starting point is something you use every day: UPI.",
       "In UPI the record keepers are banks. If a bank's book is wrong, you must ask the bank to fix it.",
       "A blockchain gives a copy of the same book to many computers, so no single party controls the record.",
       "The formal names are centralised ledger (one keeper) and distributed ledger (shared copies)."),
    "Both ideas in one picture.");
  H.picture(S, "1-01-one-book-vs-shared.png", "Left: four people send payments through one bank's ledger. Right: four copies of the same notebook; Mina's edited copy is outvoted",
    nt("Left: today. Riya, Arif, Mina and Tapan all go through one bank's ledger. Fast, but one party holds the only book.",
       "Right: the blockchain idea. Each person holds a copy of the same page.",
       "Mina secretly changes ₹500 to ₹5000 in her copy. The other three copies disagree, so her edit is caught.",
       "Ledger means account book. Distributed ledger means the account book is shared among many."));
  H.cards(S, "Why blockchain is taught", [["Trust", "No single keeper needed."], ["Tamper-proof", "Secret edits get caught."],
    ["India now", "RBI e₹ pilots; crypto tax."]],
    nt("Why this subject? Three reasons.",
       "One: it lets people who do not fully trust each other share one record without a middle party.",
       "Two: old entries cannot be quietly changed, which matters for money, land records and certificates.",
       "Three: it is real in India today: the RBI runs digital rupee pilots and the tax law names crypto income."),
    "So what is a blockchain?", { num: true, hot: 0 });
  H.definition(S, "Definition: a chain of locked pages",
    "Blockchain: a shared record book whose pages (blocks) lock to the page before.",
    "Input", "Riya pays Arif ₹500", "add a block", "Output", "block 1 on every copy",
    nt("One input, one output. Input: one payment, Riya pays Arif ₹500.",
       `The network packs it into block 1 and locks it to block 0, the first block. Output: block 1 with fingerprint ${B1.hash.slice(0, 8)}…, copied to every computer.`,
       "Fingerprint here means a hash: a short code computed from the whole page. Lecture 3 explains it fully.",
       "In formal words, a blockchain is a distributed, append-only ledger of blocks linked by cryptographic hashes."));
  H.picture(S, "1-01-nutshell.png", "The whole subject on one line: the technology, fit a business, new business models, risks and rules, the future and your plan",
    nt("This is the whole subject on one picture. Five boxes, five units, nineteen lectures.",
       "Unit I: how the technology works. Unit II: when it is the right business answer. Unit III: new business models.",
       "Unit IV: risks, value, people and law. Unit V: where it is going, and you design your own paper prototype.",
       "So this much it is: only Unit I is technical, and the rest is business."));
  H.outcomes(S, ["Trace the origins", "From the 2008 paper to India's e₹."], ["Describe the landscape", "Market size, geographies, major players."], "1.1 and 1.2", "CO1");
  H.unitMap(S, MAP, 0, nt("Unit I has four lectures, all for CO1: understand the landscape, protocols and design principles.",
    "Lecture 2: kinds of chains and how a payment gets in. Lecture 3: security, privacy and rights.",
    "Lecture 4: a business framework for bringing a blockchain into a real firm.",
    "Today is Lecture 1, in red."), "Start with the story.");
  H.picture(S, "1-01-timeline.png", "Timeline: Bitcoin white paper 31 Oct 2008, genesis block 3 Jan 2009, Ethereum 30 Jul 2015, Hyperledger 17 Dec 2015, Ethereum proof of stake 15 Sep 2022, RBI e₹ pilots Nov–Dec 2022",
    nt(`${F.whitepaper.number}: a nine-page paper by 'Satoshi Nakamoto', a pen-name, describes Bitcoin.`,
       `${F.genesis.number}: the first block, called the genesis block, is created. ${F.ethereum.number}: Ethereum adds programs to a chain.`,
       `${F.hyperledger.number}: the Linux Foundation starts Hyperledger, open-source chains for business.`,
       `${F.merge.number}: Ethereum drops mining for proof of stake. Nov–Dec 2022: RBI starts digital rupee pilots.`));
  H.cards(S, "Three waves in seven years", [["Money (2009)", "Bitcoin: cash, no bank."],
    ["Programs (2015)", "Ethereum: code on the chain."], ["Business (2015)", "Hyperledger: shared firm records."]],
    nt("Wave one, money: Bitcoin showed strangers can agree on who owns what, with no bank.",
       "Wave two, programs: Ethereum let people put small programs on the chain. Unit III calls them smart contracts.",
       "Wave three, business: IBM, Intel, Accenture, J.P. Morgan and others joined Hyperledger to build chains for firms.",
       "This subject is mostly about wave three: blockchain inside business."),
    "Now, the market.", { num: true, hot: 2 });
  H.bigStat(S, "The first block carried a newspaper headline", F.genesis.number, "Bitcoin's genesis block, block 0",
    "It quotes The Times: 'Chancellor on brink of second bailout for banks'.",
    nt("A nice fact to remember. The first block holds a headline from The Times of London, 3 January 2009.",
       "It proves the block was made on or after that day, and many read it as a comment on banks.",
       "The 2008 crisis, with banks rescued by governments, is the background of Bitcoin.",
       "Blockstream's history page tells this story, and the text is visible in the block itself."), null, B.NAVY);
  H.picture(S, "1-01-market-estimates.png", `Four 2025 market size estimates in billion US dollars: from ${M.low} to ${M.high}`,
    nt(`Market size, 2025, from four research firms: from USD ${M.low} billion to USD ${M.high} billion.`,
       `The highest is ${M.ratio} times the lowest. They count different things: some include services, some only software.`,
       "Rule for this course: always say which firm and which year. Estimates differ.",
       "USD bn means billions of US dollars. One billion is 100 crore."));
  H.picture(S, "1-01-geographies.png", "North America holds 34 to 44 percent of the market by firm; Asia-Pacific grows fastest",
    nt("Where is the money? North America is the biggest market in every report: 34% to 44% depending on the firm.",
       "Two firms, Mordor Intelligence and Global Market Insights, say Asia-Pacific grows fastest.",
       "India sits in Asia-Pacific: big IT services firms, a central bank pilot, and many startups.",
       "Again: the numbers differ by firm; the pattern (North America biggest, Asia-Pacific fastest) is shared."));
  H.picture(S, "1-01-players.png", "Companies named as key players: IBM in all 4 reports; AWS, Microsoft, Oracle in 3; Indian IT firms TCS, Infosys, Wipro, Tech Mahindra named",
    nt("Who are the big companies? We counted how many of the four reports name each company.",
       "IBM is named by all four. Amazon Web Services, Microsoft and Oracle by three: they sell blockchain as a cloud service.",
       "Indian IT firms appear too: TCS, Infosys, Wipro and Tech Mahindra build blockchain projects for clients.",
       "Specialists like Ripple (payments) and Consensys (Ethereum tools) also appear."));
  H.picture(S, "1-01-india.png", "India: RBI digital rupee wholesale pilot 1 Nov 2022 and retail pilot 1 Dec 2022; 30 percent tax on crypto gains",
    nt("India's landscape has two sides. Left: the RBI's own digital rupee, e₹, a central bank digital currency (CBDC).",
       "Wholesale pilot from 1 Nov 2022 with nine banks; retail pilot from 1 Dec 2022 in four cities first.",
       "Right: since the Finance Act 2022, income from virtual digital assets (VDA), such as crypto, is taxed at 30%.",
       "Also 1% TDS (tax deducted at source) on sales above a yearly limit. Tax law changes: check the current rules."));
  H.mathRows(S, "Worked example: tax on a crypto gain", [
    ["bought", `₹${inr(X.buy)}  (example numbers)`], ["sold", `₹${inr(X.sell)}`], ["gain", `₹${inr(X.sell)} − ₹${inr(X.buy)} = ₹${inr(X.gain)}`],
    ["tax 30%", `0.30 × ₹${inr(X.gain)} = ₹${inr(X.tax)}`, 20, true],
    ["other loss", `₹${inr(X.loss_other)} loss elsewhere: no set-off`]],
    nt("These are example numbers. A student buys a crypto token for ₹20,000 and sells it for ₹30,000.",
       `Gain: ₹${inr(X.gain)}. Tax at 30%: ₹${inr(X.tax)}, plus surcharge and cess. No other cost can be deducted.`,
       `If they lost ₹${inr(X.loss_other)} on another token, that loss cannot reduce this tax.`,
       "So the state recognises crypto income, and taxes it hard. Unit IV returns to regulation."),
    "Now see the shared-book idea in Python.", { step: 0.64 });
  H.codeSlide(S, "Python: three copies outvote an edit", N.py1,
    nt("Real output, captured by running this code.",
       "Three people hold a copy of the same page. Mina's copy is secretly changed to 5000.",
       "Counter counts identical copies; the version most copies hold is accepted.",
       "Real chains do more (Lecture 2), but this is the core idea: many copies, the honest majority wins."));
  H.bigStat(S, "When 'blockchain' was only a word", ">" + F.longbc.number, "intraday stock jump, Long Blockchain, Dec 2017",
    "An iced-tea firm renamed itself for blockchain. No real product. The SEC later charged insider trading.",
    nt("Now a case where the word alone was sold. Long Island Iced Tea Corp. renamed itself Long Blockchain in December 2017.",
       "Its share price jumped more than 380% in one day on the word alone.",
       "There was no working blockchain business. In 2021 the US SEC charged people with insider trading around it.",
       "So in this course we always ask what is shared, who keeps it, and why a normal database will not do."));
  H.bridge(S, "Lecture 2: Not one technology but many", "Public, private and consortium chains, and the journey of Riya's ₹500 into block 1.",
    nt("Today we saw what blockchain is, its origins, and the market around it.",
       "In the next lecture we see that there is no single 'blockchain'. Who may join and who may read changes everything.",
       "We also follow Riya's ₹500 step by step: broadcast, check, block, proof of work, link.",
       "For homework, ask a family member who keeps the record of their last UPI payment."));
  H.threeThings(S, [["Shared, locked book", "Copies everywhere; edits caught."], ["2008 → 2022", "Paper, Bitcoin, Ethereum, Hyperledger, e₹."],
    ["Estimates differ", "Name the firm and year."]],
    nt("Ask three students to say one each in their own words.",
       "1: a blockchain is a record book copied on many computers, with pages locked in order.",
       "2: the story: 2008 paper, 2009 first block, 2015 Ethereum and Hyperledger, 2022 India's e₹ pilots.",
       `3: market size: USD ${M.low} to ${M.high} billion in 2025, by firm. Always name the source.`));
  H.mcq(S, 1, "The Bitcoin white paper by 'Satoshi Nakamoto' came out in…", ["2015", "2009", "2008", "2022"], 2,
    nt("Answer: C. The white paper was posted on 31 October 2008.",
       "A, 2015, is when Ethereum and Hyperledger began.",
       "B, 2009, is the first block (genesis block), two months after the paper.",
       "D, 2022, is the RBI's digital rupee pilot and Ethereum's move to proof of stake."));
  H.mcq(S, 2, `Four firms give blockchain market sizes from USD ${M.low} to ${M.high} billion. The right way to quote it is…`,
    ["the average, as a fact", "name the firm and year", "only the lowest, to be safe", "the highest, to impress"], 1,
    nt("Answer: B. Estimates differ, so name the firm and the year with the number.",
       "A: an average of different definitions is not a fact about the market.",
       "C: the lowest is just as much one firm's estimate as the highest.",
       "D: picking the highest misleads the listener."));
  H.mcq(S, 3, "In the Python demo, Mina's edited copy is caught because…", ["a bank checks it", "Python blocks edits", "Mina told everyone", "the other copies outvote it"], 3,
    nt("Answer: D. Two of three copies agree, so the majority version is accepted and Mina's copy stands out.",
       "A: there is no bank in the shared-book idea; that is the point.",
       "B: Python does not stop edits; the code counts the copies.",
       "C: nobody needs to confess; comparing copies is enough."));
  H.readMore(S, [["Kaushik", BOOKS.kaushik + ": introduction chapter"], ["Narayanan", BOOKS.narayanan + ": Introduction"],
    ["Nakamoto", DATA.nakamoto]],
    "RBI press releases on e₹-W (1 Nov 2022) and e₹-R (1 Dec 2022); Income Tax Dept. page on VDA taxation; Linux Foundation (Hyperledger, 17 Dec 2015); ethereum.org; Blockstream; market reports by Fortune Business Insights, Grand View Research, Mordor Intelligence, Global Market Insights (2025); NPCI data via Inc42 (Nov 2026); US SEC press release 2021-121. Riya, Arif, Mina, Tapan: example names.",
    nt("Kaushik is the course text book in the session plan; start with its introduction to blockchain.",
       "Narayanan and others is free online and very clear on how Bitcoin began.",
       "The Bitcoin white paper is only nine pages: read sections 1 and 2 now, the rest after Lecture 2.",
       "All web facts were read on 19 December 2026; rules and market numbers change, so check before quoting."));
});

// ======================================================================= Lecture 2
decks[2] = () => H.build("lecture-02-protocols", "Lecture 2: Not one technology but many", () => {
  const S = "Lecture 2";
  H.titleSlide(S, "Not one technology but many: protocols and how they work", 2,
    nt("Lecture 2 of Unit I. Topic: key business protocols and how they work.",
       "We compare public, private and consortium chains, then follow one payment into a block.",
       "The same payment as last time: Riya pays Arif ₹500. Real SHA-256 numbers throughout.",
       "By the end you can explain how a chain checks and accepts a payment, without code."));
  H.hook(S, "Who may read the Puja donation book?", "3 kinds", "of record book, same donations",
    [["anyone in the para"], ["committee only"], ["5 para committees"]],
    "Open to all, one owner, or a group: chains differ the same way.",
    nt("Think of a Durga Puja committee's donation register.",
       "It could be open to anyone in the para, kept only by the committee, or shared by five para committees together.",
       "Same donations, three different answers to who may write and who may read.",
       "Blockchains differ in exactly this way: public, private and consortium."));
  H.trans(S, "From Lecture 1: one idea, many designs", "Last time (Lecture 1)", "A shared, locked book; its history.",
    "Today (Lecture 2)", "Who joins; how payments enter.",
    nt("Last time: a blockchain is a shared record book with locked pages; we saw its history and market.",
       "But Bitcoin, a bank's private chain and Hyperledger networks are built very differently.",
       "Today we sort them into three kinds, then watch one payment go through the rules of a public chain.",
       "The formal word for those rules is protocol."),
    "Why the kind matters.");
  H.cards(S, "Why protocols matter", [["Who joins", "Decides trust and privacy."], ["How agreed", "Decides speed and cost."],
    ["Wrong pick", "Wastes money, leaks data."]],
    nt("A protocol is the rule book every computer follows. Two choices matter most.",
       "Who may join: anyone, or only approved members. This sets who you must trust and who sees the data.",
       "How they agree on the next block: work, stake or votes. This sets speed, cost and energy.",
       "A business that picks the wrong kind pays for mining it does not need, or shows data to the world."),
    "Now the definition.", { num: true, hot: 2 });
  H.definition(S, "Definition: a protocol is the rule book",
    "Protocol: the shared rules nodes follow to check a payment and add a block.",
    "Input", "Riya pays Arif ₹500", "check, mine, verify", "Output", `block 1, nonce ${B1.nonce}`,
    nt("One input, one output. Input: Riya's payment of ₹500.",
       `The rules: check her balance, put it in a block, find a nonce, let others verify. Output: block 1 with nonce ${B1.nonce}.`,
       "Node means one computer that keeps a copy of the chain and follows the protocol.",
       "In formal words, a blockchain protocol defines transaction validity, block format and the consensus rule."));
  H.outcomes(S, ["Compare three kinds", "Public, private, consortium."], ["Explain one payment's journey", "How a protocol checks and accepts it."], "1.3 and 1.4", "CO1");
  H.unitMap(S, MAP, 1, nt("Unit I: four lectures for CO1.", "Lecture 1 (grey) gave the story and the landscape.",
    "Today, Lecture 2 in red: the kinds of chain and how a transaction is processed.",
    "Lecture 3 next: why the chain is secure, private and fair."), "First, the three kinds.");
  H.picture(S, "1-02-three-types.png", "Public: anyone joins and reads; private: one company decides; consortium: a group of firms each runs a copy",
    nt("Public, also called permissionless: anyone can join, add blocks and read. Bitcoin and Ethereum.",
       "Private: one company decides who joins; only its staff read. Useful inside one firm, but close to a normal database.",
       "Consortium: a group of firms each runs a copy and they share control, for example banks or a supply chain.",
       "Private and consortium are both permissioned: joining needs approval."));
  H.table(S, "Three kinds side by side", [["", "Public", "Private", "Consortium"],
    ["Who joins", "anyone", "one firm decides", "member firms"], ["Who reads", "anyone", "the firm", "members"],
    ["Speed", "slow", "fast", "fast"], ["Trust in", "maths and many copies", "the owner", "the group's rules"],
    ["Example", "Bitcoin", "one bank's ledger", "Hyperledger Fabric network"]],
    nt("Read across one row at a time.",
       "Public is open and slow because strangers must agree. Private is fast but you must trust its owner.",
       "Consortium sits between: a known group shares control, so it is fast and nobody owns it alone.",
       "Most business projects in this course are consortium chains."),
    "Which kind fits which job?", { colW: [1.7, 2.3, 2.3, 2.7], rowH: 0.52 });
  H.table(S, "Worked example: pick the kind", [["Job", "Kind", "Why"],
    ["Puja donations, open to the para", "public or consortium", "donors want to see"],
    ["SKF's own mark sheets", "database or private", "one issuer, staff only"],
    ["5 banks settling trades", "consortium", "rivals share, none owns"],
    ["Crypto coin for anyone", "public", "strangers must agree"]],
    nt("Ask the class before showing each answer.",
       "Donations: donors want to see the totals, so open to the para, or a consortium of para committees.",
       "Mark sheets: SKF alone writes them, so a normal database or a private chain is enough (Lecture 3 returns to this).",
       "Banks: rivals must share one record, but none may own it: consortium. A coin for strangers: public."),
    "Now inside one block.", { colW: [3.6, 2.4, 3.0], rowH: 0.55 });
  H.picture(S, "1-02-block-anatomy.png", `Block 1: a header with block number, previous hash ${h12(B1.prev)}, time, Merkle root ${h12(B1.root)}, target 000 and nonce ${B1.nonce}; a body of four payments; its own hash ${h12(B1.hash)}`,
    nt("Inside one block, our block 1. Two parts: a header (the label on the parcel) and a body (the payments).",
       `Header: block number, previous hash (block 0's fingerprint, ${B1.prev.slice(0, 8)}…, the pointer back), time, Merkle root, target, nonce.`,
       `The Merkle root, ${B1.root.slice(0, 8)}…, is one fingerprint of all four payments. The nonce, ${B1.nonce}, is tried until the hash starts with 000.`,
       `This block's hash, ${B1.hash.slice(0, 8)}…, is the SHA-256 of the header. Block 2 stores it as its previous hash.`));
  H.picture(S, "1-02-transaction-flow.png", "Seven steps: pay, broadcast, check, wait, block, verify, link",
    nt("The journey of one payment in a public chain like Bitcoin, in seven steps.",
       "Pay; broadcast to all nodes; each node checks Riya's signature and that she has the money; it waits in a pool.",
       "A node packs it into a block and searches the nonce; others verify with one hash; the next block links to it.",
       "Conceptual, like Bitcoin. Real blocks hold thousands of payments; ours holds four, as in the animation next."));
  // the video slide: the 1-02b video once it is rendered; until then the cover frame as a picture (see PROGRESS-u1.md)
  const vNotes = nt(`Play the ${VLEN}-second animation. No sound: narrate each step.`,
       `${VSTEPS} steps: genesis, parts and hash, keys and sign, verify, pool, Merkle, mine, consensus, fork, chain, tamper; then a 5-second recap.`,
       `Pause at step 7: the counter stops at nonce ${B1.nonce} after ${inr(B1.tries)} tries. Pause at step 11: ₹5000 breaks the link and Riya's signature fails.`,
       "Keys and signatures are only an overview here; Lecture 3 returns to them. Every hash and signature on screen is real.");
  if (fs.existsSync(path.join(UNIT, "04_visuals", `${VID}.mp4`)))
    H.video(S, "Animation: how a blockchain works", `${VID}.mp4`, `${VID}-cover.png`, vNotes);
  else
    H.figure(S, "Animation: how a blockchain works", `${VID}-cover.png`, "First frame of the animation: the Parts and Hash step, block 0's header and body and the SHA-256 avalanche", vNotes, null, { h: 3.95 });
  H.figure(S, "The animation in six frames", `${VID}-contact-sheet.png`, "Six frames: parts and hash, keys and sign, Merkle, mine, consensus, tamper",
    nt("Six key frames for revision, also in the PDF handout.",
       "Frames 1 and 2: what is inside a block, and how Riya signs. Frame 3: four payments folded into one Merkle root.",
       `Frame 4: the nonce search stops at ${B1.nonce}. Frame 5: three nodes accept, the cheat's block is rejected.`,
       "Frame 6: the tamper test. Ask a student to retell the whole story using only these six frames."), null, { h: 3.8, aspect: 1984 / 856 });
  H.mathRows(S, "Worked example: guess the nonce for block 1", [
    ["rule", "hash must start with 000"],
    ["nonce 0", N.tries2[0].hash.slice(0, 16) + "…  ✗"], ["nonce 1", N.tries2[1].hash.slice(0, 16) + "…  ✗"],
    ["nonce 2", N.tries2[2].hash.slice(0, 16) + "…  ✗"],
    [`nonce ${B1.nonce}`, B1.hash.slice(0, 16) + "…  ✓", 20, true]],
    nt("Proof of work on our block 1. The header stays the same; only the nonce changes. Rule: the SHA-256 hash must start with 000.",
       `Nonce 0, 1, 2 all fail: their hashes start ${N.tries2.map((t) => t.hash.slice(0, 3)).join(", ")}. The node keeps trying.`,
       `Nonce ${B1.nonce} works: ${B1.hash.slice(0, 8)}… That took ${inr(B1.tries)} tries.`,
       "Checking it takes one hash. Hard to find, easy to check: that is the trick."),
    `${inr(B1.tries)} tries to find; 1 to check.`, { fs: 19, step: 0.64 });
  H.codeSlide(S, "Python: mine blocks 0 and 1", N.py2,
    nt("Real output, captured by running this code with Python's hashlib.",
       "root() folds the payments into one Merkle root; then we try nonce 0, 1, 2, … until the header's hash starts with 000.",
       `Block 0 needs nonce ${B0.nonce}; block 1 needs ${B1.nonce}, the same numbers as the animation. prev makes block 1 point to block 0's hash.`,
       "Students can change \"000\" to \"0000\" at home and watch it take far longer."));
  H.picture(S, "1-02-consensus.png", `Proof of work: tries per block ${CH.map((b) => b.tries).join(", ")}; proof of stake: picks 508, 302, 190 for stakes 50, 30, 20 percent; voting: 3 of 4 agree`,
    nt("Consensus means: how do the nodes agree who adds the next block? Three main answers.",
       "Proof of work (PoW): the first to find a good nonce wins. Costly in electricity. Bitcoin.",
       `Proof of stake (PoS): a lottery weighted by coins locked up. A with 50% stake won ${P.picks["Validator A"]} of 1,000 rounds. Ethereum since 2022.`,
       `Voting (PBFT-like): known members vote; with ${V.n} members, ${V.need} yes votes decide, even if ${V.f} is faulty. Consortium chains.`));
  H.table(S, "Consensus compared", [["", "Proof of work", "Proof of stake", "Voting (PBFT-like)"],
    ["Who adds", "first to find nonce", "lottery by stake", "members vote"], ["Cost", "high electricity", "coins locked", "messages"],
    ["Members", "anyone", "anyone with stake", "known, few"], ["Used by", "Bitcoin", "Ethereum (2022 on)", "consortium chains"]],
    nt("The same three, as a table to copy into notes.",
       "PoW: anyone can join; safety comes from work. Energy use is the big cost.",
       "PoS: safety comes from money at risk; Ethereum's switch cut its energy use by about 99.95%.",
       "Voting: fast and cheap, but members must be known. PBFT = practical Byzantine fault tolerance (Castro and Liskov, 1999)."),
    "When does proof of work fail?", { colW: [1.6, 2.4, 2.4, 2.6], rowH: 0.55 });
  H.bigStat(S, "When proof of work fails: the 51% attack", F.etc51.number, "double-spent, Ethereum Classic, Jan 2019 (~USD 1.1 million)",
    "An attacker with most mining power rewrote blocks: 12 double spends (Coinbase).",
    nt("Here proof of work failed. Ethereum Classic is a smaller proof-of-work chain.",
       "In January 2019 someone rented enough mining power to out-mine everyone else and rewrite recent blocks.",
       "They spent the same coins twice: Coinbase counted 12 double spends worth 2,19,500 ETC, about USD 1.1 million.",
       "So proof of work is only as safe as the honest majority of mining power. Small chains are at risk."));
  H.bridge(S, "Lecture 3: Design principles", "Why the hash makes edits visible, what a public chain reveals, and who owns what.",
    nt("Today we saw the kinds of chain, the journey of one payment, and three ways to agree.",
       "In the next lecture come the design principles: security, privacy and preservation of rights.",
       "We use the hash fingerprint seen today and a proof-of-work interactive page.",
       "For homework, write the seven steps of the payment journey from memory."));
  H.threeThings(S, [["Three kinds", "Public, private, consortium."], ["Seven steps", "Pay, broadcast, check, wait, block, verify, link."],
    ["Three agreements", "Work, stake, votes."]],
    nt("Ask three students to say one each.",
       "1: who may join and read: anyone (public), one firm (private), a group (consortium).",
       `2: a payment is broadcast, checked, pooled, packed with a nonce (${B1.nonce} for block 1), verified and linked.`,
       "3: proof of work, proof of stake, or voting among known members."));
  H.mcq(S, 1, "Five rival banks want one shared record that none of them owns. Best kind?", ["consortium", "public", "private", "a paper register"], 0,
    nt("Answer: A. A consortium chain: known members share control and nobody owns it alone.",
       "B: a public chain lets anyone read their trades and is slow.",
       "C: a private chain is owned by one firm; the rivals would have to trust it.",
       "D: a paper register has one keeper and is easy to change."));
  H.mcq(S, 2, `Finding block 1's nonce took ${inr(B1.tries)} tries. How many hashes does another node need to check it?`, [`${inr(B1.tries)}`, `${inr(B1.tries / 2)}`, "none", "1"], 3,
    nt("Answer: D. One hash of the block text with the given nonce; then see if it starts with 000.",
       `A: ${inr(B1.tries)} is the cost of finding it, not checking it.`,
       "B: there is no reason to repeat half the search.",
       "C: nodes never accept a block without checking it."));
  H.mcq(S, 3, "Which consensus picks the next block-maker by a lottery weighted by coins locked up?", ["proof of work", "proof of stake", "majority of copies", "voting (PBFT-like)"], 1,
    nt("Answer: B. Proof of stake: more stake, more chances, like the 508 of 1,000 picks for a 50% stake.",
       "A: proof of work picks whoever finds a nonce first.",
       "C: majority of copies was our simple Lecture 1 demo, not a way to pick a block-maker.",
       "D: voting needs known members to vote, not a lottery."));
  H.readMore(S, [["Narayanan", BOOKS.narayanan + ": Mechanics of Bitcoin; Bitcoin Mining"], ["Kaushik", BOOKS.kaushik + ": chapter on how blockchain works"],
    ["Nakamoto", DATA.nakamoto + ", sections 4–6"]],
    `${DATA.sha256}. Castro & Liskov, Practical Byzantine Fault Tolerance (OSDI 1999). ethereum.org (The Merge). Coinbase blog on the Ethereum Classic 51% attack (Jan 2019). ${DATA.toy}.`,
    nt("Narayanan: the chapters on the mechanics of Bitcoin and on mining match today's steps.",
       "Kaushik: the course text's chapter on how a blockchain works.",
       "White paper sections 4 to 6: proof of work, the network steps, and the incentive.",
       "The toy chain numbers are made by a Python script; the hashes are real SHA-256."));
});

// ======================================================================= Lecture 3
decks[3] = () => H.build("lecture-03-design-principles", "Lecture 3: Design principles", () => {
  const S = "Lecture 3";
  H.titleSlide(S, "Design principles: security, privacy and rights", 3,
    nt("Lecture 3 of Unit I. Topic: the design principles of a blockchain.",
       "Security: why edits are caught. Privacy: what a chain shows. Rights: who owns what, and the right to be forgotten.",
       `We use the same toy chain: Riya pays Arif ₹500, block 1, nonce ${B1.nonce}.`,
       "Each principle is tied to a real concern a business must handle."));
  H.hook(S, "Can someone turn a 68 into an 88?", "68 → 88?", "one forged mark sheet",
    [["employer"], ["college office"], ["student"]],
    "An employer must catch a changed mark at once. That is the security question.",
    nt("Every year employers ask colleges to verify mark sheets and degree certificates.",
       "A forged sheet with 88 in place of 68 looks perfect on paper.",
       "Today we see how a hash, a short fingerprint, catches that change in one step.",
       "Then we ask the harder questions: who sees the data, and can it ever be erased?"));
  H.trans(S, "From Lecture 2: how it works → why it is trusted", "Last time (Lecture 2)", `One payment into block 1, nonce ${B1.nonce}.`,
    "Today (Lecture 3)", "Why it is secure, private and fair.",
    nt(`Last time we followed Riya's ₹500 into block 1 and found nonce ${B1.nonce}.`,
       "We used the hash without explaining it. Today we open it up.",
       "Then we look at two more principles: privacy and preservation of rights.",
       "These three are the design principles named in the syllabus."),
    "Three principles.");
  H.cards(S, "Three design principles", [["Security", "Edits are caught."], ["Privacy", "Show only what is needed."],
    ["Rights", "Owners keep control."]],
    nt("Security: nobody can quietly change a past record. Tools: hash, chain link, many copies.",
       "Privacy: a chain should show what it must and hide what it should. Tools: coded addresses, membership.",
       "Preservation of rights: owners keep control of their assets and their personal data.",
       "Each one also creates a real-world design problem; we name it every time."),
    "Start with the fingerprint.", { num: true, hot: 0 });
  H.definition(S, "Definition: a hash is a data fingerprint",
    "Hash (data fingerprint): a fixed-length code computed from any data. SHA-256 gives 64 letters.",
    "Input", "Riya pays Arif 500", "SHA-256", "Output", `${A.ha.slice(0, 16)}… (64 letters)`,
    nt("One input, one output. Input: the text 'Riya pays Arif 500'.",
       `SHA-256 turns it into 64 hexadecimal letters: ${A.ha.slice(0, 12)}… and so on.`,
       "Same input, same output, on every computer. But you cannot work backwards from the output to the input.",
       "SHA-256 is the Secure Hash Algorithm with 256 bits, a US standard (NIST FIPS 180-4) used by Bitcoin."),
    { monoOut: true, bodySize: 14 });
  H.outcomes(S, ["Explain three principles", "Security, privacy, rights."], ["Link each to a real concern", "And name a design answer."], "1.5 and 1.6", "CO1");
  H.unitMap(S, MAP, 2, nt("Unit I: four lectures for CO1.", "Lectures 1 and 2 (grey): landscape, kinds of chain, the payment journey.",
    "Today, Lecture 3 in red: the design principles.", "Lecture 4 next: bringing a chain into a real business."), "Security first.");
  H.picture(S, "1-03-hash-fingerprint.png", "Three inputs of 3, 18 and 69 characters each give a 64-letter SHA-256 hash",
    nt("Three inputs: 3 characters, 18 characters, 69 characters.",
       "Every output is exactly 64 letters. Hexadecimal letters are 0 to 9 and a to f.",
       "A fingerprint identifies a person but does not contain the person. A hash identifies data the same way.",
       "The formal properties are: deterministic, fixed length, one-way (pre-image resistant)."));
  H.picture(S, "1-03-hash-avalanche.png", `Changing R to r changes ${A.bits_ab} of 256 bits; only ${A.same_ab} of 64 letters stay the same`,
    nt("Change one letter: capital R to small r.",
       `The new hash shares only ${A.same_ab} of 64 letters with the old one, about what chance gives. ${A.bits_ab} of 256 bits flipped.`,
       `Changing 500 to 5000 flips ${A.bits_ac} bits. Any edit, however small, gives a totally different fingerprint.`,
       "This is called the avalanche effect. Legend: navy = same letter, red = changed letter."));
  H.codeSlide(S, "Python: one letter, a new fingerprint", N.py3,
    nt("Real output from Python's hashlib.",
       "We hash the two texts and print the first 32 letters of each.",
       `Then we count letters still equal (${A.same_ab}) and bits changed (${A.bits_ab} of 256).`,
       "Students can try their own name with one letter changed."));
  H.picture(S, "1-03-tamper-chain.png", `Editing block 1 to 5000 gives hash ${h6(T.hash)} which breaks the link to block 2 and Riya's signature; hiding the hash part needs ${inr(T.redo_tries)} tries`,
    nt("Now the chain link. A cheat edits block 1: ₹500 becomes ₹5000. This is step 11 of the animation.",
       `Block 1's root and hash change; the hash ${T.hash.slice(0, 6)}… no longer starts 000, and block 2 still points to the old hash. Riya's signature no longer fits.`,
       `To hide the edit, the cheat must redo the nonce for blocks 1, 2 and 3: ${inr(T.redo_tries)} tries here. Even then the signature check still says no.`,
       "On a real chain, others keep adding blocks meanwhile, so the cheat cannot catch up. Legend: navy holds, red broken."));
  const msSlide = H.mathRows(S, "Worked example: checking an SKF mark sheet", [
    ["published", `hash of real sheet: ${MS.h_real.slice(0, 16)}…`],
    ["sheet 68", `${MS.h_real.slice(0, 16)}…  same ✓`],
    ["sheet 88", `${MS.h_fake.slice(0, 16)}…  differs ✗`, 20, true],
    ["", "Example record; real SHA-256 values.", 14]],
    nt("Example design: the college publishes only the hash of each mark sheet, never the marks or the name.",
       "An employer gets a sheet, computes its SHA-256 and compares it with the published hash.",
       `Real sheet with 68: hash ${MS.h_real.slice(0, 8)}…, the same. Forged sheet with 88: ${MS.h_fake.slice(0, 8)}…, different. One hash catches the forgery.`,
       "SKF can put the hash on its own verification page. A chain is needed only when several colleges issue and check the sheets.",
       "With one issuer, a normal database is enough; Unit II asks this question properly."),
    "Security concern solved. Now: how hard is the nonce?", { step: 0.62 });
  H.txt(msSlide, "SKF can put the hash on its own verification page. A chain is needed only when several colleges issue and check the sheets.",
    { objectName: "label skf line", x: 0.5, y: 3.78, w: 9, h: 0.62, fontSize: 16, bold: true, color: B.NAVY, valign: "top" });
  H.picture(S, "1-03-pow-ladder.png", `Tries for block 1 with 1 to 5 zeros: ${LD.map((l) => inr(l.tries)).join(", ")}; the interactive page 1-03-proof-of-work-interactive.html`,
    nt("The same block 1 header with harder and harder rules: 1, 2, 3, 4, 5 leading zeros.",
       `Real tries: ${LD.map((l) => inr(l.tries)).join(", ")}. On average each extra zero means 16 times more work; luck moves single blocks up or down.`,
       "Open the file 1-03-proof-of-work-interactive.html in any browser, offline. Move the slider, press Mine.",
       "Difficulty is how a chain keeps blocks slow and costly to fake; Bitcoin aims for about one block every 10 minutes."));
  H.picture(S, "1-03-privacy.png", "Public chain shows coded addresses and amounts; a permissioned chain shows records only to members",
    nt("Privacy. A public chain shows every payment to anyone, but with codes, not names.",
       `Our example codes: Riya ${N.addresses.Riya}, Arif ${N.addresses.Arif}. These are pseudonymous: a name-like code, not a name.`,
       "The worry: if a shop's KYC links one code to Riya, all her payments become visible. Codes are linkable.",
       "The design answers are a permissioned chain where only members read, a new address per payment, or data kept off the chain."));
  H.picture(S, "1-03-keys.png", "A private key signs a payment; only the key can move the coins; lose it and the coins are frozen",
    nt("Preservation of rights. On a public chain, ownership means holding the private key, a secret number.",
       "The key signs 'pay Arif 500'; the network accepts it only with the right key. The Lecture 2 animation showed Riya signing.",
       "There is no bank to call: lose the key and the coins are frozen; leak it and they can be taken.",
       "The design answers are backups, shared custody, or a custodian, which brings back a trusted middle party."));
  H.bigStat(S, "When keys are lost, rights are lost", F.lost_btc.number, "bitcoins estimated lost for good (Chainalysis, 2017)",
    "That was 17% to 23% of all bitcoins then. No court or bank can restore them.",
    nt("Rights can fail too. In 2017 the analysis firm Chainalysis estimated 2.78 to 3.79 million bitcoins were lost.",
       "Lost keys, broken hard disks, owners who died without telling anyone.",
       "Those coins still exist on the chain, but nobody can ever move them.",
       "So a design that gives full control also gives full responsibility. Plan key recovery before launch."));
  H.picture(S, "1-03-forget-vs-immutable.png", "Personal data stays on the college server and can be erased; only its hash goes on the chain",
    nt("Two principles clash here. A chain never forgets. But India's Digital Personal Data Protection Act 2023, section 12, gives a right to correction and erasure.",
       "Never write names or marks on the chain: they could never be erased.",
       "Keep the record on a normal server; put only its hash on the chain. The hash proves the record is unchanged and shows nothing.",
       "This design is for a chain shared by several colleges. Erase the record and the hash points to nothing: the usual 'off-chain data' design."));
  H.table(S, "Principle → real concern → design answer", [["Principle", "Real concern", "Design answer"],
    ["Security", "a forged record", "hash + chain + many copies"], ["Privacy", "codes linkable to names", "permissioned; data off chain"],
    ["Rights: ownership", "lost or stolen key", "backup, shared custody"], ["Rights: be forgotten", "chain cannot delete", "only hashes on chain"]],
    nt("This table is ILO 1.6: each principle tied to a real implementation concern.",
       "Security: forged records; answer: hash, chain link, many copies.",
       "Privacy: linkable codes; answer: membership and keeping data off the chain.",
       "Rights: lost keys and the right to erasure; answers: key backup, and hashes only on chain."),
    "Next lecture puts this into a business.", { colW: [2.4, 3.0, 3.6], rowH: 0.55 });
  H.bridge(S, "Lecture 4: A business application framework", "Four questions to bring a chain into a real business: the Ganga Jute Co-op.",
    nt("Today we saw security, privacy and rights, each with a real concern and a design answer.",
       "In the next lecture we see that even a secure chain can fail in business: partners, old systems, bad data, cost.",
       "We walk a four-step framework through an example business, the Ganga Jute Co-op in Hooghly.",
       "For homework, play with the interactive page; record your tries for 4 zeros with your own name in the box."));
  H.threeThings(S, [["Security", "Hash + chain: any edit is caught."], ["Privacy", "Codes, not names; still linkable."],
    ["Rights", "Key = ownership; keep personal data off chain."]],
    nt("Ask three students to say one each.",
       `1: one letter changed flips ${A.bits_ab} of 256 bits; an edit to block 1 breaks the link to block 2.`,
       "2: a public chain hides names but not patterns; permissioned chains limit who reads.",
       "3: whoever holds the key owns the asset; personal data goes off chain so it can be erased."));
  H.mcq(S, 1, "Changing 'Riya' to 'riya' in a block's text changes its SHA-256 hash…", ["not at all", "almost everywhere", "only at the end", "in one letter"], 1,
    nt(`Answer: B. The avalanche effect: ${A.bits_ab} of 256 bits changed; only ${A.same_ab} of 64 letters stayed equal by chance.`,
       "A: any change gives a different hash.",
       "C: the change spreads over the whole hash, not just the end.",
       "D: hashes do not change letter for letter with the input."));
  H.mcq(S, 2, "Several colleges share one chain to issue and check mark sheets. Students may ask for erasure. What goes on the chain?",
    ["full mark sheets", "students' names", "only each sheet's hash", "nothing at all"], 2,
    nt("Answer: C. Only the hash: it proves a sheet is unchanged but reveals nothing, and the sheet itself can be erased off chain.",
       "A and B: personal data on a chain can never be erased, against the right to erasure.",
       "D: with nothing on the shared chain, the other colleges and employers cannot check the sheets.",
       "With only one issuer, SKF alone, the hashes could simply sit on SKF's own verification page; no chain is needed."));
  H.mcq(S, 3, "On a public chain, who controls Riya's coins?", ["whoever holds her private key", "the bank", "the miners", "the RBI"], 0,
    nt("Answer: A. Ownership is the private key: whoever holds it can move the coins.",
       "B and D: a public chain has no bank or regulator that can move coins.",
       "C: miners order payments into blocks but cannot sign for Riya.",
       "That is why a lost or leaked key means lost coins."));
  H.readMore(S, [["Narayanan", BOOKS.narayanan + ": Introduction to Cryptography; Bitcoin and Anonymity"], ["Kaushik", BOOKS.kaushik + ": chapter on cryptography and hashing"],
    ["NIST", DATA.sha256]],
    "Digital Personal Data Protection Act 2023, sec. 12 (indiacode.nic.in); Chainalysis estimate via Fortune (25 Nov 2017); Bitcoin white paper. Mark sheet, roll number and marks: example record.",
    nt("Narayanan: the cryptography chapter explains hashes; the anonymity chapter explains linkable addresses.",
       "Kaushik: the course text's chapter on cryptography and hashing.",
       "FIPS 180-4 is the official SHA-256 standard; only for the curious.",
       "The interactive page, 1-03-proof-of-work-interactive.html, is in the unit folder."));
});

// ======================================================================= Lecture 4
decks[4] = () => H.build("lecture-04-business-framework", "Lecture 4: Business application framework", () => {
  const S = "Lecture 4";
  H.titleSlide(S, "A business application framework, and Unit I wrap-up", 4,
    nt("Lecture 4, the last of Unit I. Topic: challenges and solutions when a business brings in a blockchain.",
       "We use a four-step framework and walk an example business through it: the Ganga Jute Co-op.",
       "Then we sum up Unit I on one page.",
       "This lecture is the bridge from technology to business, the rest of the course."));
  H.hook(S, "A jute bag in a shop abroad: made in Hooghly?", "Hooghly?", "a buyer abroad asks for proof",
    [["weaver → co-op"], ["exporter"], ["shop abroad"]],
    "Four parties, four sets of books. Who proves the origin and fair pay?",
    nt("Jute mills and weavers line the Hooghly. Their bags sell in shops abroad.",
       "Shops now ask: was it really made here, and were the weavers paid fairly?",
       "The proof passes through four hands, each with its own books: paper, Tally, a spreadsheet.",
       "A shared chain sounds perfect. Today we see what it really takes."));
  H.trans(S, "From Lecture 3: design → business", "Last time (Lecture 3)", "Security, privacy, rights by design.",
    "Today (Lecture 4)", "Making it work inside a real business.",
    nt("Last time we saw what makes a chain secure, private and fair.",
       "But a secure chain can still fail in business: partners refuse, old systems do not connect, data is wrong.",
       "Today: a framework of four questions for integration and implementation.",
       "Two formal words: integration (connecting to existing systems) and implementation (making it run in practice)."),
    "Why a framework?");
  H.cards(S, "Why a framework: the hard part is people", [["Partners", "Must all join."], ["Old systems", "Must connect."],
    ["Data", "Must be right."], ["Money", "Must pay off."]],
    nt("The code is the easy part. Four things usually decide success.",
       "Partners: a shared record is useless if half the parties stay out.",
       "Old systems: the paper register, Tally and Excel do not disappear.",
       "Data must be right when it enters, and the project must pay for itself."),
    "The definition.", { num: true, hot: 0 });
  H.definition(S, "Definition: a business application framework",
    "Framework: four questions that turn a blockchain idea into a business plan.",
    "Input", `Ganga Jute: ${G.weavers} weavers, 3 books`, "4 steps", "Output", `an ${G.weeks}-week pilot plan`,
    nt(`One input, one output. Input: the co-op with ${G.weavers} weavers and three separate books.`,
       "The four steps: who must join, connect old books, check data at entry, pilot then scale.",
       `Output: a plan for an ${G.weeks}-week pilot on one shared record.`,
       "The steps are a teaching framework built from the syllabus topic 'challenges and solutions in integration and implementation'."));
  H.outcomes(S, ["Use a 4-step framework", "Challenges and solutions."], ["Summarise Unit I", "Landscape to framework, one page."], "1.7 and 1.8", "CO1");
  H.unitMap(S, MAP, 3, nt("Unit I: four lectures for CO1.", "Lectures 1 to 3 (grey): landscape, protocols, design principles.",
    "Today, Lecture 4 in red: the business framework and the Unit I wrap-up.",
    "Unit II starts next: when blockchain is the right business answer."), "The framework.");
  H.picture(S, "1-04-framework.png", "Four steps: who must join, connect old books, check data at entry, pilot then scale; each with a challenge and a solution",
    nt("Four questions, left to right. Under each: the challenge in red and the solution in navy.",
       "1 Who must join: partners resist one shared system; start from one shared pain, agree rules together.",
       "2 Connect old books: legacy systems stay; connect them, use one data format. 3 Check data at entry: garbage in stays forever.",
       "4 Pilot, then scale: cost, speed and skills; start small, measure, train, then grow."));
  H.picture(S, "1-04-ganga-network.png", `Example business: ${G.weavers} weavers, a co-op, a Kolkata exporter and two shops abroad; ${G.bags_batch} bags per batch`,
    nt(`Example business: Ganga Jute Co-op. ${G.weavers} weavers in Hooghly, a co-op, an exporter in Kolkata, two shops abroad.`,
       `One batch: ${G.weavers} weavers × ${G.bags_each} bags = ${G.bags_batch} bags; ${G.fields} facts per bag = ${inr(G.entries_batch)} entries.`,
       "Today each keeps its own book: a paper register, Tally accounts, the exporter's spreadsheet.",
       "The shops trust none of them. That is the problem the framework must solve."));
  H.cards(S, "Step 1 for Ganga Jute: who must join?", [["Must join", "Co-op, exporter, 2 shops."],
    ["Shared pain", "Origin and fair pay."], ["Rules first", "Who writes, reads, pays."]],
    nt("Step 1. Without the exporter and the shops, the record proves nothing to anyone.",
       "Find the pain all share: shops want proof of origin and fair pay; the co-op wants better prices for proof.",
       "Agree rules before any code: who may write, who may read, who pays for running it.",
       "From Lecture 2: known members sharing control means a consortium chain."),
    "Step 2: the old books.", { num: true, hot: 0 });
  H.table(S, "Step 2: connect, do not replace, the old books", [["Old book", "Kept by", "How it connects"],
    [G.old_books[0], "co-op clerk", "phone form at the co-op"], [G.old_books[1], "co-op", "batch totals exported"],
    [G.old_books[2], "exporter", "upload per shipment"]],
    nt("Step 2. Nobody will throw away Tally or Excel on day one.",
       "Connect each old book to the shared record, and agree one data format: batch number, bags, weaver, date, payment.",
       "The paper register is the weakest: the clerk types entries into a simple phone form.",
       "The formal name is integration with legacy systems."),
    "Step 3: is the data right?", { colW: [3.2, 2.2, 3.6], rowH: 0.6 });
  H.picture(S, "1-04-garbage-in.png", `Typed ${G.typed} bags, the truck holds ${G.counted}: the chain keeps the wrong number perfectly`,
    nt(`Step 3. The clerk types ${G.typed} bags; the truck holds ${G.counted}.`,
       "The chain proves the record was never changed. It cannot prove the record was true.",
       `So the wrong number, off by ${G.typed - G.counted}, is now locked in for everyone.`,
       "Fix at entry: count twice, photograph the batch, a second person signs. Its formal name is the oracle problem."));
  H.codeSlide(S, "Python: the chain is right, the record is wrong", N.py4,
    nt("This output is real. The fingerprint check says the record is unchanged: that part works.",
       `But the truck has ${G.counted} bags, not ${G.typed}. The record was wrong when it was typed.`,
       "This is why step 3, checking data at entry, comes before any chain.",
       "Code like this is a few lines; the business process around it is the real work."));
  H.mathRows(S, `Step 4: an ${G.weeks}-week pilot in numbers`, [
    ["one batch", `${G.weavers} × ${G.bags_each} = ${G.bags_batch} bags`], ["entries", `${G.bags_batch} × ${G.fields} facts = ${inr(G.entries_batch)}`],
    ["sign-offs", `${G.signoffs} people per batch`], ["pilot", `${G.weeks} weeks × ${G.bags_batch} = ${inr(G.bags_pilot)} bags`, 20, true]],
    nt("Step 4. Example numbers. Start with one batch a week for eight weeks.",
       `${G.bags_batch} bags × ${G.fields} facts = ${inr(G.entries_batch)} entries a week: enough to find problems, small enough to fix them.`,
       `Two people sign each batch (step 3). After ${G.weeks} weeks: ${inr(G.bags_pilot)} bags traced.`,
       "Then measure errors found, time saved, and whether the shops paid more. Only then add more weavers and buyers."),
    "Does this ever work for real?");
  H.bigStat(S, "Where this is used today: Walmart's food trace", "7 days → 2.2 s", "time to trace mangoes to the farm (Walmart with IBM)",
    "Built on Hyperledger Fabric: one shared record from farm to store.",
    nt("This is in use today. Walmart worked with IBM on Hyperledger Fabric to trace food.",
       "Tracing a pack of mangoes back to its farm took almost 7 days by paper; with the shared record, 2.2 seconds.",
       "Link to the framework: the parties along the chain had to join (step 1) and enter data at the source (step 3).",
       "The source is the LF Decentralized Trust (formerly Hyperledger) case study on Walmart."), null, B.NAVY);
  H.bigStat(S, "When it fails: TradeLens shut down", "29 Nov 2022", "Maersk and IBM announce the end of TradeLens",
    "A shipping chain built well, but 'full global industry collaboration has not been achieved'.",
    nt("Now a project that closed. TradeLens was a blockchain platform for shipping documents by Maersk and IBM.",
       "The technology worked. But rival shipping lines did not want to join a platform led by one competitor.",
       "In their words: full global industry collaboration has not been achieved. It went offline in early 2023.",
       "So step 1, who must join, decides everything. Good code cannot fix missing partners. Lecture 11 looks at TradeLens in depth."));
  H.picture(S, "1-04-unit-summary.png", "Unit I on one page: landscape, protocols, principles, framework",
    nt("Unit I on one page. Landscape (Lecture 1): 2008 to 2022, market size by firm, India's e₹ and tax.",
       "Protocols (Lecture 2): three kinds of chain, the payment journey, three ways to agree.",
       "Principles (Lecture 3): security by hash and chain, privacy by codes and membership, rights by keys.",
       "Framework (Lecture 4): who joins, connect old books, check data at entry, pilot then scale."));
  H.table(S, "Unit I outcomes: can you do these?", [["ILO", "You can…"],
    ["1.1, 1.2", "trace origins; name market size, places, players"], ["1.3, 1.4", "compare 3 kinds; explain a payment's journey"],
    ["1.5, 1.6", "explain 3 principles; tie each to a concern"], ["1.7, 1.8", "use the 4-step framework; sum up Unit I"]],
    nt("Self-check for the whole unit, ILO by ILO, from the session plan.",
       "Ask students to tick each row they can do without notes.",
       "Rows they cannot tick: revise that lecture's three things to remember and its picture.",
       "Unit I together gives CO1: understand the landscape, key protocols and design principles."),
    null, { colW: [1.6, 7.4], rowH: 0.6 });
  H.bridge(S, "Lecture 5 (Unit II): To disrupt or sustain", "When does blockchain overturn a business, and when does it just improve it?",
    nt("Unit I is done: you know how a blockchain works and what makes it hard to use in business.",
       "Unit II asks business questions. Lecture 5: does blockchain disrupt an industry or sustain it?",
       "Disruptive means it replaces the old way; sustaining means it improves the old way.",
       "For homework: is the Ganga Jute chain disruptive or sustaining? Bring one reason."));
  H.threeThings(S, [["Four steps", "Join, connect, check, pilot."], ["Garbage in", "The chain locks wrong data too."],
    ["Partners decide", "Walmart traced; TradeLens ended."]],
    nt("Ask three students to say one each.",
       "1: the framework: who must join, connect old books, check data at entry, pilot then scale.",
       `2: the chain proved the record unchanged, but ${G.typed} was wrong; the truck had ${G.counted}.`,
       "3: Walmart traced mangoes in 2.2 seconds with a shared record; TradeLens ended because the industry did not join."));
  H.mcq(S, 1, `The co-op typed ${G.typed} bags; the truck holds ${G.counted}. What does the chain prove?`, ["the truck holds 400", "the clerk was honest", "the bags are jute", "the record was not changed"], 3,
    nt("Answer: D. The chain proves only that the record was not changed after entry.",
       `A: the record says ${G.typed}, but the truck has ${G.counted}; the chain cannot see the truck.`,
       "B: honesty is not something a hash can measure.",
       "C: the chain stores what was typed, not what the bags are made of."));
  H.mcq(S, 2, `Why does Ganga Jute start with one batch a week for ${G.weeks} weeks, not all bags at once?`,
    ["to find and fix problems while small", "a chain cannot hold more bags", "partners are not needed yet", `a law sets ${G.weeks} weeks`], 0,
    nt("Answer: A. Step 4: a small pilot shows the errors, time saved and prices while they are cheap to fix; then it grows.",
       `B: a chain can hold far more than ${inr(G.bags_pilot)} bags; size is not the limit.`,
       "C: the co-op, exporter and shops must join from the pilot on (step 1).",
       `D: no law sets the length; ${G.weeks} weeks is our example choice.`));
  H.mcq(S, 3, "Ganga Jute's exporter keeps a spreadsheet. Step 2 says…", ["delete it first", "print it daily", "connect it to the shared record", "ignore it"], 2,
    nt("Answer: C. Connect, do not replace: upload or link the spreadsheet in one agreed format.",
       "A: deleting working systems on day one makes partners refuse.",
       "B: printing adds paper, not a shared record.",
       "D: ignoring it leaves the exporter's data outside the chain."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ": chapters on business adoption"], ["Kaushik", BOOKS.kaushik + ": chapter on blockchain applications"],
    ["Jacobs", BOOKS.jacobs]],
    "LF Decentralized Trust, Walmart case study; Maersk press release, 29 Nov 2022 (TradeLens); Lectures 1–3 sources. Ganga Jute Co-op and its numbers: example business.",
    nt("Furlonger and Uzureau, The Real Business of Blockchain: written for managers, exactly this lecture's view.",
       "Kaushik: the course text's applications chapter.",
       "Jacobs: the syllabus text book; a short beginner's read for the whole unit.",
       "Before Lecture 5, read the Walmart case study and the Maersk TradeLens release; both are short."));
});

module.exports = { decks };
if (require.main === module) {
  (async () => {
    const want = process.argv.slice(2).map(Number);
    const all = Object.keys(decks).map(Number);
    const ans = {};
    for (const k of (want.length ? want : all)) ans[k] = await decks[k]();
    console.log(JSON.stringify(ans));
  })().catch((e) => { console.error(e); process.exit(1); });
}
