// make_slides.js — Blockchain (GE 5B-05) · Unit II "Applying blockchain in traditional business contexts" ·
// Lectures 5–8, one deck per lecture. Every number comes from u2_numbers.json (made by u2_numbers.py); every
// picture from make_u2_figs.py. Co-op numbers are example numbers and the slides say so.
// Run: python3 u2_numbers.py && python3 make_u2_figs.py && NODE_PATH=/tmp/pg/node_modules node make_slides.js [5 6 7 8]
// Then: python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
const path = require("path");
const B = require("/mnt/project-files/course-materials/blockchain/shared/bc_base.js");
const UNIT = path.resolve(__dirname, "../..");
const N = require("./u2_numbers.json");
const H = B.init({ unit: 2, unitTitle: "Applying blockchain in traditional business contexts", unitDir: UNIT,
  steps: [["5", "Disrupt or sustain"], ["6", "When is it the answer?"], ["7", "Action principles"], ["8", "Your action plan"]] });
const { nt, assert } = H;
const { BOOKS, DATA } = B;
const MAP = "Unit II map: four lectures, one plan";
const rs = (x) => "₹" + Number(x).toLocaleString("en-IN");
const L5 = N.L5, L6 = N.L6, L7 = N.L7, L8 = N.L8, D = N.dlr;
const decks = {};
const mapSlide = (S, cur, notes, nextT) => H.unitMap(S, MAP, cur, notes, nextT);
const IL = "Iansiti & Lakhani, The Truth About Blockchain (Harvard Business Review, Jan–Feb 2017)";
const COOP = "Ganga Jute Co-op is an example business; its numbers are example numbers";
const SKF_SHEETS = "SKF can put the hash on its own verification page. A chain is needed only when several colleges issue and check the sheets.";
const CONSORTIUM = "Public permissioned here = a consortium chain (Lecture 2) that anyone can read.";
// a one-line caption under a table or cards (styled as a caption, like a figure label)
const caption = (s, text, y) => H.small(s, text, { objectName: "label caption", x: 0.5, y, w: 9, h: 0.58, fontSize: 15, color: B.NAVY, bold: true });

// ======================================================================= Lecture 5
decks[5] = () => H.build("lecture-05-disrupt-or-sustain", "Lecture 5: To disrupt or sustain", () => {
  const S = "Lecture 5";
  const extra = L5.weaver_direct - L5.weaver_now;
  H.titleSlide(S, "To disrupt or sustain: where blockchain adds value", 5,
    nt("Lecture 5, the first lecture of Unit II. Unit II asks one practical question: where does blockchain fit a real business?",
       "Today we meet two kinds of change, sustaining and disruptive, and see where each one creates value.",
       "We use one real case (banks settling short loans on a shared ledger) and our example business, the Ganga Jute Co-op.",
       "No coding background needed. One short Python demo at the end."));
  H.hook(S, "Same train, faster ticket, or a new kind of ride?", "Same or new?", "two ways a business can change",
    [["e-ticket: same train"], ["app cab: new model", "hot"]],
    "The e-ticket made the old railway job faster. The app cab changed who earns the money.",
    nt("Ask: when IRCTC moved to e-tickets, did the railway business change? No. The same train, the same seat, just a faster ticket.",
       "Ask: when app cabs came, what changed? The taxi stand and its middle people lost their role. A new business model.",
       "The first kind of change is called sustaining. The second is called disruptive.",
       "Today we ask the same question about blockchain: does it make today's job faster, or does it change the game?"));
  H.trans(S, "From Lecture 4: the framework, now the value", "Last time (Lecture 4)",
    "Fitting blockchain in: integration challenges.", "Today (Lecture 5)", "Its value: sustain or disrupt?",
    nt("Our last lecture closed Unit I with a business application framework: the challenges of fitting blockchain into a business.",
       "Old systems, data typed in wrongly, speed, cost, skills, and partners who must all join.",
       "That told us how hard it is. Today we ask the other side: what value do we get for that effort?",
       "We start Unit II, which is all about applying blockchain in traditional businesses."),
    "Why ask this first?");
  H.cards(S, "Why this question comes first", [["Plans differ", "Faster job or new model?"],
    ["Most uses sustain", "Real wins are quiet."], ["Hype says 'disrupt'", "Check it first."]],
    nt("A manager must know which kind of change they are buying. A sustaining project needs a budget and a pilot. A disruptive one changes the whole company.",
       "Most real blockchain wins so far make an existing chain faster or cleaner: tracing food, checking a certificate.",
       "Newspapers often say blockchain 'will disrupt everything'. Today we learn to test that claim.",
       "Formal names: sustaining innovation and disruptive innovation, from Christensen (1997)."),
    "Now the definition.", { num: true, hot: 0 });
  H.definition(S, "Definition: sustaining vs disruptive",
    "Sustaining: does today's job better. Disruptive: changes who earns, or how.",
    "Input", "Co-op's paper slips, 4 parties", "add a shared record", "Output", "Same chain, answer in minutes",
    nt("Sustaining innovation makes today's process cheaper, faster or safer for the same customers and the same players.",
       `Example business: the Ganga Jute Co-op's bags pass through ${L5.coop.parties.length} parties, with paper slips at each hand-over.`,
       `Add one shared record of every hand-over, and a shop abroad gets its answer in minutes instead of ${L5.trace_before_days} days. The chain is the same: that is sustaining.`,
       "Disruptive innovation changes the business model: a middle step loses its role, or money flows a new way. Christensen, The Innovator's Dilemma, 1997."));
  H.outcomes(S, ["Tell disruptive from sustaining", "Label a blockchain use as one or the other."],
    ["Spot where it drives value", "Sectors, enterprises, business models."], "2.1 and 2.2", "CO2");
  mapSlide(S, 0, nt("Unit II has four lectures, all for CO2: apply criteria to decide when blockchain is the right business answer.",
    "Lecture 5 today: where value comes from. Lecture 6: when blockchain is the answer, and when a database is enough.",
    "Lecture 7: action principles for managing a project. Lecture 8: you draft an action plan for a business of your choice.",
    "The Ganga Jute Co-op walks through all four lectures."), "First, the two kinds of change on one picture.");
  H.picture(S, "2-05-sustain-vs-disrupt.png", "Top: the co-op's chain stays the same and gets a shared record. Bottom: the co-op sells direct to shops; the exporter becomes optional",
    nt(`Top row, sustaining: weaver, co-op, exporter, shop abroad. Nobody leaves. One shared record makes the 'where was it made?' answer take minutes, not ${L5.trace_before_days} days.`,
       "Bottom row, disruptive: the co-op sells straight to shops abroad, with the proof of origin attached. The exporter becomes optional.",
       "Same technology, two very different business stories. The second one is harder: it needs new customers, new trust, new contracts.",
       `${COOP}.`));
  H.table(S, "Two kinds of change, side by side", [["", "Sustaining", "Disruptive"],
    ["Who is in the middle", "Same players", "A middle step changes"], ["Business model", "Same", "New way to earn"],
    ["Customers", "Same customers", "Often new ones"], ["Risk", "Lower", "Higher"],
    ["Co-op example", "Faster proof of origin", "Direct sale to shops"]],
    nt("Read across each row. Sustaining keeps the players and the business model; it improves the process.",
       "Disruptive changes who is in the middle or how money is earned. It often finds new customers too.",
       "Risk: a sustaining project can fail quietly and cheaply. A disruptive one bets the business model.",
       "Most companies start with sustaining projects. That is not a weakness: it is how value is proved first."),
    "Researchers drew this as a 2×2 picture.", { colW: [2.6, 3.2, 3.2], rowH: 0.5 });
  H.picture(S, "2-05-novelty-coordination-2x2.png", "Iansiti and Lakhani's 2x2: novelty across, coordination up; single use, localization, substitution, transformation",
    nt("Iansiti and Lakhani, Harvard Business Review, January–February 2017, 'The Truth About Blockchain'.",
       "Across: novelty, how new the idea is to the world. Up: coordination, how many parties must agree before it works.",
       "Their examples: single use (bitcoin payments), localization (private ledgers for financial deals), substitution (shop gift cards based on bitcoin), transformation (self-executing smart contracts).",
       "Their key claim: blockchain is a foundational technology, like TCP/IP (the internet's basic rules), not a sudden disruptive one. Change comes slowly, bottom-left first."));
  H.cards(S, "What the 2×2 tells a manager", [["Start bottom-left", "Few parties, familiar job."],
    ["Coordination is slow", "Every partner must agree."], ["Top-right takes years", "Plan, don't promise."]],
    nt("Start where few parties must agree and the job is familiar: that is where pilots succeed.",
       "Every extra partner adds meetings, contracts and IT work. This is why big shared networks grow slowly.",
       "Transformation, like contracts that run by themselves, needs many parties plus new rules. It is real, but far away for most firms.",
       "For the co-op: a shared record between four parties is substitution-like, not transformation."),
    "Value by sector.", { num: true, hot: 0 });
  const secT = H.table(S, "Where blockchain drives value: five sectors", [["Sector", "Real example (year)", "What it adds", "Kind"],
    ["Supply chain", "Walmart mango tracing (2016)", "Trace in seconds", "Sustaining"],
    ["Banking", "IBBIC: 15 Indian banks, letters of credit (2021)", "Paperless LCs (planned)", "Sustaining"],
    ["Health records", "Estonia: health-record logs (2016)", "Tamper-evident logs", "Sustaining"],
    ["Land records", "Georgia: title hashes (2016–17)", "Proof a deed is unchanged", "Sustaining"],
    ["Certificates", "MIT: 111 digital diplomas (2017)", "Employer checks alone", "Partly disruptive"]],
    nt("Five sectors from the session plan, each with one real, sourced example. Years are when each project started or was announced.",
       "IBBIC (now IBDIC, Indian Banks' Digital Infrastructure Company) plans letters of credit on blockchain; a letter of credit (a bank's promise to pay a seller) is a paper-heavy trade document.",
       "Georgia's land registry put fingerprints (hashes) of title documents on a public blockchain. Estonia protects the activity logs of health records.",
       `MIT's diplomas are partly disruptive: an employer checks a degree online without calling the registrar's office. For our own mark sheets: ${SKF_SHEETS}`),
    "Where is it used today?", { colW: [1.6, 3.6, 2.3, 1.5], rowH: 0.45, fs: 13 });
  caption(secT, SKF_SHEETS, 4.07);
  H.picture(S, "2-05-shared-ledger-repo.png", `Broadridge DLR: banks settle $${D.adv_2025_bn} billion a day of short loans on a shared ledger (${D.month} 2025), up from $${D.adv_2024_bn} billion a year before`,
    nt("Where is this used today? One real example: Broadridge's DLR (Distributed Ledger Repo), a shared ledger run for large banks.",
       "A repo is a short loan backed by bonds, often for one night. Banks do these every day, in huge amounts.",
       `In ${D.month} 2025 banks settled on average $${D.adv_2025_bn} billion a day on it, up ${D.growth_pct}% from $${D.adv_2024_bn} billion a day a year before. Source: Broadridge press release, ${D.release}.`,
       "Note the kind: the same banks, the same short loans, settled faster on one shared record. A sustaining use."));
  H.cards(S, "Value lives in three places", [["Inside one firm", "Cleaner, cheaper records."],
    ["Across firms", "One shared truth."], ["New business model", "A middle step removed."]],
    nt("The session plan asks where blockchain drives value across sectors, enterprises and business models.",
       "Inside one enterprise: honestly, a normal database often does this better. Lecture 6 tests it.",
       "Across firms: this is blockchain's home ground. Several firms write to one record nobody can secretly change.",
       "Business model: the rarest and riskiest kind. A middle step loses its role and money flows a new way."),
    "Now the co-op, with numbers.", { num: true, hot: 1 });
  H.picture(S, "2-05-coop-value.png", `Co-op example numbers: answer time ${L5.trace_before_days} days to ${L5.trace_after_min} minute; weaver earns ${rs(L5.weaver_now)} via exporter, ${rs(L5.weaver_direct)} selling direct`,
    nt(`Example numbers. Left, sustaining: today a shop abroad asks 'where was this bag made?'. The answer takes ${L5.trace_before_days} days and ${L5.trace_calls} phone calls. With a shared record: about ${L5.trace_after_min} minute.`,
       `Right, disruptive: a bag sells for ${rs(L5.shop_price)} in the shop. Through the exporter the weaver gets ${rs(L5.weaver_now)} (${L5.share_now}%). Selling direct, with proof attached, ${rs(L5.weaver_direct)} (${L5.share_direct}%).`,
       "The left change is cheap and safe. The right change needs new contracts, shipping and trust: a new business model.",
       `${COOP}.`));
  H.mathRows(S, "Worked example: what a direct sale adds", [
    ["via exporter", `${rs(L5.weaver_now)} ÷ ${rs(L5.shop_price)} = ${L5.share_now}%`],
    ["direct sale", `${rs(L5.weaver_direct)} ÷ ${rs(L5.shop_price)} = ${L5.share_direct}%`],
    ["extra per bag", `${rs(L5.weaver_direct)} − ${rs(L5.weaver_now)} = ${rs(extra)}`],
    ["200 bags", `200 × ${rs(extra)} = ${rs(200 * extra)}`, 20, true]],
    nt("Do this on paper. All numbers are example numbers for the Ganga Jute Co-op.",
       `Share = what the weaver gets ÷ the shop price. ${L5.weaver_now} ÷ ${L5.shop_price} is ${L5.share_now}%. ${L5.weaver_direct} ÷ ${L5.shop_price} is ${L5.share_direct}%.`,
       `The difference is ${rs(extra)} per bag. For 200 bags, ${rs(200 * extra)} more reaches the weavers.`,
       "Ask: who loses this money today? The middle step. That is why disruptive change meets resistance."),
    "A toy shared record in Python.");
  H.codeSlide(S, "Python: one shared record traces a bag", L5.py,
    nt("Real output, captured by running this code. It uses only hashlib, Python's built-in SHA-256.",
       "Each hand-over record is sealed with a short fingerprint (hash) of itself plus the record before it, the chain idea from Unit I.",
       "The shop abroad reads four records and sees the whole journey of bag B123: no phone calls.",
       "This is the sustaining use: the same four parties, one shared record. The bag and weaver codes are teaching examples."));
  H.bigStat(S, "Failure case: 'disrupting payments', 2017", "$0.20 → $20", "Steam's bitcoin fee per payment, December 2017",
    "Steam stopped taking bitcoin: fees and price swings were too high.",
    nt("A real failure of a disruptive claim. On 6 December 2017 Valve's Steam store stopped accepting bitcoin.",
       "Valve said the fee per payment had grown from about 20 US cents to about 20 US dollars, and bitcoin's price swung a lot within days.",
       "The old way (cards, wallets) was cheaper and steadier for customers. The 'disruption' lost on plain cost.",
       "Source: Engadget, 6 Dec 2017. Lesson: a disruptive model must beat the old way on cost and ease, not only on ideas."),
    "Why do disruption claims fail?");
  H.cards(S, "Disruption fails when…", [["Old way is cheaper", "Fees win."],
    ["Too few join", "No network."], ["Rules not ready", "Law lags."]],
    nt("The old way is cheaper or easier: Steam's customers paid more with bitcoin than with a card.",
       "Too few parties join: a shared record with two users has little value (Lecture 7 returns to this).",
       "The rules are not ready: a new business model may need new laws or regulator approval (Unit IV).",
       "So test every 'this will disrupt' claim against these three before you believe it."),
    "Your turn.", { num: true, hot: 0 });
  const lab = H.cards(S, "Label any idea with three questions", [["Same players?", "Yes leans sustaining."],
    ["Same money flow?", "No leans disruptive."], ["Who loses a role?", "Someone: disruptive."]],
    nt("Class exercise, 3 minutes: take 'SKF mark sheets on a blockchain, checked by employers online'.",
       "Same players? The college, students and employers stay. Same money flow? Yes. Who loses a role? Partly the manual verification desk.",
       `So it is mostly sustaining, with a small disruptive edge, like MIT's digital diplomas. But note: ${SKF_SHEETS}`,
       "Ask two students to label 'land records (khatian) on blockchain' the same way."),
    null, { num: true, hot: 2 });
  caption(lab, SKF_SHEETS, 4.25);
  H.bridge(S, "Lecture 6: When is blockchain the answer?", "Today: what value. Next: six yes/no questions that say blockchain or a normal database.",
    nt("Today we saw where blockchain can add value, and that most real wins are sustaining.",
       "But many problems do not need a blockchain at all. A normal database is faster and cheaper.",
       "Next lecture we use a published test, Wüst and Gervais (2018), with six yes/no questions.",
       "Homework: think of one problem at home or college where several people write to one shared record."));
  H.threeThings(S, [["Sustain vs disrupt", "Better job, or new model."], ["Most wins sustain", "Same players, faster."],
    ["Test the hype", "Cost, joiners, rules."]],
    nt("1: sustaining makes today's job better for the same players; disruptive changes who earns, or how.",
       `2: most real value so far is sustaining, like banks settling $${D.adv_2025_bn} billion a day of short loans on a shared ledger.`,
       "3: a disruption claim must beat the old way on cost, get enough parties to join, and fit the rules.",
       "Ask a student to label the co-op's direct-sale idea and say why."));
  H.mcq(S, 1, "Banks now settle the same short loans faster on one shared ledger. This is mainly…",
    ["disruptive: a new business model", "a failure case", "a token sale (ICO)", "sustaining: same players, works better"], 3,
    nt("Answer: D. The same banks and the same loans, settled faster: sustaining.",
       "A is wrong: nobody lost a role and the business model did not change.",
       "B is wrong: the ledger is in daily use and growing.",
       "C is wrong: no tokens were sold to the public; ICOs (initial coin offerings) come in Unit III."));
  H.mcq(S, 2, "Which change is disruptive for the Ganga Jute Co-op?",
    ["faster paper slips", "scanning bills into PDFs", "selling direct to shops, proof attached", "a shared record of hand-overs"], 2,
    nt("Answer: C. The exporter becomes optional and money flows a new way: a new business model.",
       "A and B only speed up today's paperwork: sustaining.",
       "D is the sustaining use we coded: same four parties, one shared record.",
       "Remember the test: who loses a role?"));
  H.mcq(S, 3, "In Iansiti and Lakhani's 2×2, self-executing smart contracts sit in…",
    ["Single use", "Transformation", "Localization", "Substitution"], 1,
    nt("Answer: B. High novelty and high coordination: transformation.",
       "A, single use, is their bitcoin payments example: low novelty, few parties.",
       "C, localization, is a private ledger with few parties.",
       "D, substitution, is their gift-card example: familiar job, many parties."));
  H.readMore(S, [["Text book", BOOKS.kaushik + ", chapter on blockchain applications"],
    ["Business", BOOKS.furlonger + ", the blockchain spectrum"], ["Paper", IL]],
    `${IL}; Broadridge DLR press release, ${D.release} (nasdaq.com); Walmart case study, LF Decentralized Trust (lfdecentralizedtrust.org); Engadget, 6 Dec 2017 (Steam); IBBIC: FinTech Futures, 30 Jul 2021; Lok Sabha answer on IBDIC (eparlib.nic.in); MIT News, 17 Oct 2017; New America (Georgia); e-Estonia (health logs). ${COOP}.`,
    nt("Kaushik's text book has a chapter on applications of blockchain across sectors: read it with today's table beside you.",
       "Furlonger and Uzureau, both Gartner analysts, explain why most enterprise projects are 'blockchain-inspired' (Lecture 7).",
       "Iansiti and Lakhani's article is short and readable; the 2×2 is its main figure.",
       "Web sources were read on 19 December 2026; the Broadridge release and the Lok Sabha answer on 20 December 2026."));
});

// ======================================================================= Lecture 6
decks[6] = () => H.build("lecture-06-when-is-blockchain-the-answer", "Lecture 6: When is blockchain the answer?", () => {
  const S = "Lecture 6";
  const coop = L6.cases["Ganga Jute Co-op proof of origin"], A = coop.answers;
  const yn = (v) => (v ? "yes" : "no");
  H.titleSlide(S, "When is blockchain the answer?", 6,
    nt("Lecture 6 of Unit II. Today's question: when is blockchain the right answer, and when is a normal database better?",
       "We use a published six-question test by Wüst and Gervais (2018).",
       "Three cases: the college library register, a UPI payment, and the Ganga Jute Co-op.",
       "You will also get an offline web page to try the six questions yourself."));
  H.hook(S, "Should the library register go on a blockchain?", "1 clerk", "writes every book issue and return",
    [["One writer"], ["Everyone trusts"], ["Blockchain?", "hot"]],
    "Our college library has one register, kept by one clerk. Would a blockchain help?",
    nt("Picture the SKF library issue register. One clerk writes every issue and return.",
       "Students and teachers trust the clerk, and the principal can check the register any time.",
       "Ask the class: should this register go on a blockchain? Take a quick show of hands.",
       "By the end of the hour we will answer it with a test, not with a feeling."));
  H.trans(S, "From Lecture 5: value, now the test", "Last time (Lecture 5)", "Where blockchain adds value: sustain or disrupt.",
    "Today (Lecture 6)", "Six questions: blockchain or database?",
    nt("Last lecture we saw that blockchain can make a shared process faster (sustaining) or change the business model (disruptive).",
       "But value only comes if blockchain is the right tool in the first place.",
       "Today we learn a published test with six yes/no questions, and compare blockchain with a normal database.",
       "This is the heart of CO2: apply criteria to decide when blockchain is the right business answer."),
    "Why a test?");
  H.cards(S, "Why we need a test", [["Databases are faster", "And cheaper."],
    ["Many ideas fail it", "A database does."], ["Saves money and face", "Ask first."]],
    nt("A normal database is faster, cheaper and easier to fix than any blockchain. Blockchain must earn its place.",
       "Wüst and Gervais wrote their paper because many proposed uses of blockchain did not need one.",
       "Asking six questions costs ten minutes. Building the wrong system can cost crores (we see a real case today).",
       "Formal name: use-case criteria, or blockchain suitability assessment."),
    "The definition.", { num: true, hot: 0 });
  H.definition(S, "Definition: when blockchain fits",
    "Several writers, no trusted keeper, one shared record: then blockchain fits.",
    "Input", `Co-op: ${L6.coop_writers.length} kinds of writers`, "6 yes/no questions", "Output", "Consortium chain (public permissioned)",
    nt(`One input, one output. Input: the Ganga Jute Co-op problem, with ${L6.coop_writers.length} kinds of writers: ${L6.coop_writers.join(", ")}.`,
       "Method: the six questions of Wüst and Gervais, 'Do you need a Blockchain?', Crypto Valley Conference on Blockchain Technology, 2018.",
       `Output: a consortium chain, which Wüst and Gervais call a public permissioned blockchain: only invited parties write, but outsiders can check. ${CONSORTIUM}`,
       `${COOP}.`));
  H.outcomes(S, ["Apply the six questions", "To a real business problem."], ["Compare with a database", "Trust, control, audit, speed."], "2.3 and 2.4", "CO2");
  mapSlide(S, 1, nt("Lecture 6 of four in Unit II.", "Lecture 5 gave us the value. Today we ask: is blockchain the answer at all?",
    "Lecture 7: if yes, how to manage the project. Lecture 8: your own action plan.", "Today's six questions become box 4 of your action plan."),
    "First, four words.");
  H.cards(S, "Four words we need today", [["Writer", "Adds records."], ["Trusted third party", "One keeper all trust."],
    ["Permissioned", "Only invited writers."], ["Public check", "Outsiders can verify."]],
    nt("Writer: a person or firm that adds records. Readers only look.",
       "Trusted third party, TTP for short: one keeper everybody trusts and who is always online, like a bank, NPCI or a registrar.",
       "Permissioned blockchain: only invited, known parties may write. Permissionless: anyone may write, like Bitcoin. A public permissioned chain is the consortium chain of Lecture 2 that anyone can read.",
       "Public verifiability (public check): people outside the group can check the record."),
    "Case 1: library.", { num: true });
  H.picture(S, "2-06-flow-library.png", "Library register: store data yes, several writers no, so use a normal database",
    nt("The six questions run top to bottom. Each red exit means: stop, a normal database is enough.",
       "Library register. Q1: do we need to store data? Yes, the issue records. Q2: are there several writers? No, one clerk.",
       "So we stop at question 2: use a normal database. One writer has nobody to disagree with.",
       "Answer to the hook: no blockchain for the library."));
  H.picture(S, "2-06-flow-upi.png", "UPI payment: store data yes, several writers yes, an always-online trusted party exists, so use a database",
    nt("Case 2: Riya pays Arif ₹500 for fish at the Chinsurah market by UPI (our Unit I example).",
       "Q1 yes, records. Q2 yes, many banks write. Q3: can one always-online trusted party keep the record? Yes: the banks and NPCI (National Payments Corporation of India).",
       "So we stop at question 3: the trusted keepers run normal databases, and UPI is fast because of it.",
       "Lesson: a trusted middle party is not a problem to remove if everyone is happy with it."));
  H.picture(S, "2-06-flow-coop.png", "Jute co-op: yes, yes, no trusted party, writers known, not fully trusted, outsiders must verify: public permissioned blockchain",
    nt("Case 3, the Ganga Jute Co-op (example business). Q1 yes. Q2 yes: weavers, the co-op office, the exporter and shops write.",
       "Q3 no: no single party all of them trust; the shops abroad don't want to rely on the exporter's word.",
       "Q4 yes, all writers are known. Q5 no, they don't fully trust each other. Q6 yes, buyers abroad must check the record.",
       `Result: a public permissioned blockchain, which we call a consortium chain. ${CONSORTIUM}`));
  H.table(S, "Worked example: the co-op's six answers", [["Question", "Co-op", "Why (example business)"],
    ["Q1 Store data?", yn(A.state), "Who wove, checked, shipped each bag"], ["Q2 Several writers?", yn(A.writers), "Weavers, co-op, exporter, shops"],
    ["Q3 Trusted keeper?", yn(A.ttp), "Shops don't trust one party's word"], ["Q4 Writers known?", yn(A.known), "All are invited members"],
    ["Q5 All trust each other?", yn(A.trusted), "Prices and pay are disputed"], ["Q6 Public check?", yn(A.public), "Buyers abroad must verify"]],
    nt("The same walk as the picture, written as a table you can copy into your notebook.",
       "Note question 3. If the co-op and the shops both fully trusted the exporter, the answer would be 'use a database' kept by the exporter.",
       "Question 6 picks the type: outsiders must check, so public permissioned rather than private permissioned.",
       `Result: a consortium chain (${coop.result.toLowerCase()}). ${COOP}.`),
    "A quicker score sheet.", { colW: [2.6, 1.0, 5.4], rowH: 0.45, fs: 14 });
  H.picture(S, "2-06-criteria-score.png", `Criteria score: co-op ${L6.tot_coop} of ${L6.max}, library ${L6.tot_lib} of ${L6.max}`,
    nt("A quick score sheet built from the same paper: six criteria, each scored 0 (no), 1 (partly) or 2 (yes). Example numbers.",
       `The co-op scores ${L6.tot_coop} of ${L6.max}. The library scores ${L6.tot_lib}: it needs a shared record only a little and has one writer.`,
       `Rule of thumb (this course's own, not the paper's): ${L6.rule_hi} or more, look at blockchain; ${L6.rule_lo} or less, a database; in between, walk the six questions.`,
       "The flow is the real test. The score is a quick first look for a meeting."));
  H.codeSlide(S, "Python: the six questions as one function", L6.py,
    nt("Real output, captured by running this code. 1 means yes, 0 means no.",
       "The first if-line holds questions 1 to 3: no data, one writer, or a trusted keeper all lead to a normal database.",
       "Then question 4 (known writers?), question 5 (all trusted?) and question 6 (public check?).",
       "The output matches our three flow pictures. The web page on the next slide uses exactly the same rules."));
  H.picture(S, "2-06-interactive-preview.png", "The interactive page: six yes/no questions; the co-op's answers give a public permissioned blockchain, that is, a consortium chain",
    nt("Open 2-06-do-you-need-a-blockchain-interactive.html in any browser. It works offline, with no internet.",
       "Click Yes or No for each question. Questions that no longer matter fade out, and the answer box changes at once.",
       "Five example buttons load the library, UPI, the co-op, open digital cash and four banks sharing a private file.",
       "Then each pair enters their own idea and writes down the path, for example 'Q1 yes, Q2 no'."));
  H.table(S, "Blockchain vs a traditional distributed database", [["", "Distributed database", "Blockchain"],
    ["Trust", "Trust the owner", "Trust the shared rules"], ["Control (decentralisation)", "One owner decides", "Shared among writers"],
    ["Audit", "Owner's logs", "Tamper-evident history"], ["Speed", "Very fast", "Slower"],
    ["Cost", "Lower", "Higher (copies, consensus)"], ["Privacy", "Easy to hide", "Harder: copies everywhere"]],
    nt("A traditional distributed database also keeps copies on many computers, but one owner controls it and can change any record.",
       "Trust and control: in a database you trust the owner; in a blockchain you trust shared rules and many copies (decentralisation).",
       "Auditability: a blockchain keeps a tamper-evident history, so any change shows. A database keeps logs that its owner controls.",
       "Speed, cost and privacy usually favour the database. That is the price of having no single trusted keeper."),
    "How big is the speed gap?", { colW: [2.8, 3.1, 3.1], rowH: 0.45, fs: 15 });
  H.table(S, "The price of no keeper: speed", [["", "Permissionless", "Permissioned", "Central database"],
    ["Throughput (work per second)", "Low", "High", "Very high"], ["Latency (wait per record)", "Slow", "Medium", "Fast"],
    ["Untrusted writers", "Many", "Few", "None"], ["Centrally managed", "No", "Yes", "Yes"]],
    nt("From Table I of Wüst and Gervais (2018), in plain words.",
       "Throughput is how many records the system can take each second. Latency is how long one record waits before it is final.",
       "An open (permissionless) blockchain is the slowest because strangers must agree. A central database is the fastest.",
       "The co-op does not need speed: a few hundred bags a month. So the slower blockchain is fine for it."),
    "A costly real case.", { colW: [3.0, 2.0, 2.0, 2.0], rowH: 0.55, fs: 15 });
  H.bigStat(S, "Failure case: a stock exchange's write-off", "A$245–255m", "written off by ASX, Australia's stock exchange, Nov 2022",
    "ASX stopped its blockchain-based settlement system after an outside review.",
    nt("A real, sourced case. ASX, the Australian stock exchange, planned to replace CHESS, its clearing and settlement system, with a blockchain-based one.",
       "In November 2022, after an independent review by Accenture, ASX stopped the project and wrote off 245 to 255 million Australian dollars before tax.",
       "Source: iTnews, 17 November 2022. The review raised many issues; we only ask what our six questions would have asked.",
       "Question 3: ASX was already the one trusted, always-online keeper of the market. Worth asking before building."),
    "What can we learn?");
  H.cards(S, "What the ASX case teaches", [["Ask Q3 honestly", "A trusted keeper existed."], ["Big bang is risky", "Lecture 7: pilot first."],
    ["Stop early", "Reviews save money."]],
    nt("Question 3 is the one people skip: is there already an always-online party that everyone trusts? For a stock exchange, the exchange itself.",
       "The project tried to replace the whole core system at once. Lecture 7 says: start small, measure, then grow.",
       "Stopping after an honest review is better than finishing the wrong system.",
       "This is our reading of the public facts, not the exchange's own statement of reasons."),
    "One more limit.", { num: true, hot: 0 });
  H.cards(S, "A blockchain can't check the truth", [["It proves no change", "Nobody edited it."], ["Not that it was true", "Garbage in, kept."],
    ["So check at entry", "Who types, and how?"]],
    nt("Even where blockchain fits, it only proves that a record has not been changed since it was written.",
       "If someone types 'woven in Hooghly' for a bag made elsewhere, the blockchain keeps that lie safely forever.",
       "So the co-op must check data where it enters: the co-op office checks each bag before the record is written.",
       "Unit I called this 'garbage in' among the integration challenges; here it is a limit of the use case."),
    null, { num: true, hot: 1 });
  H.bridge(S, "Lecture 7: Action principles for business value", "Today: is it the answer? Next: how to run the project so it creates value.",
    nt("Today we tested three cases: the library (database), UPI (database) and the co-op (a consortium chain).",
       "In the next lecture the co-op has said yes. How should it start, who should join, and how will it know it worked?",
       "We build six action principles and apply them to the co-op's first pilot.",
       "Homework: run the interactive page on one idea of your own and write down the path."));
  H.threeThings(S, [["Six questions", "Store, writers, keeper, known, trust, public."], ["Database often wins", "Faster, cheaper, simpler."],
    ["Fit ≠ truth", "Check data at entry."]],
    nt("1: Wüst and Gervais's six questions decide between a normal database and three kinds of blockchain.",
       "2: one writer or a trusted always-online keeper means a database, which is faster and cheaper.",
       "3: even when blockchain fits, it only proves records weren't changed, not that they were true.",
       "Ask a student to walk the co-op through the six questions from memory."));
  H.mcq(S, 1, "One clerk alone writes the library register. The six questions say…",
    ["permissionless blockchain", "use a normal database", "private permissioned blockchain", "public permissioned blockchain"], 1,
    nt("Answer: B. Question 2: only one writer, so a normal database is enough.",
       "A needs unknown writers; C and D need several known writers who don't fully trust each other.",
       "With one writer nobody can disagree, so a shared tamper-evident record adds nothing.",
       "Common mistake: thinking 'important data' alone means blockchain."));
  H.mcq(S, 2, "Unknown people anywhere may write records, with no trusted keeper. The flow points to…",
    ["a permissionless blockchain", "a normal database", "a private permissioned chain", "a trusted third party"], 0,
    nt("Answer: A. Question 4: writers are not known, so an open, permissionless blockchain like Bitcoin.",
       "B is wrong: several untrusted writers and no keeper rule out a database.",
       "C is wrong: permissioned chains need known, invited writers.",
       "D is wrong: the question says there is no trusted keeper."));
  H.mcq(S, 3, "Compared with a central database, a permissioned blockchain is usually…",
    ["faster and cheaper", "exactly the same", "slower, but needs no single trusted keeper", "controlled by one owner"], 2,
    nt("Answer: C. It is slower (Wüst and Gervais: medium latency vs fast) but shares control among writers.",
       "A is the database's advantage, not the blockchain's.",
       "B is wrong: Table I shows clear differences in speed and control.",
       "D describes the database: one owner decides."));
  H.readMore(S, [["Paper", DATA.wust], ["Text book", BOOKS.kaushik + ", chapter on blockchain vs databases"],
    ["Business", BOOKS.furlonger + ", chapter on judging use cases"]],
    `Wüst & Gervais (eprint.iacr.org/2017/375); ASX: iTnews, 17 Nov 2022; interactive page 2-06-do-you-need-a-blockchain-interactive.html. ${COOP}.`,
    nt("Read Wüst and Gervais first: it is ten pages and the flowchart is Figure 1, the comparison table is Table I.",
       "Kaushik's text book compares blockchain with traditional databases in plain language.",
       "Furlonger and Uzureau give a manager's view of which use cases are worth it.",
       "Every web source here was read on 19 December 2026."));
});

// ======================================================================= Lecture 7
decks[7] = () => H.build("lecture-07-action-principles", "Lecture 7: Action principles for business value", () => {
  const S = "Lecture 7";
  const P = L7.principles, pl = L7.pilot;
  H.titleSlide(S, "Action principles: managing blockchain for value", 7,
    nt("Lecture 7 of Unit II. The co-op has passed the six questions. Now: how do we run the project so it pays?",
       "Today we build six action principles from Furlonger and Uzureau (2019) and the frameworks of this course.",
       "We apply all six to the Ganga Jute Co-op's first pilot, with example numbers.",
       "One real failure case shows what happens when the principles are missed."));
  H.hook(S, "Before 10,000 bulbs, the decorator tests one string", "1 string", "lit and checked before the pandal",
    [["test small"], ["fix early"], ["then scale"]],
    "Puja light decorators test one string first. Blockchain projects need the same habit.",
    nt("Every Durga Puja, the light decorators of Chandannagar build huge light displays.",
       "They do not hang 10,000 bulbs and then switch on. They test one string, fix the faults, then repeat it.",
       "Today's principles are the same habit for a business project: small test, measure, fix, then grow.",
       "Ask: what goes wrong if you skip the test string?"));
  H.trans(S, "From Lecture 6: yes, now how?", "Last time (Lecture 6)", "Six questions: the co-op needs a blockchain.",
    "Today (Lecture 7)", "Six principles: how to run it well.",
    nt("Last lecture the co-op walked the six questions of Wüst and Gervais and got a consortium chain (their term: public permissioned blockchain).",
       "A 'yes' only says the tool fits. It does not say the project will create value.",
       "Many projects that pass the test still fail: partners leave, costs grow, nobody measures anything.",
       "Today we learn six principles to manage the project for business value."),
    "Why principles?");
  H.cards(S, "Why we need action principles", [["Pilots stall", "Few reach full use."],
    ["Partners decide", "Not the code."], ["Show rupees", "Value needs a number."]],
    nt("Many blockchain pilots never grew into everyday systems. A good idea is not enough.",
       "A shared record is only as useful as the partners who write to it. People and agreements matter more than code.",
       "Managers fund what they can measure. 'More trust' is not a number; 'answer time from 120 hours to 15 minutes' is.",
       "The session plan asks us to state the principles (ILO 2.5) and apply them to a sample scenario (ILO 2.6)."),
    "The definition.", { num: true, hot: 0 });
  H.definition(S, "Definition: action principle",
    "A rule of thumb that keeps a blockchain project paying.",
    "Input", "Co-op: 'we need blockchain!'", "6 principles", "Output", "An 8-week pilot, one target",
    nt("One input, one output. Input: the co-op's excited idea, 'we need blockchain!'.",
       "Method: the six action principles, used in order.",
       `Output: a small pilot: ${pl.weavers} weavers, ${pl.bags} bags, ${pl.shops} shops, ${pl.weeks} weeks, and one number it must beat.`,
       `${COOP}.`));
  H.outcomes(S, ["State the action principles", "Six, in order of use."], ["Apply them to a scenario", "The jute co-op's pilot."], "2.5 and 2.6", "CO2");
  mapSlide(S, 2, nt("Lecture 7 of four in Unit II.", "Lecture 5: the value. Lecture 6: is blockchain the answer?",
    "Today we learn how to manage the project for value. Lecture 8: your own action plan.", "Today's principles become boxes 5 to 8 of your action plan."),
    "The six principles on one picture.");
  H.picture(S, "2-07-action-principles.png", "Six action principles as a staircase: problem, criteria, partners, governance, pilot and measure, scale and rules",
    nt("Six principles, drawn as a staircase: each step stands on the one before it.",
       "These are built from Furlonger and Uzureau, The Real Business of Blockchain (2019), and from Lectures 4 to 6 of this course.",
       "The session plan names no fixed list, so this list is our course's own summary.",
       "Read them left to right. Skipping a step makes every later step wobble."));
  H.cards(S, "Principles 1 to 3: before any code", [[P[0][0], "Pain, not tech."], [P[1][0], "Lecture 6 test."], [P[2][0], "Else it's a database."]],
    nt("1. Start from the business problem: 'shops abroad can't check origin or fair pay', not 'we want blockchain'.",
       "2. Check the criteria: walk the six questions of Lecture 6. If a database is enough, stop here and save money.",
       "3. Bring partners in early: a ledger only one party writes is just a database. The exporter and shops must agree to write.",
       "For the co-op: problem named, test passed, exporter and two shops invited."),
    null, { num: true, hot: 0 });
  H.cards(S, "Principles 4 to 6: run it and grow it", [[P[3][0], "Who rules, pays, fixes."], [P[4][0], "Before/after numbers."], [P[5][0], "Volume, law, exit."]],
    nt("4. Decide governance early (who makes the rules): who decides, who pays, who may join, who fixes a wrong entry.",
       "5. Start small and measure: a short pilot with a 'before' number and an 'after' number.",
       "6. Plan for scale and rules: what happens at 40 weavers, export law, data law, and how a partner can leave.",
       "Governance is the step most often left 'for later', and later it causes fights."),
    "Which kind?", { num: true });
  H.picture(S, "2-07-spectrum.png", "Furlonger and Uzureau: blockchain-inspired uses three of five elements; complete uses all five; enhanced adds AI and IoT",
    nt("Furlonger and Uzureau (Gartner analysts) list five elements: distribution, encryption, immutability, tokenization and decentralization.",
       "Blockchain-inspired uses only the first three: shared, encrypted, unchangeable records, mostly with one firm in charge.",
       "Blockchain-complete uses all five, including tokens (digital units of value, Unit III) and smart contracts. Enhanced adds AI, IoT (sensors) and digital identity.",
       "The co-op's pilot is blockchain-inspired. That is a fine, honest first step."));
  H.table(S, "Principle 4 for the co-op: who decides what", [["Question", "Co-op's answer (example)"],
    ["Who sets the rules?", "A board: co-op, exporter, one shop"], ["Who pays?", "Co-op and exporter share the cost"],
    ["Who may join?", "Invited weavers and buyers only"], ["Who fixes a wrong entry?", "Co-op office adds a correction"],
    ["How does a partner leave?", "Keeps a copy; 30 days' notice"]],
    nt("Governance means who makes the rules of the shared record, written down before the pilot starts.",
       "A wrong entry is never erased on a blockchain; the co-op office adds a correction record that points to it.",
       "Leaving must be planned too: a partner keeps its copy of the history and gives notice.",
       `All answers are example answers. ${COOP}.`),
    "Principle 5: the pilot in numbers.", { colW: [3.6, 5.4], rowH: 0.5 });
  H.mathRows(S, "Worked example: the co-op's pilot", [
    ["size", `${pl.weavers} weavers, ${pl.exporter} exporter, ${pl.shops} shops`],
    ["scope", `${pl.bags} bags in ${pl.weeks} weeks`],
    ["number to beat", `answer time ${L7.trace_before_h} h → ${L7.trace_after_h} h`],
    ["money", `cost ${rs(L7.pilot_cost)}, gain ${rs(L7.monthly_gain)}/month`, 20, true]],
    nt(`Example numbers. The pilot uses ${pl.weavers} of the 40 weavers, the exporter and ${pl.shops} shops, for ${pl.bags} bags over ${pl.weeks} weeks.`,
       `The number to beat: today a shop waits ${L7.trace_before_h} hours (5 days) for an origin answer. Target: ${L7.trace_after_h} hours, that is 15 minutes.`,
       `Cost of set-up and running: ${rs(L7.pilot_cost)}. Expected gain: ${rs(L7.monthly_gain)} a month, from fewer calls and a better price for proven bags.`,
       "Ask: in which month does the gain cover the cost? Students work it out before the next slide."),
    "When is the money back?");
  H.picture(S, "2-07-pilot-payback.png", `Money saved grows ${rs(L7.monthly_gain)} a month and crosses the ${rs(L7.pilot_cost)} cost in month ${L7.payback_months}`,
    nt(`The navy line adds ${rs(L7.monthly_gain)} each month. The red dashed line is the pilot cost, ${rs(L7.pilot_cost)}.`,
       `They meet in month ${L7.payback_months}: ${L7.payback_months} × ${L7.monthly_gain.toLocaleString("en-IN")} = ${(L7.payback_months * L7.monthly_gain).toLocaleString("en-IN")}. This is the payback period (months to get the money back).`,
       "If the gain were only half, payback would take twice as long. That is why we measure, not guess.",
       "Example numbers for the example business."));
  H.codeSlide(S, "Python: when does the pilot pay back?", L7.py,
    nt("Real output, captured by running this code. A small business calculator; plain arithmetic, no libraries.",
       "The loop adds one month of gain at a time until the savings reach the pilot cost.",
       `It prints month ${L7.payback_months}, the same answer as the picture.`,
       "Students change monthly_gain to 10000 and re-run: payback moves to month 12."));
  H.bigStat(S, "Failure case: a bank platform shuts down", "12 banks", "banks set up we.trade in 2017; closing by June 2022",
    "A bank-owned trade-finance blockchain could not survive.",
    nt("we.trade was a blockchain platform (built on Hyperledger) that 12 European banks set up in 2017 to digitise trade paperwork such as letters of credit for small firms.",
       "It launched commercially in 2019. In June 2022 it was reported to be shutting down, with a liquidator proposed.",
       "Source: FinTech Futures, 13 June 2022. Strong owners and working technology were not enough.",
       "Ask: which of our six principles might help explain it? Next slide gives our reading."),
    "Our reading.");
  H.cards(S, "What we.trade teaches managers", [["Owners aren't users", "Daily use matters."], ["A platform needs income", "Who pays monthly?"],
    ["Measure value early", "Prove, then grow."]],
    nt("This is our reading of public reports, not the company's own statement of reasons.",
       "Owners are not users: banks owned it, but enough small firms had to use it every day (principle 3, partners).",
       "A shared platform needs its own way to earn money (principle 4, governance: who pays).",
       "Measure value early and grow only what works (principle 5)."),
    "Apply all six.", { num: true, hot: 1 });
  H.table(S, "Applying the six principles to the co-op", [["Principle", "Co-op action (example)"],
    ["1 Problem", "Shops can't check origin or fair pay"], ["2 Criteria", "Six questions: consortium chain"],
    ["3 Partners", "Exporter + 2 shops sign up first"], ["4 Governance", "A 3-member board writes the rules"],
    ["5 Pilot", `${pl.weavers} weavers, ${pl.bags} bags, ${pl.weeks} weeks; beat ${L7.trace_before_h} h`], ["6 Scale, rules", "Then 40 weavers; check export rules"]],
    nt("This is ILO 2.6: the principles applied to a sample scenario.",
       "Read each row aloud: one principle, one concrete action for the co-op.",
       `Notice row 5: a number to beat (${L7.trace_before_h} hours) and a size small enough to fail cheaply.`,
       `${COOP}.`),
    "Warning signs.", { colW: [2.4, 6.6], rowH: 0.45, fs: 15 });
  H.cards(S, "Three warning signs in any plan", [["No business owner", "Only the IT team cares."], ["One writer only", "That's a database."],
    ["No number to beat", "Value can't be shown."]],
    nt("No business owner: if only the IT team wants it, nobody will change how work is done.",
       "One writer only: Lecture 6, question 2. A database is cheaper.",
       "No number to beat: without a before-and-after number, nobody can say the pilot worked.",
       "Use these three as a quick check on any plan, including your own next lecture."),
    null, { num: true, hot: 0 });
  H.bridge(S, "Lecture 8: Your action plan (workshop)", "Today: six principles. Next: you write a one-page plan for a business you choose.",
    nt("Today we put six principles in order, applied them to the co-op's pilot and read the we.trade lesson.",
       "Next lecture is a workshop. You pick a business, fill an eight-box action plan in pairs and get feedback in class.",
       "Bring one business idea: a shop, a college office, a farmer group, a Puja committee.",
       "Homework: write one line for box 1, the business problem, in your notebook."));
  H.threeThings(S, [["Problem first", "Not 'we want blockchain'."], ["Partners and rules", "Decide them early."],
    ["Pilot with a number", `Payback: month ${L7.payback_months}.`]],
    nt("1: start from the business problem, then check the criteria.",
       "2: bring partners in early and agree governance before the pilot: who decides, pays, joins, fixes.",
       `3: start small and measure: the co-op's pilot has a number to beat and pays back in month ${L7.payback_months} (example numbers).`,
       "Ask a student to say the six principles in order without the slide."));
  H.mcq(S, 1, "Under the action principles, the co-op's very first step should be to…",
    ["buy tokens", "build it for all 40 weavers", "name the business problem", "pick a blockchain platform"], 2,
    nt("Answer: C. Principle 1: start from the business problem, not the technology.",
       "A: tokens are a blockchain-complete feature; not needed for a first pilot.",
       "B breaks principle 5: start small.",
       "D puts technology before the problem and the criteria."));
  H.mcq(S, 2, `A pilot costs ${rs(L7.pilot_cost)} and gains ${rs(L7.monthly_gain)} a month. It pays back in…`,
    ["month 6", "month 10", "month 12", `month ${L7.payback_months}`], 3,
    nt(`Answer: D. ${L7.monthly_gain.toLocaleString("en-IN")} × ${L7.payback_months} = ${(L7.monthly_gain * L7.payback_months).toLocaleString("en-IN")}, the pilot cost.`,
       "A: six months give only 90,000.",
       "B and C are later than needed: the cost is covered in month 8.",
       "Common mistake: dividing the wrong way round (15,000 ÷ 1,20,000)."));
  H.mcq(S, 3, "A pilot with distribution, encryption and immutability, but no tokens, is…",
    ["blockchain-inspired", "enhanced blockchain", "blockchain-complete", "not blockchain-related"], 0,
    nt("Answer: A. Furlonger and Uzureau: the first three elements only means blockchain-inspired.",
       "B, enhanced, adds AI, IoT and identity on top of all five elements.",
       "C, complete, needs all five, including tokenization and decentralization.",
       "D is wrong: it uses three of the five elements."));
  H.readMore(S, [["Business", BOOKS.furlonger + ", chapters on the blockchain spectrum"], ["Text book", BOOKS.kaushik + ", chapter on blockchain in business"],
    ["Paper", DATA.wust]],
    `Furlonger & Uzureau (2019), summary read at blog.irvingwb.com (Oct 2020); we.trade: FinTech Futures, 13 Jun 2022. The six principles are this course's summary. ${COOP}.`,
    nt("Furlonger and Uzureau is the main reading for today: the five elements and the spectrum, with many business cases.",
       "Kaushik's text book chapter on business uses gives more examples to test with the principles.",
       "Wüst and Gervais is principle 2 in full.",
       "Every web source here was read on 19 December 2026."));
});

// ======================================================================= Lecture 8
decks[8] = () => H.build("lecture-08-your-action-plan", "Lecture 8: Creating an action plan for your business", () => {
  const S = "Lecture 8";
  const F = L8.fields, PC = L8.plan_coop;
  H.titleSlide(S, "Your action plan: a one-page first draft", 8,
    nt("Lecture 8, the last lecture of Unit II. This is a workshop: you will write most of today's material yourself.",
       "Each pair drafts a one-page action plan for a business they choose, using eight boxes.",
       "The Ganga Jute Co-op's plan is the worked example. Then faculty input on three plans, and the Unit II wrap-up.",
       "Bring a pen; the blank template is on slide 9."));
  H.hook(S, "A sweet shop asks: should orders go on blockchain?", "1 page", "is enough for a first action plan",
    [["8 boxes"], ["20 minutes"], ["your own idea", "hot"]],
    "Before spending a rupee, write the plan on one page. Gaps show at once.",
    nt("Imagine the owner of a sweet shop in Chinsurah who heard 'blockchain' on the news and asks you for advice.",
       "You don't start with code. You start with one page: the problem, who writes, who reads, why not a database, and so on.",
       "Today everyone writes such a page in pairs.",
       "We will even run the sweet shop's page through a small Python check."));
  H.trans(S, "From Lecture 7: principles, now your plan", "Last time (Lecture 7)", "Six principles, applied to the co-op.",
    "Today (Lecture 8)", "Your own plan, on one page.",
    nt("Last lecture we learned six action principles, from 'start from the problem' to 'plan for scale and rules'.",
       "We applied them to the Ganga Jute Co-op's pilot with example numbers.",
       "Today you apply the same ideas to a business you choose. The eight boxes collect Lectures 5 to 7.",
       "This is ILO 2.7: draft initial thoughts of an action plan."),
    "Why now?");
  H.cards(S, "Why a workshop now", [["Writing shows gaps", "Empty boxes show."], ["Feedback is cheap now", "Later costs money."],
    ["Unit V builds on it", "Your final prototype."]],
    nt("A plan in your head always feels complete. On paper, an empty box shows exactly what you have not thought about.",
       "Changing a plan costs nothing today; changing a half-built system costs real money.",
       "In Lecture 19 you design a paper prototype; today's draft is its first version.",
       "The session plan calls this 'initial thoughts and faculty input'."),
    "The definition.", { num: true, hot: 0 });
  H.definition(S, "Definition: an action plan",
    "Action plan: one page saying the problem, writers, pilot, partners, value and risks.",
    "Input", "Idea: 'jute bags on blockchain'", "8 boxes", "Output", "One page to review",
    nt("One input, one output. Input: a vague idea, 'let's put jute bags on blockchain'.",
       "Method: fill eight boxes, one line each.",
       "Output: a one-page plan that a teacher, a partner or a bank manager can read in two minutes and question.",
       "Formal names: action plan, project charter, or initial business case."));
  H.outcomes(S, ["Draft an action plan", "Eight boxes, one line each."], ["Summarise Unit II", "Value, criteria, principles, plan."], "2.7 and 2.8", "CO2");
  mapSlide(S, 3, nt("Lecture 8, the last of Unit II.", "Lectures 5, 6 and 7 each fill some boxes of today's plan.",
    "Lecture 5 gives the problem and value; Lecture 6 gives box 4; Lecture 7 gives boxes 5 to 8.", "After today: Unit III, radical business innovation."),
    "How we use the hour.");
  H.picture(S, "2-08-workshop-timeline.png", "Workshop plan: recap 5 minutes, example 10, drafting 20, faculty input 15, wrap-up 10",
    nt("The hour in five parts. Recap of Unit II: 5 minutes. The co-op's example plan: 10 minutes.",
       "Drafting in pairs: 20 minutes, the biggest block, in red. This part is yours.",
       "Faculty input: 15 minutes. Three pairs read their plan aloud and we improve it together.",
       "Wrap-up: 10 minutes, Unit II in one picture and what to revise."));
  H.picture(S, "2-08-plan-blank.png", "The blank action plan: eight boxes from problem to risks",
    nt("This is the template. Eight boxes, one line each. Copy it into your notebook or use the printed sheet.",
       "Boxes 1 to 3: the problem, who writes, who reads. Box 4: why not a normal database (Lecture 6).",
       "Boxes 5 to 8: the pilot, partners, how value is measured, and the risks (Lecture 7).",
       "Box 4 is in red because most first drafts leave it empty or write 'blockchain is secure'."));
  H.table(S, "Each box answers one question", [["Box", "Ask yourself"],
    ["1 Problem", "What pain, for whom, in numbers?"], ["2 Who writes", "Which parties add records?"],
    ["3 Who reads", "Who checks them?"], ["4 Why not a database", "Which of the six questions say no?"],
    ["5 Pilot", "How small, how long?"], ["6 Partners", "Who must say yes first?"],
    ["7 Value measure", "Which number must improve?"], ["8 Risks", "What could go wrong?"]],
    nt("Each box has one guiding question. Answer it in one line.",
       "Box 1 wants a number if possible: '5 days to answer', not 'it is slow'.",
       "Box 4 must quote the six questions: several writers, no trusted keeper, outsiders verify.",
       "Box 7 is the number to beat; box 8 lists at least two risks."),
    null, { colW: [3.0, 6.0], rowH: 0.42, fs: 15 });
  H.picture(S, "2-08-plan-coop.png", "The co-op's action plan filled in, one line per box",
    nt("The worked example: the Ganga Jute Co-op's plan, one line per box. Example business.",
       "Box 4 quotes Lecture 6: no single party that all trust, and outsiders must verify.",
       `Box 5 is the pilot from Lecture 7: ${L7.pilot.weavers} weavers, ${L7.pilot.bags} bags, ${L7.pilot.shops} shops, ${L7.pilot.weeks} weeks. Box 7: answer time ${L7.trace_before_h} hours to ${L7.trace_after_h} hours.`,
       "Box 8 names the 'garbage in' risk from Lecture 6 and partners dropping out, the we.trade lesson."));
  H.cards(S, "Box 4 is the real test", [["Several writers?", "Lecture 6, Q2."], ["No trusted keeper?", "Lecture 6, Q3."],
    ["Outsiders verify?", "Lecture 6, Q6."]],
    nt("Box 4, 'why not a database', is where a plan lives or dies.",
       "A good box 4 names the questions: several writers (Q2), no always-online trusted keeper (Q3), outsiders must verify (Q6).",
       "A weak box 4 says 'blockchain is secure' or 'it is modern'. Those are not reasons.",
       "If you cannot fill box 4, the honest plan is a normal database. That is a good result too."),
    "A quick check in Python.", { num: true, hot: 0 });
  H.codeSlide(S, "Python: check a draft plan for gaps", L8.py,
    nt("Real output, captured by running this code. A small checklist program, plain Python, no libraries.",
       "It counts which of the eight boxes are filled in the sweet shop's draft: 4 of 8.",
       "It also spots 'Who writes: only the shop owner' and warns: one writer means a normal database (Lecture 6, question 2).",
       "Use the same check on your own draft: count the empty boxes before faculty input."));
  H.cards(S, "Faculty input: what I look for", [["A real problem", "With a number."], ["Named writers", "At least two parties."],
    ["A small pilot", "Weeks, not years."]],
    nt("During faculty input, three pairs read their plan. The class listens for these three things.",
       "A real problem with a number: 'orders lost: 3 a week', not 'better trust'.",
       "Named writers: at least two parties who would each add records; else it is a database.",
       "A pilot small enough to fail cheaply: weeks and a few people, not the whole business at once."),
    "Weak and strong answers.", { num: true, hot: 0 });
  H.table(S, "Weak vs strong answers in the boxes", [["Box", "Weak", "Strong"],
    ["1 Problem", "Trust is low", "Shops wait 5 days for proof"], ["4 Why not a database", "Blockchain is secure", "No keeper all trust; buyers verify"],
    ["5 Pilot", "All 40 weavers at once", "5 weavers, 8 weeks"], ["7 Value measure", "Customers happier", "Answer time 120 h → 0.25 h"]],
    nt("Left column: answers that sound fine but cannot be tested. Right column: answers you can check.",
       "Every strong answer has a party, a number or one of the six questions in it.",
       "Use this table to improve your own draft before you hand it in.",
       "The strong answers are taken from the co-op's plan (example business)."),
    "Plans that failed in real life.", { colW: [2.6, 2.8, 3.6], rowH: 0.55, fs: 15 });
  H.table(S, "Failure cases: which box was weak?", [["Real case", "What happened", "Weak box (our reading)"],
    ["Steam, bitcoin payments", "Stopped, Dec 2017: fees, price swings", "7 Value measure"],
    ["ASX, CHESS replacement", "Stopped, Nov 2022: A$245–255m written off", "4 Why not a database; 5 Pilot"],
    ["we.trade, 12 banks", "Shutting down, June 2022", "6 Partners; who pays"]],
    nt("Three real cases from this unit, now seen through the eight boxes.",
       "Steam (Lecture 5): the value for buyers fell as fees rose from about 20 cents to 20 dollars.",
       "ASX and we.trade we met in Lectures 6 and 7. Ask the class which box each one left weak.",
       "The 'weak box' column is our reading of public reports, not the firms' own statements."),
    "Unit II on one line.", { colW: [2.6, 3.6, 2.8], rowH: 0.6, fs: 14 });
  H.picture(S, "2-08-unit2-summary.png", "Unit II in one line: disrupt or sustain, is it the answer, action principles, action plan, with the co-op's answer at each step",
    nt("ILO 2.8: Unit II in one picture. Lecture 5: sustain or disrupt? The co-op starts with sustaining value, faster proof.",
       "Lecture 6: is blockchain the answer? For the co-op, yes: a consortium chain (public permissioned).",
       "Lecture 7: action principles. A pilot of 5 weavers for 8 weeks. Lecture 8: a one-page plan with eight boxes.",
       "The class test on Units I and II comes after this lecture, on the date given in class."));
  H.cards(S, "Revise Units I and II with three questions", [["Why is it honest?", "Unit I: hashes, consensus."],
    ["When does it fit?", "Lectures 5, 6."], ["How to run it?", "Lectures 7, 8."]],
    nt("Use these three questions to revise the first two units.",
       "Unit I: how blocks are linked by hashes, how consensus works, the design principles and the integration framework.",
       "Lectures 5 and 6: sustaining vs disruptive, the five sectors, the six questions, blockchain vs database.",
       "Lectures 7 and 8: the six principles, governance, the pilot and payback, the eight-box plan."),
    null, { num: true, hot: 1 });
  H.bridge(S, "Lecture 9: Services, platforms and new business models", "Unit III begins: how blockchain platforms create new kinds of business, beyond faster records.",
    nt("Unit II asked how blockchain fits a traditional business. Unit III asks how it builds radically new ones.",
       "Lecture 9: blockchain services, platforms and infrastructures, and when they beat conventional business models.",
       "The co-op returns: could it become a platform that other co-ops join?",
       "Homework: finish your eight-box plan and keep it. Lecture 19 turns it into a paper prototype."));
  H.threeThings(S, [["One page, 8 boxes", "Problem to risks."], ["Box 4 decides", "Name the six questions."],
    ["A number to beat", "Value must be measured."]],
    nt("1: an action plan fits on one page: problem, who writes, who reads, why not a database, pilot, partners, value measure, risks.",
       "2: box 4 is the real test; quote the six questions or choose a database.",
       "3: every plan needs a number to beat, like the co-op's 120 hours to 15 minutes.",
       "Ask each pair to read their box 4 aloud in one sentence."));
  H.mcq(S, 1, "In the action plan, box 4 'Why not a database' checks…",
    ["the Lecture 6 criteria", "the pilot's cost", "the partners' names", "the list of risks"], 0,
    nt("Answer: A. Box 4 must quote the six questions of Lecture 6.",
       "B belongs to the pilot and value boxes (5 and 7).",
       "C is box 6, partners.",
       "D is box 8, risks."));
  H.mcq(S, 2, "A sweet shop plan says 'Who writes: only the owner'. Best advice?",
    ["use a permissionless chain", "use a normal database", "add tokens", "skip the pilot"], 1,
    nt("Answer: B. One writer: question 2 of Lecture 6 says a normal database is enough.",
       "A is for unknown writers, not one known owner.",
       "C adds complexity without solving the one-writer issue.",
       "D breaks principle 5: always pilot small first."));
  H.mcq(S, 3, "Which value measure is best for the co-op's plan?",
    ["'customers will be happier'", "'we use blockchain'", "'more trust'", `'answer time ${L7.trace_before_h} h → ${L7.trace_after_h} h'`], 3,
    nt("Answer: D. It is a number with a before and an after, so the pilot can be judged.",
       "A and C are wishes; nobody can check them at the end of the pilot.",
       "B describes the tool, not the value.",
       "Rule: a value measure is a number that must improve."));
  H.readMore(S, [["Business", BOOKS.furlonger + ", chapters on building a strategy"], ["Text book", BOOKS.kaushik + ", chapter on blockchain applications"],
    ["Paper", DATA.wust]],
    `Steam: Engadget, 6 Dec 2017; ASX: iTnews, 17 Nov 2022; we.trade: FinTech Futures, 13 Jun 2022. The eight-box template is this course's own. ${COOP}.`,
    nt("Furlonger and Uzureau end with advice on building a blockchain strategy: read it next to your plan.",
       "Kaushik's application chapter gives more business ideas to test with the eight boxes.",
       "Wüst and Gervais is the source of box 4.",
       "Every web source here was read on 19 December 2026."));
});

module.exports = { decks };
if (require.main === module) {
  (async () => {
    const want = process.argv.slice(2).map(Number);
    const all = {};
    for (const k of Object.keys(decks)) if (!want.length || want.includes(Number(k))) all[k] = await decks[k]();
    console.log(JSON.stringify(all));
  })().catch((e) => { console.error(e); process.exit(1); });
}
