// make_slides.js — Blockchain (GE 5B-05) · Unit V "The future of blockchain" · Lectures 17–19, one deck per lecture.
// Every number comes from u5_numbers.json (made by u5_numbers.py); every picture from make_u5_figs.py and
// make_interactive.py.
// Run: python3 u5_numbers.py && python3 make_u5_figs.py && python3 make_interactive.py &&
//      NODE_PATH=/tmp/pg/node_modules node make_slides.js [17 18 19]
//      then python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
const path = require("path");
const B = require("/mnt/project-files/course-materials/blockchain/shared/bc_base.js");
const UNIT = path.resolve(__dirname, "../..");
const N = require("./u5_numbers.json");
const H = B.init({ unit: 5, unitTitle: "The future of blockchain", unitDir: UNIT,
  steps: [["17", "Where is it going?"], ["18", "Risks & solutions"], ["19", "Design & prototype"]] });
const { nt } = H;
const { BOOKS, DATA } = B;
const F = Object.fromEntries(N.facts.map((f) => [f.key, f]));
const MAP = "Unit V map: three lectures, one plan";
const rs = (x) => "₹" + Number(x).toLocaleString("en-IN");
const cr = (x) => Number(x).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); // Indian grouping
const decks = {};

// ======================================================================= Lecture 17
decks[17] = () => H.build("lecture-17-where-is-blockchain-going", "Lecture 17: Where is blockchain going?", () => {
  const S = "Lecture 17", E = N.erupee, T = N.tok, L2 = N.l2, FIT = N.fit.rows;
  H.titleSlide(S, "Where is blockchain going?", 17,
    nt("Welcome to Unit V, the last unit: the future of blockchain. Three lectures are left.",
       "Today: eight places where blockchain is heading, as of the sources we read in December 2026.",
       "For each one we ask: is it real, is it growing, and which earlier unit explains it?",
       "Keep one question in mind all hour: which of these would help a business you know?"));
  H.hook(S, "The rupee itself may become a token", "e₹", "RBI digital rupee, retail pilot since Dec 2022",
    [["UPI: moves bank money"], ["e₹: token is the money", "hot"]],
    "You pay by UPI at the Chinsurah fish market. With e₹, the rupee token itself moves.",
    nt("Ask: who has paid by UPI this week? Almost every hand goes up.",
       "UPI moves money between two bank accounts. The e-rupee is different: the digital token itself is legal money, issued by RBI.",
       `RBI started the wholesale pilot on 1 Nov 2022 and the retail pilot on 1 Dec 2022 (RBI press releases).`,
       "So blockchain-like ideas have already reached the money in your pocket. Where else are they going?"));
  H.trans(S, "From rules and governance to the future", "Last lecture (L16)",
    "Who governs; India's rules.", "Today (L17)", "Where blockchain heads next.",
    nt("Last lecture closed Unit IV: shared governance models and the regulatory environment, India's tax and FIU rules.",
       "Rules and governance decide which uses can grow. A use that breaks the rules does not survive.",
       "Today we look forward: eight emerging areas, each checked against what we learned in Units I to IV.",
       "This is ILO 5.1 and 5.2 of the session plan."),
    "Why look ahead?");
  H.cards(S, "Why this topic is taught", [["Hype or real?", "Spot it with facts."],
    ["Your career", "Banks, RBI, supply chains hire."], ["Your plan", "Lecture 19 builds on it."]],
    nt("One: blockchain news is full of hype. You need a habit: check the date, the source and the users.",
       "Two: banks, payment companies, exporters and government projects are building on these ideas now.",
       "Three: in Lecture 19 you design your own solution. You must know which areas are real today.",
       "So today is a map, not a sales pitch."),
    null, { num: true, hot: 0 });
  H.definition(S, "Definition: an emerging core use",
    "Emerging use: a new area where a shared, tamper-proof record helps real users.",
    "Input", "Many parties, little trust", "match Unit II criteria", "Output",
    "e.g. supply-chain proof",
    nt("One input, one output. Input: a problem where many parties must share records but do not fully trust each other.",
       "Method: the Unit II criteria (many writers, no single trusted party, need to check later).",
       "Output: an area where blockchain fits. Example: proof of origin in a supply chain.",
       "'Emerging' means real users exist, but the area is still growing or changing."));
  H.outcomes(S, ["Name emerging uses", "Eight areas, with facts and dates."], ["Link them to Units I–IV", "Say which idea each one uses."], "5.1 and 5.2", "CO5");
  H.unitMap(S, MAP, 0, nt("Unit V has three lectures, all for CO5: design an action plan or paper prototype.",
    "Lecture 17: where blockchain is going. Lecture 18: its risks and the fixes.",
    "Lecture 19: you design your own solution on paper and review each other's work.",
    "Today is Lecture 17, in red."), "Start with the whole map.");
  H.picture(S, "5-17-emerging-map.png", "Eight emerging areas with status: digital rupee live pilot, tokenised assets growing, digital identity growing, supply chain in use, DeFi risky, NFTs shrank, layer-2 growing, AI and IoT early idea",
    nt("Eight areas on one page. The coloured tag is the status as of our sources: live pilot, in use, growing, risky, shrank, early idea.",
       "Navy border: real use is growing. Red border: risky or shrinking. Grey: early idea only.",
       "The grey line in each tile says which earlier unit explains it. That is ILO 5.2.",
       "We now walk through them one by one, with one fact and one example each."));
  H.picture(S, "5-17-erupee.png",
    `Retail e-rupee in circulation: ₹${cr(E.crore[0])} crore March 2024, ₹${cr(E.crore[1])} crore March 2025, ₹${cr(E.crore[2])} crore March 2026`,
    nt(`This is in use today: RBI's e-rupee. All three bars use one measure: retail e-rupee (e₹-R) in circulation at the end of March (RBI Handbook of Statistics, Table 152).`,
       `It went from ₹${cr(E.crore[0])} crore (Mar 2024) to ₹${cr(E.crore[1])} crore (Mar 2025): about ${E.growth_x} times. By then the retail pilot had 17 banks and 60 lakh users (RBI Annual Report 2024-25, as reported).`,
       `Then it fell ${E.fall_pct}% to ₹${cr(E.crore[2])} crore by 31 Mar 2026. The wholesale e-rupee is for banks and was almost nil, so it is left out.`,
       "So the technology works, but people need everyday reasons to use a new money rail. RBI plans benefit transfers and cross-border pilots next."));
  H.picture(S, "5-17-tokenise.png", "A 10 lakh rupee warehouse stock split into 1,000 tokens of 1,000 rupees; real example BlackRock BUIDL fund, 20 March 2024",
    nt(`Example numbers: a warehouse stock of jute bags worth ₹10 lakh is split into ${T.tokens.toLocaleString("en-IN")} tokens of ${rs(T.per)}.`,
       `A small buyer takes ${T.buy} tokens: ${rs(T.buy_value)}. Big assets become small pieces many people can hold and trade.`,
       "A real case: BlackRock launched its tokenised fund BUIDL on Ethereum on 20 Mar 2024; it holds cash and US Treasury bills (press release).",
       "This builds on Unit III's cryptotokens. But the token is only a record; the law and the custodian decide what it is worth."));
  H.picture(S, "5-17-credential-check.png", "Issuer to holder to verifier: the college stores only the fingerprint, the employer compares",
    nt("Digital identity and credentials. Three roles: the issuer (college exam office), the holder (student), the verifier (employer).",
       "The ledger keeps only a fingerprint of the certificate: no name, no marks. Privacy from Unit I.",
       "The W3C web standard for this, Verifiable Credentials 2.0, became a Recommendation on 15 May 2025.",
       "In India, MeitY's National Blockchain Framework had verified over 34 crore documents by Oct 2025 (PIB).",
       "One college alone, like SKF, can put the fingerprint on its own verification page. A shared ledger is needed only when several colleges issue and check the sheets."));
  H.codeSlide(S, "Python: check a mark sheet by its fingerprint", N.py17,
    nt("Real output, captured by running this code. hashlib is Python's built-in fingerprint (hash) tool.",
       "The college stores only the SHA-256 fingerprint of the certificate line.",
       "The employer gets two copies. The real one matches. The edited one (Grade A changed to Grade O) does not.",
       "The last line: the chain holds 64 hex letters, not the student's personal data."));
  H.bigStat(S, "Supply chain: scan the chicken, see its farm", "8 product lines", "Carrefour, France: food on a blockchain, March 2018",
    "A QR code shows the farm and the feed.",
    nt("Supply chain is the most mature business use. In March 2018 the French retailer Carrefour started what it called Europe's first food blockchain.",
       "First product: free-range Auvergne chickens. A shopper scans the QR code and sees where the bird was reared, its feed and more. Eight product lines were planned for 2018, from eggs to salmon (ESM Magazine, 7 Mar 2018).",
       "Why it fits: farmers, packers, shippers and shops all write; none fully trusts the others. That is Unit II's test. Walmart's mango trace, from Lecture 4, showed the same idea.",
       "Our co-op sits in this area too: jute bags from Hooghly weavers to shops abroad."),
    "Next: finance run by code.", B.NAVY);
  H.cards(S, "DeFi: finance run by smart contracts", [["What it is", "Lend, swap by code."],
    ["Link", "Unit III smart contracts."], ["Risk", "Mango Markets: $110M+ lost."]],
    nt("DeFi means decentralised finance: lending, borrowing and swapping run by smart contracts, with no bank clerk.",
       "It uses Unit III's smart contracts and tokens. Anyone with a wallet can join, day or night.",
       "Risk: in Oct 2022 a trader pushed up a price feed on Mango Markets and borrowed against the fake value; over USD 110 million was taken (CFTC).",
       "In India, trading such tokens also brings 30% tax and 1% TDS (Unit IV). So DeFi is real, but risky."),
    "Next: making chains faster and cheaper.", { hot: 2 });
  H.picture(S, "5-17-layer2.png", "1,000 payments bundled into one summary line on the main chain; fee 100 rupees shared gives 10 paise each",
    nt(`Layer-2 scaling. Example numbers: ${L2.payments.toLocaleString("en-IN")} small payments are bundled off the main chain.`,
       `Only one summary line goes on the main chain. Its fee of ₹${L2.fee_main} is shared: ₹${L2.fee_each.toFixed(2)} per payment.`,
       "A real case: Ethereum's Dencun upgrade on 13 Mar 2024 added cheap temporary data (blobs) for such summaries, lowering layer-2 fees.",
       "This builds on Unit I, where we saw that every node checks every block. Fewer main-chain lines means less work and cost."));
  H.cards(S, "AI and IoT: an early idea, not proven yet", [["IoT writes", "Sensor logs 4°C hourly."],
    ["Chain stamps", "Fingerprint can't be edited."], ["AI reads", "Trusts the clean record."]],
    nt("IoT means internet of things: small sensors that send readings by themselves.",
       "Example idea: a cold-storage sensor in Hooghly logs 4°C every hour; its fingerprint goes on a shared chain.",
       "An AI model that predicts spoilage can then trust that nobody edited the readings.",
       "So far it is an early idea. We found no large-scale proof yet, so treat claims about it with care (Unit II: do you need a blockchain?)."),
    "How each area links back.", { num: true });
  H.table(S, "Each future area builds on an earlier unit", [["Area", "Builds on", "Idea used"],
    ["Digital rupee", "Unit I, IV", "permissioned ledger; RBI rules"], ["Tokenised assets", "Unit III", "cryptotokens"],
    ["Digital identity", "Unit I", "hash, privacy, rights"], ["Supply chain", "Unit II", "when is blockchain the answer"],
    ["DeFi, NFTs", "Unit III, IV", "smart contracts; risk"], ["Layer-2", "Unit I", "every node checks every block"],
    ["AI + IoT", "Unit II", "trusted data, criteria"]],
    nt("This table is ILO 5.2: relate each emerging area to an earlier unit.",
       "Read one row aloud: supply chain builds on Unit II, the criteria for when blockchain is the answer.",
       "Ask a student to explain one row in their own words: which idea from that unit does it use?",
       "Nothing here is new technology. The future is old ideas in new places."),
    null, { colW: [2.4, 1.8, 4.8], rowH: 0.47, fs: 15 });
  H.picture(S, "5-17-ganga-fit.png", "Ganga Jute Co-op fit scores out of 15: supply chain 14, digital certificates 12, digital rupee 8, layer-2 7, tokenised assets 6, NFTs 4",
    nt("Now our own example business, with example numbers: the Ganga Jute Co-op, 40 weavers in Hooghly.",
       `Score each area 1 to 5 on three questions: do many parties share it, do buyers need proof, is it ready now? Supply chain scores ${FIT[0].s.join(" + ")} = ${FIT[0].total}.`,
       `NFTs score ${FIT[5].s.join(" + ")} = ${FIT[5].total}: buyers do not need a collectible, they need proof of origin.`,
       "So the co-op should start with supply-chain proof and digital certificates of fair pay, not with a token."));
  H.bigStat(S, "When it fails: most NFT collections fell to zero", "95%", "of 73,257 NFT collections at zero (dappGambl, Sept 2023)",
    "About 23 million people held them. Hype is not a use case.",
    nt("Now a case where it went wrong. NFTs are non-fungible tokens: a unique token, often linked to a picture.",
       "A Sept 2023 study by dappGambl found 69,795 of 73,257 collections had a market value of 0 ether: about 95%.",
       "Why: most had no use beyond resale. Unit II's criteria were never met; there was no shared business problem.",
       "What is left: a few uses for tickets and proof of ownership. The lesson: check the users, not the price."),
    null);
  H.cards(S, "Three questions to test any new claim", [["Real users?", "Numbers, a date, a source."],
    ["Fits Unit II?", "Many writers, low trust."], ["Survives rules?", "Tax, FIU, privacy."]],
    nt("Use these three questions on any news headline about blockchain.",
       "One: are there real users, with a number, a date and a source? The e-rupee passes; most NFT collections do not.",
       "Two: does it meet Unit II's criteria: several writers who do not fully trust each other?",
       "Three: does it survive India's rules from Unit IV: 30% tax, FIU registration, the data protection law?"),
    null, { num: true, hot: 0 });
  H.bridge(S, "Lecture 18: Risks, challenges and solutions", "Every area today carries risks: energy, speed, quantum computers, rules, scams. Next we fix them.",
    nt("Next lecture looks at the dark side of this map.",
       "Energy use of mining, slow speed, the future quantum threat, changing rules, scams and hacked bridges between chains.",
       "For each risk we propose a fix: that is ILO 5.3 and 5.4.",
       "Homework: find one blockchain news story from this month and test it with the three questions."));
  H.threeThings(S, [["Real, but uneven", "e₹ live; NFTs shrank."], ["Old ideas, new places", "Each area uses Units I–IV."],
    ["Test every claim", "Users, criteria, rules."]],
    nt("One: some areas are real and growing, like the e-rupee pilot and supply chains; others shrank, like NFTs.",
       "Two: nothing here is new technology. Each area reuses an idea from Units I to IV.",
       "Three: test any claim with three questions: real users, Unit II fit, survives the rules.",
       "Now three quick questions."));
  H.mcq(S, 1, "A college stores only the SHA-256 fingerprint of each mark sheet on a ledger. What can an employer check?",
    ["The full marks list, read from the ledger", "The student's phone number", "Whether the student attended classes", "Whether the copy shown was changed"], 3,
    nt("Answer: D. Matching fingerprints prove the copy is unchanged.",
       "A is wrong: the ledger holds only the fingerprint, not the marks.",
       "B is wrong: no personal data is stored on the ledger.",
       "C is wrong: attendance was never recorded; a fingerprint proves only that a record is unchanged."));
  H.mcq(S, 2, "Which area had about 95% of its collections worth zero by September 2023?",
    ["Digital rupee (e₹)", "Supply chain tracing", "NFTs", "Layer-2 scaling"], 2,
    nt("Answer: C. dappGambl found 69,795 of 73,257 NFT collections at zero.",
       "A is wrong: the e-rupee is a live RBI pilot; its value is backed by RBI.",
       "B is wrong: supply chain tracing is in use, e.g. Carrefour's chicken with a farm QR code.",
       "D is wrong: layer-2 is growing; it is a way to scale, not a collectible."));
  H.mcq(S, 3, `Layer-2: ${L2.payments.toLocaleString("en-IN")} payments share one main-chain entry costing ₹${L2.fee_main}. Fee per payment?`,
    [`₹${L2.fee_each.toFixed(2)}`, "₹1", "₹10", `₹${L2.fee_main}`], 0,
    nt(`Answer: A. ₹${L2.fee_main} ÷ ${L2.payments} = ₹${L2.fee_each.toFixed(2)} each.`,
       "B is wrong: that divides by 100, not by 1,000.",
       "C is wrong: that divides by 10.",
       "D is wrong: that is the fee with no bundling at all, paid by every payment."));
  H.readMore(S, [["Book", BOOKS.kaushik], ["Book", BOOKS.furlonger], ["Standard", "W3C, Verifiable Credentials Data Model v2.0 (Recommendation, 15 May 2025)"]],
    "RBI press releases (e₹ pilots, 2022); RBI Handbook of Statistics, Table 152 (retail e₹); RBI Annual Reports 2024-25 and 2025-26 as reported (Deccan Herald, Business Standard); " +
    "BlackRock press release (20 Mar 2024); W3C press release (May 2025); PIB (24 Oct 2025); ESM Magazine (Carrefour, 7 Mar 2018); Hyperledger Walmart case study; " +
    "CFTC (9 Jan 2023); dappGambl via Digital Music News (Sept 2023); ethereum.org Dencun page; hashes by Python hashlib. Read 19–20 Dec 2026. Co-op numbers are teaching examples.",
    nt("Kaushik is the session-plan text book: read its chapter on blockchain applications.",
       "Furlonger and Uzureau, The Real Business of Blockchain, discuss how far each business use has really gone.",
       "The W3C standard shows how digital certificates are checked; read its introduction only.",
       "Facts change fast: every fact on these slides has its source and the date we read it."));
});

// ======================================================================= Lecture 18
decks[18] = () => H.build("lecture-18-risks-and-solutions", "Lecture 18: Risks, challenges and solutions", () => {
  const S = "Lecture 18", EN = N.energy, SC = N.scale, R = N.risks, RT = N.risk_total;
  const scam = R.find((r) => r.name === "Scams on members");
  H.titleSlide(S, "Risks, challenges and solutions", 18,
    nt("Lecture 18 of 19: the risks and challenges of blockchain as it grows, and what can be done about them.",
       "Last time we saw where blockchain is going. Today we ask what can go wrong on the way.",
       "Six risks: energy, speed, quantum computers, rules, scams and links between chains.",
       "For each one we propose a fix, and we score the fixes on our co-op example."));
  H.hook(S, "One payment network, 0.5% of world power", `${EN.btc_twh} TWh`, "Bitcoin mining's electricity a year (Cambridge, Apr 2025)",
    [[`≈ ${EN.btc_share}% of world power`, "hot"], [`${EN.btc_green}% sustainable`]],
    "Mining is a race of guesses, and the race eats power.",
    nt(`A Cambridge study (28 Apr 2025) put Bitcoin mining at about ${EN.btc_twh} TWh of electricity a year.`,
       `That is about ${EN.btc_share}% of all the world's electricity, for one payment network. ${EN.btc_green}% now comes from sustainable sources.`,
       "TWh means terawatt-hour: one billion kilowatt-hours, the units on your electricity bill.",
       "Ask: is this a problem with blockchain, or with one way of running it? Hold that thought."));
  H.trans(S, "From where it is going to what can go wrong", "Last lecture (L17)",
    "Eight areas where it is heading.", "Today (L18)", "Six risks, a fix for each.",
    nt("Last lecture: digital rupee, tokens, credentials, supply chain, DeFi, NFTs, layer-2, AI and IoT.",
       "Each of them carries risks. Some risks are old (scams), some are new (quantum computers).",
       "Unit IV taught us to score risks for one business. Today we look at risks for the whole field.",
       "This is ILO 5.3 (identify) and ILO 5.4 (propose mitigations)."),
    null);
  H.cards(S, "Why this topic is taught", [["Money at stake", "$17 billion lost to scams."],
    ["Design choice", "Many risks are fixable."], ["Your prototype", "Lecture 19 needs fixes."]],
    nt("One: real money is lost. Chainalysis estimated over USD 17 billion of crypto scam losses in 2025, a record.",
       "Two: many risks come from design choices, so a better design can remove them.",
       "Three: your paper prototype in Lecture 19 must show a risk-to-fix table, or it fails the review.",
       "So today you collect the fixes you will use next lecture."),
    null, { num: true, hot: 0 });
  H.definition(S, "Definition: a mitigation",
    "Mitigation: a step that makes a risk less likely or less harmful.",
    "Risk", "Mining uses huge energy", "change the design", "Output",
    "Proof of stake: −99.95% energy",
    nt("One input, one output. Input: a risk, here the energy use of proof of work (mining).",
       "Method: change the design so the risk shrinks. Here: replace the mining race with proof of stake.",
       "Output: Ethereum did this on 15 Sep 2022 and its energy use fell by about 99.95% (ethereum.org).",
       "A mitigation rarely makes risk zero. It lowers the likelihood or the impact."));
  H.outcomes(S, ["Identify six risks", "Energy, speed, quantum, rules, scams, links."], ["Propose a fix for each", "In a risk → solution table."], "5.3 and 5.4", "CO5");
  H.unitMap(S, MAP, 1, nt("Unit V: Lecture 17 the future, Lecture 18 its risks, Lecture 19 your design.",
    "Today is Lecture 18, in red. Lecture 17 is grey: done.",
    "Everything today feeds the 'risks' box of your design canvas next lecture.",
    "Keep your notes from Unit IV's risk score handy."), "Start with all six on one map.");
  H.picture(S, "5-18-risk-map.png", "Risk matrix for the co-op, impact across and likelihood up: scams 16 is High; rule changes 12, bridge 10, too slow 9, energy 8 and quantum 5 are Medium",
    nt("Our example business, with example numbers: six risks for the Ganga Jute Co-op on Unit IV's risk matrix, the same one as Lecture 13.",
       "Impact goes across, likelihood goes up, 1 to 5 each. Score = likelihood times impact. 15 or more is High: act now. 5 to 14 is Medium, below 5 is Low.",
       `Scams on members score ${scam.before[0]} × ${scam.before[1]} = ${scam.sb}: the only High risk. Weavers are new to phones and wallets.`,
       "Rule changes score 12, Medium but close. The quantum threat has huge impact but is rare today, so it scores only 5. We now take each risk in turn, with a real fact and a fix."));
  H.picture(S, "5-18-energy.png", "Ethereum energy before the Merge 100, after 0.05; Bitcoin still uses 138 TWh a year, 52.4% sustainable",
    nt("Risk 1, energy. Proof of work (PoW) is a race: thousands of machines guess numbers, and only one wins each block.",
       "On 15 Sep 2022 Ethereum switched to proof of stake (PoS): validators lock a deposit and are chosen to add blocks. No race.",
       `Ethereum's energy use fell by about 99.95%: if before was 100, after is ${EN.eth_after}.`,
       "Bitcoin still uses proof of work. Its fix so far is cleaner power: 52.4% sustainable (Cambridge, 2025)."));
  H.picture(S, "5-18-scaling.png", "UPI about 9,537 payments a second on average in November 2026; Bitcoin about 7 a second; gap about 1,362 times",
    nt(`Risk 2, speed. UPI handled ${SC.upi_month_bn} billion payments in November 2026: about ${SC.upi_per_sec.toLocaleString("en-IN")} a second on average.`,
       `Bitcoin's main chain manages about ${SC.btc_per_sec} a second (a common estimate; IACR ePrint 2019/416).`,
       `That is a gap of about ${SC.ratio.toLocaleString("en-IN")} times. Note the log scale: each step on the axis is ten times bigger.`,
       "Every node checks every block (Unit I). That is safe, but slow. Fix: do most work off the main chain."));
  H.codeSlide(S, "Python: 1,000 payments, one line on the chain", N.py18,
    nt("Real output, captured by running this code. This is the layer-2 fix from Lecture 17.",
       "1,000 payments stay off the main chain. One fingerprint of all of them goes on it.",
       "The main-chain fee of ₹100 is shared: 10 paise per payment.",
       "If anyone edits one payment, the summary no longer matches. Safety stays, cost falls."));
  H.cards(S, "Quantum computers threaten today's signatures", [["Today", "Keys rest on hard maths."],
    ["Risk", "Big quantum computer could forge."], ["Fix", "NIST standards, 13 Aug 2024."]],
    nt("Risk 3, quantum. Your wallet's digital signature (a proof you own the key) rests on maths that today's computers cannot crack.",
       "NIST warns that a large quantum computer could break today's public-key encryption. None that large exists yet.",
       "Fix: NIST published post-quantum standards on 13 Aug 2024: FIPS 203 for keys, FIPS 204 and 205 for signatures.",
       "Chains must plan the move early, because old signatures stay on the chain for ever."),
    "Next: rules that keep changing.", { num: true, hot: 1 });
  H.table(S, "Rules are still changing, in India and abroad", [["Rule", "What it says", "Since"],
    ["Income-tax 115BBH", "30% tax on VDA (crypto) income", "FY 2022-23"], ["Income-tax 194S", "1% TDS on VDA transfers", "1 Jul 2022"],
    ["PMLA + FIU-IND", "exchanges must register", "Mar 2023"], ["Full crypto law", "none yet (news, Dec 2026)", "pending"],
    ["EU MiCA", "one rulebook for crypto-assets", "30 Dec 2024"]],
    nt("Risk 4, regulation. Unit IV covered these rules; here we see them as a risk for the future.",
       "India taxes VDA income at 30% and deducts 1% TDS; exchanges register with FIU-IND under PMLA. VDA means virtual digital asset.",
       "As of Dec 2026 India still has no full crypto law (Inc42 news report, 17 Dec 2026). A project can be hit by a rule that does not exist yet.",
       "Fix: avoid a token unless it adds value, follow tax and FIU rules, and watch for new law. Europe's MiCA shows one clear rulebook is possible."),
    null, { colW: [2.5, 4.3, 2.2], rowH: 0.5 });
  H.bigStat(S, "Scams: the biggest risk for ordinary users", "$17 billion", "crypto scam losses in 2025 (Chainalysis estimate)",
    "Impersonation scams grew over 1,400%. Never share a key or code.",
    nt("Risk 5, scams. Chainalysis estimated over USD 17 billion of crypto scam losses in 2025, a record (reported 14 Jan 2026).",
       "Impersonation scams, where the scammer pretends to be an official or a company, grew more than 1,400% in a year.",
       "The chain itself was not broken. People were tricked into sending money or sharing keys.",
       "Fix: training, slow-down rules for big transfers, and one habit: never share a private key or a one-time code."),
    null);
  H.picture(S, "5-18-bridge-hack.png", "Ronin bridge: 9 keys, 5 needed; attackers stole 5; about 625 million dollars taken",
    nt("Now a case where it went wrong, risk 6: links between chains (interoperability). A bridge moves tokens from one chain to another.",
       "The Ronin bridge (Axie Infinity game) needed 5 of 9 key signatures to release funds. Attackers got 5 keys: 4 held by one company, plus 1 more.",
       "On 23 Mar 2022 they forged withdrawals and took about USD 625 million. Nobody noticed until 29 Mar.",
       "Fix: more keys, held by truly separate groups, alerts on big withdrawals, and fewer bridges."));
  H.table(S, "Risk → solution: six fixes in one table", [["Risk", "Solution", "Example"],
    ["Energy", "proof of stake or voting", "Ethereum −99.95%"], ["Speed and cost", "layer-2 batching", "Dencun, 2024"],
    ["Quantum", "move to new signatures", "NIST FIPS 203-205"], ["Rules", "no needless token; register", "FIU-IND, MiCA"],
    ["Scams", "train users; delay big transfers", "never share keys"], ["Bridges", "more, separate keys; alerts", "Ronin lesson"]],
    nt("This is ILO 5.4: one proposed mitigation for each risk. Copy this table: you will use it in Lecture 19.",
       "Read across one row: energy risk, solution proof of stake or member voting, real example Ethereum's 99.95% cut.",
       "Some fixes are technical (layer-2, new signatures); some are human (training, rules).",
       "Ask: which row would matter most for a college certificate chain? (Probably scams and privacy, not energy.)"),
    null, { colW: [2.2, 3.7, 3.1], rowH: 0.47 });
  H.picture(S, "5-18-ganga-before-after.png", `Co-op risk scores before and after fixes; total falls from ${RT.before} to ${RT.after}`,
    nt(`Back to our example business, with example numbers: the co-op applies the six fixes. Total risk score falls from ${RT.before} to ${RT.after}.`,
       `Scams: likelihood ${scam.before[0]} × impact ${scam.before[1]} = ${scam.sb}; after training, ${scam.after[0]} × ${scam.after[1]} = ${scam.sa}.`,
       "Energy falls to 2 because the co-op uses a vote of known members, with no mining at all.",
       "The quantum score only falls from 5 to 3: the fix is a plan, and the threat is still in the future. After the fixes no risk is High (15 or more)."));
  H.cards(S, "Every fix has a cost of its own", [["Proof of stake", "Big holders get more say."],
    ["Layer-2", "One more layer to trust."], ["Training", "Takes time and money."]],
    nt("No fix is free. Proof of stake saves energy, but those who lock up more coins get more say.",
       "Layer-2 cuts cost, but users must trust the bundling layer to post honest summaries.",
       "Training weavers against scams works, but costs time and money every year.",
       "So a good design names the fix and its cost. Unit IV's value check still applies."),
    null, { num: true });
  H.bridge(S, "Lecture 19: Design and paper prototype", "Last lecture of the course. Bring paper, a pencil and today's risk → solution table.",
    nt("Next lecture is a workshop, and the last lecture of the subject.",
       "In teams you design a blockchain solution and draw a paper prototype: screens on paper, no code.",
       "Your design must include a risks box filled from today's table.",
       "Homework: form teams of three and pick a local problem: a market, a co-op, a college office, a Puja committee."));
  H.threeThings(S, [["Six risks", "Energy, speed, quantum, rules, scams, links."], ["Each has a fix", "PoS, layer-2, NIST, training…"],
    ["Fixes cost too", "Name the cost."]],
    nt("One: six risks: energy use, speed, the quantum threat, changing rules, scams and links between chains.",
       "Two: each has a fix: proof of stake, layer-2, new signatures, following the rules, training, safer bridges.",
       "Three: every fix has its own cost, so a design must name both.",
       "Now three quick questions."));
  H.mcq(S, 1, "Ethereum's 2022 switch from proof of work to proof of stake mainly cut what?",
    ["The number of users", "Energy use, by about 99.95%", "Transaction fees, to zero", "The need for validators"], 1,
    nt("Answer: B. The Merge removed the mining race, cutting energy by about 99.95%.",
       "A is wrong: users were not removed; the change was in how blocks are made.",
       "C is wrong: fees still exist; layer-2 is the tool for lower fees.",
       "D is wrong: proof of stake still needs validators; they lock a deposit instead of mining."));
  H.mcq(S, 2, "In the Ronin hack, attackers held 5 of the 9 validator keys. Which fix fits best?",
    ["Make the chain fully public", "Issue a new token", "More keys, held by separate groups", "Store more data on chain"], 2,
    nt("Answer: C. More keys in separate hands makes stealing a majority much harder.",
       "A is wrong: being public does not protect the bridge's keys.",
       "B is wrong: a token adds tax and price risk but no key safety.",
       "D is wrong: more data on chain raises cost and does not guard the keys."));
  H.mcq(S, 3, `Scam risk: likelihood ${scam.before[0]}, impact ${scam.before[1]}. After training: likelihood ${scam.after[0]}, impact ${scam.after[1]}. New score?`,
    [String(scam.sb), String(scam.after[0] * scam.before[1]), String(scam.before[0] * scam.after[1]), String(scam.sa)], 3,
    nt(`Answer: D. New score = ${scam.after[0]} × ${scam.after[1]} = ${scam.sa}.`,
       `A is wrong: ${scam.sb} is the old score, before training.`,
       `B is wrong: it uses the new likelihood with the old impact: ${scam.after[0]} × ${scam.before[1]}.`,
       `C is wrong: it uses the old likelihood with the new impact: ${scam.before[0]} × ${scam.after[1]}.`));
  H.readMore(S, [["Book", BOOKS.kaushik], ["Book", BOOKS.narayanan], ["Standard", "NIST FIPS 203, 204, 205: post-quantum standards (13 Aug 2024)"]],
    "Cambridge CCAF study (28 Apr 2025); ethereum.org (The Merge, Dencun); IACR ePrint 2019/416; NPCI UPI data via Inc42 (Nov 2026); NIST news (13 Aug 2024); " +
    "Income Tax Dept (115BBH, 194S); PIB (FIU-IND, 28 Dec 2023); Inc42 (17 Dec 2026); ESMA (MiCA); Chainalysis via Decrypt (14 Jan 2026); " +
    "TechCrunch and Halborn (Ronin, 2022). Read 19–20 Dec 2026. Co-op scores are teaching examples.",
    nt("Kaushik, the session-plan text book: read the chapter on blockchain challenges and limits.",
       "Narayanan and others, Bitcoin and Cryptocurrency Technologies: the chapter on mining explains why proof of work uses energy.",
       "NIST's news page on the post-quantum standards is short and readable.",
       "Every number on these slides has its source and the date read; check again before an exam, as facts change."));
});

// ======================================================================= Lecture 19
decks[19] = () => H.build("lecture-19-design-and-paper-prototype", "Lecture 19: Design a solution and build a paper prototype", () => {
  const S = "Lecture 19", BT = N.batch, V = N.validators, P = require("./u5_proto_cases.json");
  H.titleSlide(S, "Design a solution: a paper prototype", 19,
    nt("Lecture 19, the last lecture of the subject. Today is a workshop.",
       "In teams of three you design a blockchain solution and draw it on paper: no code, no app.",
       "We walk the Ganga Jute Co-op through an eight-step canvas first, then you do your own.",
       "At the end, teams swap papers and score each other with a rubric."));
  H.hook(S, "Big apps begin as pencil sketches", "1 page", "A paper prototype: screens drawn by hand, tested before code",
    [["who uses it"], ["what goes on chain"], ["who checks", "hot"]],
    "Ten minutes of drawing can save ten weeks of building the wrong thing.",
    nt("A paper prototype is a hand-drawn model: boxes for screens, arrows for steps.",
       "Designers use it because paper is cheap to change. Crossing out a box costs nothing; rebuilding an app costs months.",
       "Your one page answers three questions: who uses it, what goes on the chain, and who checks it.",
       "Hand out paper now: each team needs two sheets."));
  H.trans(S, "From risks and fixes to your own design", "Last lecture (L18)",
    "Six risks, a fix for each.", "Today (L19)", "Design, draw, review.",
    nt("Last lecture gave us a risk-to-solution table: energy, speed, quantum, rules, scams, bridges.",
       "Lecture 8 gave the first thoughts of an action plan. Today we finish that plan as a drawn design.",
       "Today uses all five units at once. That is ILO 5.7: integrate the whole course.",
       "ILO 5.5 is the design; ILO 5.6 is the paper prototype others review."),
    null);
  H.cards(S, "Why this topic is taught", [["Cheap to change", "Erase, not rebuild."],
    ["Easy to review", "Anyone can read paper."], ["Joins five units", "One page, whole course."]],
    nt("One: paper is cheap to change. A wrong idea costs an eraser, not a budget.",
       "Two: anyone can review paper: a weaver, a manager, an examiner. No laptop needed.",
       "Three: one page forces you to use all five units together. That is the course in one sheet.",
       "Employers ask for exactly this skill: explain a solution simply before building it."),
    null, { num: true, hot: 0 });
  H.definition(S, "Definition: a paper prototype",
    "Paper prototype: hand-drawn screens and steps, tested before any code.",
    "Input", "Co-op: prove origin, fair pay", "8-step canvas", "Output",
    "1 page + 3 screens",
    nt("One input, one output. Input: the co-op's problem: shops abroad want proof of origin and fair pay.",
       "Method: the eight-step design canvas we see in two slides.",
       "Output: one page with the design, plus three drawn screens: weaver, co-op office, shop abroad.",
       "Formal name: low-fidelity (rough, hand-drawn) prototype."));
  H.outcomes(S, ["Design a solution", "Fill the 8-step canvas."], ["Draw a paper prototype", "Three screens, peer reviewed."], "5.5 and 5.6 (5.7: course wrap-up)", "CO5");
  H.unitMap(S, MAP, 2, nt("Unit V: Lecture 17 the future, Lecture 18 risks and fixes, Lecture 19 your design.",
    "Today is Lecture 19, in red: the last lecture of the subject.",
    "CO5 asks you to design an action plan or paper prototype. Today you do exactly that.",
    "We start with the whole course on one picture."), "The whole course on one page.");
  H.picture(S, "5-19-course-wrap.png", "Five units feed one prototype: technology, when to use it, new models, risk and rules, future and plan",
    nt("Let us wrap up the course: each unit gives one part of your design.",
       "Unit I: how it works, public or private, privacy. Unit II: when blockchain is the answer, value, action principles.",
       "Unit III: tokens, smart contracts, platforms. Unit IV: risk score, value, buy-in, law and governance.",
       "Unit V: where it is going, the fixes, and today's prototype. All five land on one page."));
  H.picture(S, "5-19-design-canvas.png", "Design canvas: 1 problem, 2 users, 3 need it, 4 chain type, 5 on chain, 6 who checks, 7 token, 8 risks",
    nt("The design canvas: eight boxes, filled in order. The grey line in each box names the unit that taught it.",
       "Step 3 is in red because it can stop the whole design: if Unit II's six questions say no, you need a database, not a blockchain.",
       "Steps 4 to 6 come from Unit I; step 7 from Units III and IV; step 8 from Unit IV and Lecture 18.",
       "Draw this grid on your first sheet now. We fill it for the co-op together."));
  H.table(S, "Steps 1–3 for the co-op: yes, it needs a chain", [["Question (Wüst & Gervais)", "Co-op answer"],
    ...N.wg_walk],
    nt("Steps 1 and 2: problem is proof of origin and fair pay; users are 40 weavers, the co-op office, the Kolkata exporter, an auditor and shops abroad.",
       "Step 3: Unit II's six questions (Wüst and Gervais, 2018). Read each row and its answer.",
       `Result: several known writers who do not fully trust each other, and outsiders must check. So: ${N.wg_result}.`,
       "Unit II's 'public permissioned' means the same here: a consortium chain anyone can read.",
       "If any answer had been 'one writer' or 'one party all trust', we would stop here and use a database."),
    null, { colW: [4.6, 4.4], rowH: 0.48 });
  H.cards(S, "Steps 4–6: chain, data and checkers", [["4 Chain type", "Consortium (Unit II: public permissioned)."],
    ["5 On chain", "Batch, bags, pay, fingerprints."], ["6 Who checks", `${V.n} validators; not the L16 board.`]],
    nt("Step 4, chain type: a consortium chain run by known members, readable by buyers (Unit I).",
       "Step 5, on chain: batch number, bag count, amount paid and fingerprints. Names, phone numbers and photos stay off chain.",
       `Step 6, who checks: ${V.n} validators (${V.names.join(", ")}) vote. With n = 3f + 1 = ${V.n}, the vote still works if f = ${V.f} member is faulty or dishonest.`,
       "That rule, n = 3f + 1, is from PBFT (Castro and Liskov, 1999), the voting style we met in Unit I.",
       "The validators are not the same group as the governance board (Lecture 16). The board sets the rules; the validators check each record."),
    null, { num: true });
  H.cards(S, "Steps 7–8: no token; a risk table", [["7 Token?", "No: pay in rupees."],
    ["8 Risks", "Scams, rules, bridges: fixes."]],
    nt("Step 7, token: no. Weavers want rupees, by bank transfer or UPI. A token would add 30% tax, 1% TDS and price swings (Unit IV).",
       "Step 8, risks: copy the rows from Lecture 18's table that matter here: scams (train weavers), rules (no token, follow FIU and tax), bridges (none).",
       "The energy risk is already gone: the co-op votes, it does not mine.",
       "The canvas is now full. Next: draw what each user sees."),
    "Now draw the screens.", { num: true });
  H.picture(S, "5-19-paper-screens.png", `Three paper screens: weaver sees batch ${BT.batch}, 10 bags, paid 1,200 rupees; co-op office sees 400 bags, 48,000 rupees; shop abroad scans QR`,
    nt(`Our example business, with example numbers. Weaver's phone: batch ${BT.batch}, my bags ${BT.bags_each}, paid ${rs(BT.pay_weaver)} at ${rs(BT.pay_bag)} a bag, above the co-op floor of ${rs(BT.floor)}.`,
       `Co-op office: batch ${BT.batch} has ${BT.bags} bags from ${BT.weavers} weavers, total ${rs(BT.pay_total)}; all ${V.n} validators agreed.`,
       "Shop abroad scans a QR code on the bag: origin Hooghly, fair pay checked, record unchanged.",
       "Draw these three boxes on your second sheet. Dashed lines mean 'drawn on paper'."));
  H.mathRows(S, "One batch, checked by hand", [
    ["bags", `${BT.weavers} weavers × ${BT.bags_each} bags = ${BT.bags} bags`],
    ["one weaver", `${BT.bags_each} × ${rs(BT.pay_bag)} = ${rs(BT.pay_weaver)}`],
    ["fair pay?", `${rs(BT.pay_bag)} ≥ floor ${rs(BT.floor)}  → yes`],
    ["batch total", `${BT.bags} × ${rs(BT.pay_bag)} = ${rs(BT.pay_total)}`, 20, true]],
    nt("These are example numbers. Check the screens by hand before trusting them.",
       `${BT.weavers} weavers each bring ${BT.bags_each} bags: ${BT.bags} bags, the same batch ${BT.batch} we met in Unit I.`,
       `Each bag earns ${rs(BT.pay_bag)}, above the co-op's floor price of ${rs(BT.floor)}: fair pay is a yes.`,
       `The batch total is ${rs(BT.pay_total)}. These are the amounts that go on the chain, with a fingerprint.`),
    "Now let the computer lock the batches together.");
  H.codeSlide(S, "Python: a toy chain of co-op batches", N.py19,
    nt("Real output, captured by running this code: a toy chain of three batch records.",
       "Each record's fingerprint includes the one before, so the records are locked together (Unit I).",
       "Someone cuts the pay in batch 16 from 48,000 to 40,000. Batch 16 and every later batch now show BROKEN.",
       "This is what the shop abroad's 'record unchanged' line means on the paper screen."));
  H.picture(S, "5-19-interactive.png",
    "The page passes the Ganga design with 0 warnings and gives a rushed design 5 warnings",
    nt("Open 5-19-paper-prototype-interactive.html in any browser; it works offline.",
       "Pick the problem, the answers to the six questions, the chain type, what goes on chain, who validates and token yes or no.",
       `The card on the right is your one-page prototype. The co-op design gets 0 warnings; the rushed design gets ${P.rushed.warnings.length}.`,
       "Each warning names the unit it comes from. Try 'College mark sheets' and see why one writer means a database.",
       "Pick 'My own idea' and every part starts empty: the card says 'Fill all 7 parts' until your team has answered all seven."));
  H.cards(S, "When it fails: names and a token on a public chain", [["Names on chain", "Cannot erase: DPDP sec. 12."],
    ["Public + mining", "Known writers; wasted power."], ["Token", "30% tax, no gain."]],
    nt("Now a design that goes wrong: the rushed design from the page. It puts weavers' names and phone numbers on a public chain, uses mining, and issues a token.",
       "Names on chain clash with the right to erasure in India's Digital Personal Data Protection Act 2023, section 12: a chain cannot forget.",
       "Mining among known members wastes energy (Lecture 18). The token adds 30% tax and 1% TDS but no benefit to weavers.",
       "Five warnings, five units ignored. Every fix is on the canvas: fingerprints only, a vote, no token."),
    null, { hot: 0 });
  H.table(S, "Peer review: score another team out of 10", [["Criterion", "0", "1", "2"], ...N.rubric],
    nt(`Swap papers with the team next to you. Score each row 0, 1 or 2; the total is out of ${N.rubric_max}.`,
       "Row 2 checks Unit II's six questions; row 3 checks privacy from Unit I; row 4 checks the n = 3f + 1 rule.",
       "Write one sentence of advice under the score. Be kind and specific: 'move names off chain', not 'bad'.",
       "A design scoring 8 or more is ready to present; below 6, fix it first."),
    null, { colW: [3.3, 1.9, 1.9, 1.9], rowH: 0.5, fs: 14 });
  H.table(S, "Today's hour, step by step", [["Time", "What your team does"], ...N.workshop],
    nt("This is how we use the hour. Keep to the clock.",
       "Ten minutes recap; twenty-five minutes to fill the canvas and draw three screens.",
       "Fifteen minutes to swap and score with the rubric; ten minutes for two teams to present.",
       "Take a photo of your final page: it is your revision note for the exam."),
    null, { colW: [2.0, 7.0], rowH: 0.55 });
  H.bridge(S, "Next lecture: none — your prototype review", "This was the last lecture. Revise all five units with your one page; it may surprise you where blockchain goes next.",
    nt("There is no next lecture: this was lecture 19 of 19. Your next step is the prototype review and the exam.",
       "Exam preparation: one page per unit. Unit I how it works; Unit II the six questions; Unit III tokens and contracts; Unit IV risk and rules; Unit V trends and fixes.",
       "Practise the question types: explain a criterion, score a risk, design a small solution.",
       "The surprise: the money in your pocket may already be a token one day. Keep reading the sources; facts change."));
  H.threeThings(S, [["Draw before code", "Paper is cheap to change."], ["Test with Unit II", "Six questions first."],
    ["Fingerprints only", "Personal data stays off chain."]],
    nt("One: draw before you code. A one-page paper prototype finds mistakes cheaply.",
       "Two: always test the idea with Unit II's six questions before choosing a chain.",
       "Three: put fingerprints and amounts on chain; keep names, phone numbers and files off it.",
       "Now three final questions."));
  H.mcq(S, 1, "Only the college exam office writes mark sheet records. What do Unit II's six questions suggest?",
    ["A public blockchain", "A consortium chain", "An ordinary database", "Proof of work mining"], 2,
    nt("Answer: C. With only one writer, an ordinary database is enough.",
       "A is wrong: a public chain is for many unknown writers.",
       "B is wrong: a consortium needs several known writers who do not fully trust each other.",
       "D is wrong: mining is a way to agree among many writers; one writer has nobody to agree with."));
  H.mcq(S, 2, `The co-op has ${V.n} validators that vote, with n = 3f + 1. How many faulty validators can it handle?`,
    ["0", String(V.f), "3", String(V.n)], 1,
    nt(`Answer: B. ${V.n} = 3f + 1 gives f = ${V.f}.`,
       "A is wrong: the vote is built to survive some faulty members.",
       "C is wrong: 3 faulty out of 4 would outvote the honest one.",
       "D is wrong: if all 4 are faulty, nothing can be trusted."));
  H.mcq(S, 3, "Which item should stay off the co-op's chain?",
    ["Weavers' names and phone numbers", "Fingerprint of each batch record", "Amount paid per batch", "Batch number and date"], 0,
    nt("Answer: A. Personal data cannot be erased from a chain, so it stays off.",
       "B is wrong: the fingerprint is exactly what the chain should hold.",
       "C is wrong: the amount paid is the fair-pay proof that buyers check.",
       "D is wrong: batch number and date are not personal and link the bag to its record."));
  H.readMore(S, [["Book", BOOKS.furlonger], ["Book", BOOKS.kaushik], ["Paper", "Wüst & Gervais, Do you need a Blockchain? (IEEE CVCBT 2018)"]],
    "Wüst & Gervais (2018), eprint.iacr.org/2017/375; Castro & Liskov, PBFT (OSDI 1999); DPDP Act 2023 sec. 12 (indiacode.nic.in); Income Tax Dept (115BBH, 194S); " +
    "hashes by Python hashlib; the prototype page 5-19-paper-prototype-interactive.html. Read 19–20 Dec 2026. Co-op names and numbers are teaching examples.",
    nt("Furlonger and Uzureau, The Real Business of Blockchain: read the closing chapters on planning a blockchain strategy.",
       "Kaushik, the session-plan text book: revise the applications chapter with your one-page design beside it.",
       "Wüst and Gervais is a short paper; its flowchart is the six questions we used today.",
       "Thank you for this course. Keep your one page: it is the whole subject."));
});

(async () => {
  const want = process.argv.slice(2).map(Number);
  for (const k of Object.keys(decks).map(Number)) if (!want.length || want.includes(k)) await decks[k]();
})().catch((e) => { console.error(e); process.exit(1); });
