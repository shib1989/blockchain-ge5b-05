// make_slides.js — Blockchain (GE 5B-05) · Unit III "Blockchain and radical business innovation" · Lectures 9–12.
// One deck per lecture. Every number comes from u3_numbers.json (u3_numbers.py); every picture from make_u3_figs.py
// and the escrow animation (make_escrow_animation.py).
// Run: python3 u3_numbers.py && python3 make_u3_figs.py && NODE_PATH=/tmp/pg/node_modules node make_slides.js [9 10 11 12]
//      then python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
const path = require("path");
const B = require("/mnt/project-files/course-materials/blockchain/shared/bc_base.js");
const UNIT = path.resolve(__dirname, "../..");
const N = require("./u3_numbers.json");
const H = B.init({ unit: "III", unitTitle: "Blockchain and radical business innovation", unitDir: UNIT,
  steps: [["9", "Platforms & models"], ["10", "Tokens & ICOs"], ["11", "Smart contracts"], ["12", "Synthesis"]] });
const { nt } = H;
const { BOOKS, DATA } = B;
const L9 = N.L9, L10 = N.L10, L11 = N.L11, L12 = N.L12;
const MAP = "Unit III map: four lectures, one story";

function rs(x) { // Indian digit grouping
  const s = String(Math.round(x));
  if (s.length <= 3) return s;
  let head = s.slice(0, -3); const tail = s.slice(-3); const parts = [];
  while (head.length > 2) { parts.unshift(head.slice(-2)); head = head.slice(0, -2); }
  if (head) parts.unshift(head);
  return parts.join(",") + "," + tail;
}
const R = (x) => "₹" + rs(x);
function mapSlide(S, cur, notes, nextT) { return H.unitMap(S, MAP, cur, notes, nextT); }
const decks = {};

// ======================================================================= Lecture 9
decks[9] = () => H.build("lecture-09-platforms-and-business-models", "Lecture 9: Platforms and new business models", () => {
  const S = "Lecture 9";
  H.titleSlide(S, "Platforms, services and new business models", 9,
    nt("Welcome to Unit III: blockchain and radical business innovation. Four lectures, all for CO3.",
       "Today: how blockchain services, platforms and shared infrastructures create new business models.",
       "One example business all hour: Ganga Jute Co-op, 40 jute-bag weavers in Hooghly.",
       "By the end you can say when a shared model beats the normal one."));
  H.hook(S, "Forty weavers, one record nobody owns", "40 → 1", "40 weavers, 1 shared ledger (example business)",
    [["weaver writes batch"], ["exporter reads it"], ["shop abroad checks it"]],
    "Today: how one shared record changes who does what, and who pays.",
    nt("Picture the Ganga Jute Co-op: 40 weavers in Hooghly making jute bags for shops abroad.",
       "Today each weaver, the Kolkata exporter and the shop keep their own papers about the same bags.",
       "What if all of them wrote into one shared record that no single firm owns?",
       "That shift, from many registers to one shared record, is the business-model change we study today."));
  H.trans(S, "From Lecture 8: your plan, now a model", "Last time (Lecture 8)", "You drafted an action plan.",
    "Today (Lecture 9)", "Which business model carries it?",
    nt("Lecture 8 closed Unit II: you wrote first thoughts of an action plan for a business.",
       "A plan needs a business model: who builds the system, who pays, who gains.",
       "Today we see three new ways blockchain lets firms organise this.",
       "Keep your Lecture 8 plan open; you will test it against today's conditions."), "Why this matters.");
  H.cards(S, "Why business models matter here", [["Tech is not enough", "Who pays, who gains?"],
    ["New shapes", "Rivals can share one record."], ["Your CO3", "Analyse real innovation cases."]],
    nt("A blockchain alone earns nothing. The business model decides who pays for it and who gains from it.",
       "Blockchain allows a new shape: firms that compete can still share one record and split its cost.",
       "This unit is CO3: analyse real cases of cryptotokens, ICOs, smart contracts and shared exchanges.",
       "Today is the base: the three routes and the conditions where they win."), null, { hot: 0 });
  H.definition(S, "Definition: a distributed business model",
    "Distributed business model: many firms share one record and its cost.",
    "Input", "40 weavers, 1 exporter, paper registers", "shared platform", "Output",
    `${R(L9.plat_year)} a year, not ${R(L9.conv_year)}`,
    nt("One input, one output. Input: 40 weavers and one exporter, each keeping its own paper register.",
       "Method: all of them write into one shared platform (a ledger they share).",
       `Output: one shared record that costs ${R(L9.plat_year)} a year instead of ${R(L9.conv_year)} for paper checks. Example numbers.`,
       "Formal names: distributed (or platform, ecosystem) business model versus a linear (pipeline) model."));
  H.outcomes(S, ["Explain the three routes", "Service, platform, shared infrastructure."],
    ["Judge when it wins", "Conditions where it beats a normal model."], "3.1 and 3.2", "CO3");
  mapSlide(S, 0, nt("Unit III has four lectures, all for CO3: analyse innovation case studies.",
    "Lecture 9 (today): platforms and business models. Lecture 10: cryptotokens and ICOs.",
    "Lecture 11: smart contracts and shared resource exchanges. Lecture 12: pull it together into advice.",
    "Today is Lecture 9, in red."), "Three routes to a blockchain.");
  H.picture(S, "3-09-three-ways.png", "Three routes: rent a service, build on a platform, share an infrastructure",
    nt("Three ways a business can get a blockchain. Left: rent it as a service (BaaS, blockchain as a service).",
       "Middle: build your app on a ready platform: public like Ethereum, or permissioned like Hyperledger Fabric.",
       "Right: rival firms run one network together and each pays a share: shared infrastructure.",
       "Ask: which route suits a 40-weaver co-op with no IT staff? (Rent first, share later.)"));
  H.cards(S, "Rent it: blockchain as a service (BaaS)", [["What you get", "A cloud firm runs it."],
    ["Real example", "Amazon Managed Blockchain, since 30 Apr 2019."], ["Watch out", "The firm can close it."]],
    nt("BaaS (blockchain as a service): like renting a flat, not building a house. The cloud firm runs the computers.",
       "Real example: Amazon Managed Blockchain became generally available on 30 April 2019, starting with Hyperledger Fabric.",
       "Good for a small co-op: no servers, pay each month, start in days.",
       "Risk: the service is not yours. We see a real closure at the end of this lecture."), null, { hot: 2 });
  H.table(S, "Build on it: public or permissioned platform", [["", "Ethereum (public)", "Hyperledger Fabric (permissioned)"],
    ["Who can join", "anyone", "invited members only"], ["Who sees data", "everyone", "members; private channels"],
    ["Cost to write", "gas fee (fee per step)", "members run the computers"], ["Good for", "open apps, tokens", "firms sharing records"]],
    nt("A platform is a ready chain you build on. Two famous ones, both open source.",
       "Ethereum (main network since 30 July 2015) is public: anyone can join and read; each write pays a gas fee in ether.",
       "Hyperledger Fabric is permissioned: only invited members join; it is a Linux Foundation project.",
       "Rule of thumb: open public app, think Ethereum; a known group of firms, think Fabric."), null, { colW: [2.0, 3.0, 4.0], rowH: 0.55 });
  H.picture(S, "3-09-pipeline-vs-platform.png", "Pipeline: papers passed along a chain; platform: everyone writes to one shared ledger",
    nt("Top: the pipeline (linear) model. Bags and papers move step by step; each firm keeps its own copy.",
       "Every hand-over needs a new check: is this paper real, does it match mine?",
       "Bottom: the platform (ecosystem) model. All parties write to one shared ledger and read the same entries.",
       "The co-op's value moves from passing papers to keeping one honest record."));
  H.picture(S, "3-09-shared-cost.png", "Three rival exporters: 90,000 rupees each alone, or 40,000 each on one shared network",
    nt(`Shared infrastructure among competitors (co-opetition: rivals cooperating). Example numbers.`,
       `Alone, each of three Kolkata exporters runs its own tracking system for ${R(L9.own_system_year)} a year.`,
       `One shared network costs ${R(L9.shared_year)} a year; split three ways that is ${R(L9.shared_each)} each.`,
       "They still compete for buyers; they only share the record of where bags are."));
  H.cards(S, "Tokens as rewards: a preview of Lecture 10", [["Reward", "On-time weaver earns points."],
    ["Spend", "Points buy yarn at a discount."], ["Rule", "The ledger counts; nobody fakes."]],
    nt("A platform can pay people with tokens (digital coupons on the ledger). Example business.",
       "A weaver who logs a batch on time earns points; points buy yarn at a discount from the co-op store.",
       "Because the ledger is shared, nobody can quietly add points to their own account.",
       "Lecture 10 asks the harder question: what happens when tokens are sold for money?"), "Now the numbers.", { num: true });
  H.mathRows(S, "Worked example: Ganga Jute Co-op's yearly cost", [
    ["Paper checks", `${L9.weavers} × ₹${L9.paper_cost_each} × ${L9.shipments_per_year} = ${R(L9.conv_year)}`],
    ["Ledger fees", `${L9.weavers} × ₹${L9.entry_fee} × ${L9.shipments_per_year} = ${R(L9.plat_per_shipment * L9.shipments_per_year)}`],
    ["Ledger rent", `12 × ${R(L9.baas_month)} = ${R(12 * L9.baas_month)}`],
    ["Ledger total", `${R(L9.plat_per_shipment * L9.shipments_per_year)} + ${R(12 * L9.baas_month)} = ${R(L9.plat_year)}`],
    ["Saving", `${R(L9.conv_year)} − ${R(L9.plat_year)} = ${R(L9.saving_year)}`, 20, true]],
    nt("Do this on paper. Example numbers: 40 weavers, 12 shipments a year.",
       `Paper: the exporter pays ₹${L9.paper_cost_each} per weaver per shipment to collect and check certificates: ${R(L9.conv_year)} a year.`,
       `Ledger: each weaver's entry costs ₹${L9.entry_fee}; the rented service costs ${R(L9.baas_month)} a month. Total ${R(L9.plat_year)}.`,
       `Saving: ${R(L9.saving_year)} a year, and checking drops from ${L9.paper_days} days to ${L9.plat_days}.`),
    null, { foot: "Example numbers.", step: 0.66, footY: 4.65 });
  H.picture(S, "3-09-ganga-cost.png", "Yearly cost: paper checks 72,000 rupees, shared ledger 32,400 rupees",
    nt("The same numbers as a picture. Red bar: paper checks. Navy bar: the shared ledger.",
       `The gap is ${R(L9.saving_year)} a year for the co-op.`,
       "Time matters too: 8 days to check papers versus 1 day to read the ledger.",
       "But the ledger has a fixed rent. Is it always cheaper? Next slide."));
  H.picture(S, "3-09-breakeven.png", "Break-even: below about 5 shipments a year paper checks are cheaper",
    nt(`Paper cost grows ${R(L9.conv_per_shipment)} per shipment. Ledger cost starts at ${R(12 * L9.baas_month)} rent and grows only ₹${L9.plat_per_shipment} per shipment.`,
       `The lines cross at ${L9.breakeven_shipments} shipments a year: the break-even point.`,
       "A co-op that ships 3 times a year should stay with paper. One that ships 12 times gains.",
       "Condition one for blockchain to win: enough volume to pay the fixed cost."));
  H.picture(S, "3-09-when-it-beats.png", "Blockchain can win only with many writers and low trust; otherwise a normal database is enough",
    nt("Two questions: how many parties write to the record, and how much do they trust each other?",
       "Top right, many writers and low trust: the jute origin record. Here a shared ledger can win.",
       "SKF certificates have one trusted writer; one shop's bills have one writer; a normal database is enough.",
       "This is ILO 3.2: the conditions where a blockchain model beats a conventional one."));
  H.cards(S, "Four conditions for a shared model to win", [["Many writers", "Several firms add records."],
    ["Low trust", "No party all trust."], ["Shared rules", "If-then rules all accept."], ["Enough volume", "Fees beat fixed rent."]],
    nt("Say the four conditions together. All four should hold.",
       "Many writers and low trust: from the 2×2 picture. Shared rules: everyone accepts the same if-then rules.",
       "Enough volume: from the break-even picture; too few shipments and the rent is wasted.",
       "In Lecture 12 these become part of a six-question checklist."), null, { num: true, hot: 1 });
  H.codeSlide(S, "Python: three firms, one chain, one fingerprint", L9.py,
    nt("Real output, captured by running this code. hashlib gives the SHA-256 fingerprint from Unit I.",
       "Each entry is fingerprinted together with the fingerprint before it, so the entries form a chain.",
       `All three copies end in the same fingerprint ${L9.final_link}: the co-op, exporter and shop agree.`,
       `Change '50 bags' to '60 bags' and the last fingerprint becomes ${L9.tampered_link}: everyone sees the change.`));
  H.bigStat(S, "Failure case: the service you rent can close", "10 Sep 2021",
    "Microsoft retired Azure Blockchain Service; users had to move data by this date.",
    "Lesson: plan an exit before you rent.",
    nt("A real failure of the 'rent it' route. Microsoft retired its Azure Blockchain Service.",
       "Customers were told to migrate their data by 10 September 2021.",
       "A co-op that rents a service depends on the service firm's plans, not only its own.",
       "Lesson: keep your own copy of the data, and pick a platform you can move away from."));
  H.bridge(S, "Lecture 10: Cryptotokens and ICOs",
    "Today a token was a reward. Next: tokens sold for money, and what buyers really own.",
    nt("Today tokens appeared only as rewards inside a platform.",
       "Next lecture: start-ups that sold tokens to the public to raise money, called ICOs.",
       "We study real cases: Ethereum's 2014 sale, the 2017 boom, and a fraud.",
       "Homework: ask at home what a Durga Puja coupon actually gives the buyer."));
  H.threeThings(S, [["Three routes", "Rent, build on, or share."], ["Platform model", "One shared record, not passed papers."],
    ["Win conditions", "Many writers, low trust, enough volume."]],
    nt("Ask three students to say one each in their own words.",
       "1: rent (BaaS), build on (Ethereum, Fabric) or share (rivals split one network).",
       "2: a platform model replaces papers passed along a chain with one shared record.",
       `3: it wins only with many writers, low trust, shared rules and enough volume (break-even ${L9.breakeven_shipments} shipments).`));
  H.mcq(S, 1, "Three Kolkata exporters split one tracking network's cost. This is…",
    ["blockchain as a service", "shared infrastructure among rivals", "an ICO", "a pipeline model"], 1,
    nt("Answer: B. Rivals running one network together and splitting its cost is shared infrastructure.",
       "A is wrong: BaaS means renting a network from a cloud firm; it says nothing about rivals sharing.",
       "C is wrong: an ICO sells tokens to raise money (Lecture 10).",
       "D is wrong: a pipeline model passes papers along; each firm keeps its own record."));
  H.mcq(S, 2, "Paper costs ₹6,000 per shipment; the ledger ₹30,000 a year plus ₹200 per shipment. At 3 shipments a year…",
    ["the ledger is cheaper", "both cost the same", "costs cannot be compared", "paper checks are cheaper"], 3,
    nt("Answer: D. Paper costs ₹18,000 (3 × ₹6,000) but the ledger costs ₹30,600 (₹30,000 + 3 × ₹200).",
       "A is wrong: the fixed rent makes the ledger dearer at low volume.",
       "B is wrong: they are equal only near 5.17 shipments a year.",
       "C is wrong: both are rupees per year, so we can compare them directly."));
  H.mcq(S, 3, "Which case fits a shared blockchain model best?",
    ["one shop keeps its own bills", "one college issues its certificates", "many firms who distrust each other share records", "one firm links its branches"], 2,
    nt("Answer: C. Many writers and low trust: the top-right box of the 2×2 picture.",
       "A is wrong: one writer, so a normal database is enough.",
       "B is wrong: one trusted issuer writes every record; a database or signed PDF works.",
       "D is wrong: one firm trusts its own branches; a company database is enough."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ": chapters on blockchain business models"],
    ["Kaushik", BOOKS.kaushik + ": chapter on blockchain platforms"],
    ["Fabric paper", "Androulaki et al., Hyperledger Fabric: a distributed operating system for permissioned blockchains (EuroSys 2018)"]],
    "Amazon Managed Blockchain launch (aws.amazon.com, 30 Apr 2019); Microsoft notice on retiring Azure Blockchain Service (10 Sep 2021); " +
    "ethereum.org history (launch 30 Jul 2015). Co-op costs are example numbers. Read 19 Dec 2026.",
    nt("Furlonger and Uzureau write for managers: read their part on how blockchain changes business models.",
       "Kaushik is the session-plan text book; read its chapter on platforms such as Ethereum and Hyperledger.",
       "The Fabric paper is for students who want to see how a permissioned platform works inside.",
       "All co-op numbers are teaching examples; the dates are from the sources listed."));
});

// ======================================================================= Lecture 10
decks[10] = () => H.build("lecture-10-tokens-and-icos", "Lecture 10: Cryptotokens and ICOs", () => {
  const S = "Lecture 10", M = L10.main, E = L10.ey;
  H.titleSlide(S, "Cryptotokens and crowdfunded ICO start-ups", 10,
    nt("Lecture 10 of Unit III: case studies of cryptotokens and ICO start-ups.",
       "Three real cases: Ethereum's 2014 sale, the 2017 ICO boom, and the BitConnect fraud.",
       "One local comparison all hour: a Durga Puja coupon.",
       "By the end you can ask the right questions before buying or launching a token."));
  H.hook(S, "A ₹100 Puja coupon: what do you own?", "₹100", "Durga Puja coupon (example numbers)",
    [["a lucky-draw ticket"], ["0% of the pandal", "hot"]],
    `${L10.coupons_sold} coupons raise ${R(L10.coupon_raised)}. An ICO sells coupons too, online, to the world.`,
    nt("Every para committee sells coupons before Durga Puja. Say ₹100 each, 500 sold: ₹50,000 raised.",
       "What does the buyer own? A chance in the lucky draw. Not a share of the pandal, the idol or the funds.",
       "Nobody minds, because everyone knows the deal and trusts the committee.",
       "An ICO is the same move done online: sell coupons (tokens) to strangers worldwide. Today: what do those buyers own?"));
  H.trans(S, "From Lecture 9: tokens as rewards, now for sale", "Last time (Lecture 9)", "Tokens rewarded weavers inside a platform.",
    "Today (Lecture 10)", "Tokens sold to strangers to raise money.",
    nt("In Lecture 9, tokens were points inside the co-op's platform: earn them, spend them on yarn.",
       "Today the token is sold for money before the business even exists.",
       "That turns a reward into an investment question, and investment questions attract law and fraud.",
       "We read real cases with dates and numbers from their sources."), "Why study this?");
  H.cards(S, "Why study tokens and ICOs", [["Huge sums", "Ethereum: about 31,000 BTC, 2014."],
    ["Huge losses", `${E.below_listing}% of top 2017 ICOs fell.`], ["Your money", "Know what a token gives you."]],
    nt("Huge sums: Ethereum's 2014 crowd sale raised about 31,000 bitcoin, about USD 18 million then.",
       `Huge losses: an EY study of the top ${E.tracked} ICOs of 2017 found ${E.below_listing}% below their listing price a year later.`,
       "Your money: students are often the target of token offers on social media.",
       "So this lecture is about reading a case: who raised what, who owned what, what happened."), null, { hot: 1 });
  H.definition(S, "Definition: ICO (initial coin offering)",
    "ICO: a start-up sells new tokens online to raise money.",
    "Input", `${rs(M.sold)} new tokens at ₹${M.price} each (example)`, "token sale", "Output",
    `${R(M.raised)} raised; tokens, not shares`,
    nt("One input, one output. Input: a co-op project offers 8,00,000 new tokens at ₹2 each (example numbers).",
       `Method: an online token sale run by a program on a blockchain. Output: ${R(M.raised)} raised.`,
       "Buyers hold tokens. Unless the token says so, they own no share of the business.",
       "Formal names: cryptotoken (a unit recorded on a blockchain); ICO, also called a token sale or crowd sale."));
  H.outcomes(S, ["Analyse token and ICO cases", "Ethereum, the 2017 boom, BitConnect."],
    ["Draw lessons for your work", "Four questions before you buy or launch."], "3.3 and 3.4", "CO3");
  mapSlide(S, 1, nt("Unit III map. Lecture 9 is done: platforms and business models.",
    "Today, Lecture 10: tokens and ICOs, with three real cases.",
    "Lecture 11: smart contracts and shared exchanges. Lecture 12: your recommendations.",
    "Today is in red."), "First: what kinds of token exist?");
  H.picture(S, "3-10-token-types.png", "Three token types: payment, utility and security (asset) tokens",
    nt("A token is a digital coupon. What it lets you do decides its type.",
       "Payment token: works like money, no other right; bitcoin and ether. Utility token: a ticket to use a service.",
       "Security (asset) token: a claim on profit, interest or assets, like a share or bond; securities laws apply.",
       "These three types are from Switzerland's regulator FINMA, guidelines of 16 February 2018."));
  H.table(S, "Puja coupon vs ICO token: what the buyer owns", [["", "Puja coupon", "Co-op ICO token"],
    ["Price × number", `₹${L10.coupon_price} × ${L10.coupons_sold}`, `₹${M.price} × ${rs(M.sold)}`],
    ["Money raised", R(L10.coupon_raised), R(M.raised)], ["You get", "a lucky-draw ticket", "a utility token"],
    ["Share of club or co-op", "0%", "0%"], ["Who keeps the record", "committee register", "blockchain ledger"]],
    nt("Put the two side by side. Both raise money by selling coupons. Example numbers.",
       "Both give the buyer 0% of the organisation. Neither is a share.",
       "Differences: the ICO is open to the whole world, is far larger, and its record is a blockchain, not a register.",
       "And the Puja buyer knows the committee; an ICO buyer usually knows nobody."), null, { colW: [2.6, 3.0, 3.4], rowH: 0.5 });
  H.picture(S, "3-10-ico-flow.png", "ICO flow: white paper, token contract, sale, exchange listing, product or not",
    nt("How an ICO runs, in five steps. 1: a white paper (a plan on paper) describes the idea.",
       "2: a program on a blockchain creates the tokens. 3: buyers send money and receive tokens.",
       "4: tokens are listed on exchanges, where their price moves. 5: the product is built, or not.",
       "Bottom: Ethereum reached step 5 (launched 2015); many 2017 ICOs stopped after step 4."));
  H.picture(S, "3-10-ethereum-sale.png", "Ethereum 2014 sale: 2000 ether per bitcoin for 14 days, falling to 1337 by day 42",
    nt("Case 1: Ethereum's ether sale, July to 2 September 2014, 42 days.",
       "For the first 14 days 1 bitcoin bought 2000 ether; then the rate fell steadily to 1337.",
       "It raised about 31,000 BTC, about USD 18 million then. The main network launched on 30 July 2015.",
       "A rare ICO that built its product: a platform many later tokens ran on."));
  H.mathRows(S, "Worked example: what 1 bitcoin bought in 2014", [
    ["Day 1", `1 BTC → ${L10.eth_start} ether`], ["Last day", `1 BTC → ${L10.eth_end} ether`],
    ["Late buyer", `${L10.eth_start} ÷ ${L10.eth_end} − 1 = ${L10.late_premium_pct}% more per ether`, 20, true],
    ["Endowment", `2 pools × ${L10.endow} = ${(2 * L10.endow).toFixed(3)} extra`],
    ["Buyers' share", `1 ÷ (1 + ${(2 * L10.endow).toFixed(3)}) = ${L10.buyers_share_pct}%`]],
    nt(`Day 1: 1 BTC bought ${L10.eth_start} ether. Last day: ${L10.eth_end}. So a late buyer paid ${L10.late_premium_pct}% more per ether.`,
       "Why? To reward early risk-takers, like an early-bird ticket.",
       `Two endowment pools (early contributors and the foundation) each got 0.099 times the ether sold.`,
       `So buyers got 1 ÷ 1.198 = ${L10.buyers_share_pct}% of the ether created; ${L10.endow_share_pct}% went to the pools.`));
  H.picture(S, "3-10-ey-2017.png", "EY study: 86% of top 2017 ICOs below listing price, 30% lost almost all value, 29% had a product",
    nt(`Case 2: the 2017 ICO boom. EY studied the top ${E.tracked} ICOs of 2017, which raised 87% of all ICO money.`,
       `One year later ${E.below_listing}% traded below their listing price and ${E.lost_all}% had lost substantially all value.`,
       `Only ${E.working_product}% had a prototype or working product.`,
       "Lesson: raising money is not building a product."));
  H.bigStat(S, "Failure case: BitConnect, a fraud", "USD 2 billion",
    "SEC, 1 Sep 2021: investors defrauded through a fake 'lending program', 2017 to Jan 2018 (alleged).",
    "Promised 'trading bot' returns. No real business.",
    nt("Case 3, a fraud. The US SEC charged BitConnect on 1 September 2021.",
       "It alleges that investors put about USD 2 billion into a 'Lending Program' from early 2017 to January 2018.",
       "Buyers were promised very high returns from a secret trading bot. Red flag: guaranteed high returns.",
       "These are the SEC's allegations; the case shows what to watch for, not every token."));
  H.cards(S, "What regulators said", [["USA, SEC, 2017", "DAO tokens were securities."],
    ["Switzerland, 2018", "FINMA: payment, utility, asset tokens."], ["India, 2022", "30% tax on crypto gains, 1% TDS."]],
    nt("USA: on 25 July 2017 the SEC said tokens sold by The DAO were securities, so securities laws apply.",
       "Switzerland: FINMA's guidelines of 16 February 2018 sort tokens into payment, utility and asset tokens.",
       "India: since the Finance Act 2022, gains on virtual digital assets are taxed at 30%, losses cannot be set off, and 1% TDS applies.",
       "Rules change: check the latest before acting."), null, { hot: 0 });
  H.mathRows(S, "Worked example: Ganga Jute Co-op token sale", [
    ["All tokens", rs(M.supply)], ["Founders keep", `${M.founders_pct}% = ${rs(M.founders_tokens)} tokens`],
    ["Sold", `${rs(M.sold)} × ₹${M.price} = ${R(M.raised)}`], ["You buy", `${rs(M.buyer_tokens)} tokens = ${R(M.buyer_tokens * M.price)}`],
    ["You own", `${M.buyer_pct}% of tokens, 0% of the co-op`, 20, true]],
    nt("Example numbers. The co-op makes 10,00,000 tokens and the founders keep 20%: 2,00,000 tokens, free.",
       `It sells the other 8,00,000 at ₹2: ${R(M.raised)} raised.`,
       `You buy 1,000 tokens for ₹2,000. You own 1,000 ÷ 10,00,000 = ${M.buyer_pct}% of the tokens.`,
       "And 0% of the co-op: a utility token is not a share. Same as the Puja coupon."), null, { foot: "Example numbers.", step: 0.66, footY: 4.65 });
  H.picture(S, "3-10-token-sale-interactive-preview.png", "Token-sale interactive page: three sliders and what a buyer owns",
    nt("Open 3-10-token-sale-interactive.html in any browser; it works offline.",
       "Move price, tokens sold and founders' share; it shows money raised, all tokens, founders' tokens and your share.",
       "Try case 2: ₹5, 2 lakh sold, founders keep 50%. The founders hold as many tokens as all buyers together.",
       "Ask: what can founders do with 2 lakh free tokens on day one? (Sell them, and the price can fall.)"));
  H.codeSlide(S, "Python: a token balance book", L10.py,
    nt("Real output, captured by running this code. A dictionary is the co-op's token balance book; inr() only adds Indian commas (2,00,000).",
       "The founders get 20% at the start; two buyers take 5,000 and 1,000 tokens at ₹2.",
       "Only ₹12,000 is raised so far, but the founders already hold 20% of all tokens.",
       "Try it: change founders_share to 0.5 and watch who holds most of the supply."));
  H.cards(S, "Four questions before you buy or launch", [["What do I own?", "Right or coupon?"],
    ["A product?", `Only ${E.working_product}% had one.`], ["Who holds the rest?", "Founders can dump."],
    ["Legal?", "Securities, tax."]],
    nt("ILO 3.4: insights for your own work. Ask these four before you buy or launch a token.",
       "What do I own: a right written down, or only a coupon? Is there a product, or only a white paper?",
       "Who holds the rest: a large founders' share can be sold the day trading starts.",
       "Is it legal: is it a security, and how is it taxed in India?"), null, { num: true, hot: 3 });
  H.bridge(S, "Lecture 11: Smart contracts and exchanges",
    "Tokens are made and moved by programs. Next: those programs, and what one bug can cost.",
    nt("Every token today was created and moved by a program on a blockchain.",
       "Next lecture: these programs, called smart contracts, and shared exchanges built on them.",
       "We follow one escrow contract for a jute order, step by step, in an animation.",
       "And we study The DAO: a smart contract that lost a third of its money to one bug."));
  H.threeThings(S, [["Token = right", "Its right sets its type."],
    ["Mostly failed", `${E.below_listing}% of top 2017 ICOs fell.`], ["Ask first", "Rights, product, founders, law."]],
    nt("Ask three students to say one each in their own words.",
       "1: payment, utility or security token: the right decides the type and the law.",
       `2: Ethereum built a product; most 2017 ICOs did not (${E.below_listing}% below listing, ${E.working_product}% with a product).`,
       "3: before buying or launching, ask the four questions."));
  H.mcq(S, 1, "A token that gives a share of a start-up's profit is a…",
    ["payment token", "utility token", "Puja coupon", "security (asset) token"], 3,
    nt("Answer: D. A claim on profit is like a share, so it is a security (asset) token.",
       "A is wrong: a payment token works only as money.",
       "B is wrong: a utility token gives use of a service, not profit.",
       "C is wrong: a Puja coupon gives a lucky-draw chance, not profit."));
  H.mcq(S, 2, "8,00,000 tokens are sold; founders keep 20% of all tokens. How many tokens exist?",
    ["10,00,000", "8,00,000", "9,60,000", "16,00,000"], 0,
    nt("Answer: A. Buyers hold 80% of all tokens, so all tokens = 8,00,000 ÷ 0.8 = 10,00,000.",
       "B is wrong: it forgets the founders' 20%.",
       "C is wrong: it adds 20% of 8,00,000 instead of 20% of the total.",
       "D is wrong: 16,00,000 is the money raised in rupees at ₹2, not a token count."));
  H.mcq(S, 3, "EY found that most top 2017 ICOs, one year later,…",
    ["had working products", "traded below their listing price", "paid dividends", "were banned in Switzerland"], 1,
    nt(`Answer: B. ${E.below_listing}% of the top ${E.tracked} traded below their listing price.`,
       `A is wrong: only ${E.working_product}% had a prototype or working product.`,
       "C is wrong: most were utility tokens that pay no dividends.",
       "D is wrong: Switzerland's FINMA classified tokens; it did not ban these ICOs."));
  H.readMore(S, [["Kaushik", BOOKS.kaushik + ": chapter on cryptocurrencies and ICOs"],
    ["Narayanan", "Narayanan et al., Bitcoin and Cryptocurrency Technologies, 1st ed. (Princeton, 2016): chapter on altcoins"],
    ["Furlonger", BOOKS.furlonger + ": chapters on tokens"]],
    "Ethereum blog 'Launching the ether sale' (22 Jul 2014); ethereum.org history; EY ICO study (Oct 2018); SEC press releases 2017-131 and 2021-172; " +
    "FINMA ICO guidelines (16 Feb 2018); Income Tax Dept page on VDA tax. Read 19 Dec 2026. Coupon and co-op numbers are examples.",
    nt("Kaushik, the text book, covers cryptocurrencies and ICOs for Indian readers.",
       "Narayanan et al. explain how altcoins and tokens grew around Bitcoin.",
       "The primary sources (Ethereum blog, EY, SEC, FINMA, Income Tax Dept) are short and free: read at least one.",
       "Facts change: tax rules especially. Check the latest before acting."));
});

// ======================================================================= Lecture 11
decks[11] = () => H.build("lecture-11-smart-contracts-and-exchanges", "Lecture 11: Smart contracts and exchanges", () => {
  const S = "Lecture 11", D = L11.dao;
  H.titleSlide(S, "Smart contracts and shared resource exchanges", 11,
    nt("Lecture 11 of Unit III: case studies of smart contracts and ecosystem resource exchanges.",
       "We follow one escrow smart contract for a jute order, from deal to payment, in an animation.",
       "Then real cases: rooftop solar trading in Lucknow and Delhi, TradeLens, and The DAO.",
       "We end by comparing all four mechanisms of this unit in one table."));
  H.hook(S, "Who holds the money until the jute arrives?", R(L11.amount), "500 jute bags, Kolkata buyer and Hooghly co-op (example)",
    [["buyer fears: no bags"], ["co-op fears: no pay", "hot"], ["escrow holds both"]],
    "Today a program, not a person, holds the money.",
    nt("A Kolkata buyer orders 500 jute bags from the Ganga Jute Co-op for ₹50,000. Example numbers.",
       "If the buyer pays first, the buyer fears no bags. If the co-op ships first, the co-op fears no pay.",
       "Usually a bank or an agent holds the money in between: escrow (money held by a neutral holder).",
       "Today that neutral holder is a program on a blockchain."));
  H.trans(S, "From Lecture 10: tokens, now the rules", "Last time (Lecture 10)", "Programs created and sold tokens.",
    "Today (Lecture 11)", "Those programs, and shared exchanges.",
    nt("In Lecture 10 every token was created and moved by a program on a blockchain.",
       "Today we open that box: the program is a smart contract.",
       "Then we widen to ecosystems where many parties exchange resources, like solar power or shipping data, through such programs.",
       "Same questions as before: who trusts whom, what moves, what can go wrong."), "Why this matters.");
  H.cards(S, "Why smart contracts matter", [["No middleman", "Code pays when the rule is met."],
    ["New markets", "Neighbours trade rooftop solar."], ["Big failures", "One bug cost The DAO a third."]],
    nt("No middleman: once written, the contract pays or refunds by itself; no clerk can delay or favour.",
       "New markets: neighbours with rooftop solar can sell power to each other; Indian pilots ran in 2020 and 2021.",
       "Big failures: a bug in The DAO's code let an attacker drain about one third of its ether in 2016.",
       "So we need both: the power and the risk."), null, { hot: 2 });
  H.definition(S, "Definition: smart contract",
    "Smart contract: a blockchain program that moves money by fixed rules.",
    "Input", `${R(L11.amount)} locked; rule: pay if confirmed`, "contract runs", "Output",
    `confirmed: co-op gets ${R(L11.amount)}`,
    nt(`One input, one output. Input: ${R(L11.amount)} locked with the rule 'pay the co-op when the buyer confirms; refund after day ${L11.deadline_day}'.`,
       "Method: the contract's code runs on every computer of the blockchain, so nobody can change it alone.",
       `Output: the buyer confirms on day ${L11.confirm_day}, and the co-op receives ${R(L11.amount)} automatically.`,
       "Formal name: smart contract (Nick Szabo, 1994; vending-machine essay 1997); here used as an escrow."));
  H.outcomes(S, ["Analyse contracts and exchanges", "Escrow, P2P solar, TradeLens, The DAO."],
    ["Compare the mechanisms", "Tokens, ICOs, contracts, exchanges."], "3.5 and 3.6", "CO3");
  mapSlide(S, 2, nt("Unit III map. Done: Lecture 9 platforms, Lecture 10 tokens and ICOs.",
    "Today, Lecture 11: smart contracts and ecosystem resource exchanges.",
    "Next, Lecture 12: we pull all cases into a checklist for your own business or work.",
    "Today is in red."), "A familiar machine first.");
  H.picture(S, "3-11-vending-machine.png", "A vending machine and a smart contract: input, rule check, output, no shopkeeper",
    nt("Nick Szabo named the idea in 1994; his 1997 essay explains it with a vending machine.",
       "Coin in plus a choice; the machine checks one rule (enough money?); the drink comes out. No shopkeeper.",
       "A smart contract does the same with deals: money locked plus terms; code checks shipped and confirmed; pay or refund.",
       "The rule is fixed in advance and runs by itself. That is both its strength and its danger."));
  H.picture(S, "3-11-escrow-states.png", "Escrow states: agreed, locked, shipped, confirmed, paid; or refunded if nothing ships by day 10",
    nt("The escrow as a state machine (a thing that is in exactly one state at a time).",
       "AGREED, then LOCKED when the money moves in, SHIPPED, CONFIRMED, and PAID.",
       `If nothing is shipped by day ${L11.deadline_day}, LOCKED goes straight to REFUNDED.`,
       "Every rupee ends either with the co-op or back with the buyer; none can get stuck or vanish."));
  H.video(S, "Animation: one escrow, from deal to payout", "3-11-smart-contract-escrow-animation.mp4",
    "3-11-smart-contract-escrow-animation-cover.png",
    nt("Play the 76-second animation; pause on any step. Ten steps, then a recap.",
       `Steps 1–2: the deal and its SHA-256 fingerprint ${L11.deal_hash}; change one digit and it becomes ${L11.deal_bad_hash}.`,
       "Steps 3–7: lock ₹50,000, ship on day 3, an early grab is rejected, the buyer confirms on day 6, the contract pays.",
       "Steps 8–10: the other story: nothing shipped, the deadline passes, the buyer gets all ₹50,000 back."));
  H.figure(S, "The animation in six frames", "3-11-smart-contract-escrow-animation-contact-sheet.png",
    "Six frames: fingerprint, lock, early grab rejected, pay out, deadline, recap",
    nt("The same animation as six still frames, for revision or for a printout.",
       "Frame 1 the fingerprint; 2 the money locked; 3 the early grab rejected; 4 the payout.",
       "Frame 5: the other ending, the deadline passed; frame 6: the whole chain on one line.",
       "Ask: in frame 3, why does the contract refuse? (The buyer has not confirmed.)"), null, { aspect: 1984 / 856, h: 3.85 });
  H.mathRows(S, "Worked example: the escrow's rupees", [
    ["Order", `${L11.bags} bags × ₹${L11.bag_price} = ${R(L11.amount)}`],
    ["Lock (day 1)", `buyer ${R(L11.buyer_start)} → ${R(L11.buyer_start - L11.amount)}`],
    ["Ship, confirm", `day ${L11.ship_day}, day ${L11.confirm_day} (deadline day ${L11.deadline_day})`],
    ["Pay out", `co-op ₹0 → ${R(L11.amount)}`, 20, true],
    ["Other path", `no ship by day ${L11.deadline_day} → refund ${R(L11.amount)}`]],
    nt("Do it on paper. Order: 500 bags at ₹100 = ₹50,000. The buyer starts with ₹80,000. Example numbers.",
       "Lock: the buyer's ₹50,000 moves into the contract, leaving ₹30,000.",
       "Shipped on day 3 and confirmed on day 6, both before the day-10 deadline: the co-op gets ₹50,000.",
       "Other path: no shipment by day 10, so on day 11 the buyer gets ₹50,000 back. The total is always ₹80,000."),
    null, { foot: "Example numbers. Total money stays ₹80,000 at every step.", step: 0.66, footY: 4.65 });
  H.codeSlide(S, "Python: the escrow as a tiny state machine", L11.py,
    nt("Real output, captured by running this code. hashlib gives the deal's fingerprint.",
       "wallet is a dictionary; move() is the only way money changes hands.",
       "The if-else is the whole contract: pay the co-op if shipped by the deadline and confirmed, else refund.",
       "Try it: set confirmed = False and run again; the state becomes REFUNDED."));
  H.picture(S, "3-11-p2p-trade.png", "One peer-to-peer solar trade: neighbour saves 10 rupees, roof owner earns 15 more",
    nt("An ecosystem resource exchange: many small parties trade a resource through one shared system. Example numbers.",
       `A roof owner sells ${L11.kwh} kWh of solar power to a neighbour at ₹${L11.p2p_price} per kWh (made-up tariffs).`,
       `The neighbour saves ₹${L11.buyer_saves} against the grid price; the roof owner earns ₹${L11.seller_extra} more than the grid buy-back.`,
       "The smart contract matches the trade, reads the meters and settles the money."));
  H.picture(S, "3-11-p2p-pilots.png",
    "Lucknow pilot 12 participants (9 sellers, 3 buyers); Delhi pilot 140 buildings (65 sellers, 75 buyers)",
    nt(`Lucknow: UPPCL launched a P2P solar trading pilot on 22 December 2020 with ${L11.up.total} participants: ${L11.up.prosumers} with rooftop solar and ${L11.up.buyers} buyers; the first three months were practice trading.`,
       `Delhi: Tata Power-DDL started live P2P trading on 9 March 2021: ${L11.ddl.prosumers} sellers and ${L11.ddl.consumers} buyers, ${L11.ddl.buildings} buildings, trial until June 2021.`,
       "Both ran on Power Ledger's software with the India Smart Grid Forum, and report to the regulator.",
       "These are pilots, not a national market yet."));
  H.picture(S, "3-11-tradelens.png", "TradeLens: announced 2018, closure announced 29 Nov 2022, offline by end Q1 2023",
    nt("A shared exchange for shipping data: TradeLens, by Maersk and IBM, announced in 2018.",
       "On 29 November 2022 they announced it would close, offline by the end of the first quarter of 2023.",
       "Their reason: 'full global industry collaboration has not been achieved'. Rival shipping lines did not join enough.",
       "Lesson: an ecosystem exchange is only worth what its members put in. The technology was not the problem."));
  H.picture(S, "3-11-dao.png", "The DAO raised about 12 million ether; about 3.6 million drained from 17 June 2016",
    nt(`Now a failure. The DAO was an investment fund run by a smart contract. It raised about ${D.raised_eth_m} million ether, about USD ${D.raised_usd_m} million.`,
       `From ${D.attack} an attacker used a flaw in its code to divert about ${D.drained_eth_m} million ether, one third.`,
       `On ${D.fork} most of the Ethereum network adopted a hard fork (a rule change that rewound the funds).`,
       `On ${D.sec} the US SEC reported that DAO tokens were securities.`));
  H.cards(S, "What The DAO teaches every contract builder", [["Audit the code", "Experts test it first."],
    ["Limit the risk", "Cap what one contract holds."], ["Plan an exit", "A pause or refund switch."]],
    nt("Code that holds money runs exactly as written, bugs included.",
       "Audit: independent experts test the code before any money goes in.",
       "Limit: do not put a whole fund in one new contract; cap the amount.",
       "Exit: build a pause or refund path, like our escrow's deadline refund."), null, { num: true, hot: 0 });
  H.table(S, "Four mechanisms compared", [["", "What moves", "Trust rests on", "Case and lesson"],
    ["Cryptotoken", "a token", "the shared ledger", "FINMA types: know the right"],
    ["ICO", "money for new tokens", "founders' promise", `2017: ${L10.ey.below_listing}% below listing`],
    ["Smart contract", "locked money", "the code", "The DAO: one bug, a third lost"],
    ["Resource exchange", "power, shipping data", "partners joining", "TradeLens closed; solar pilots"]],
    nt("ILO 3.6: compare the mechanisms across all cases of Lectures 10 and 11.",
       "Read across each row: what moves, what you must trust, and what a real case taught.",
       "Note the 'trust rests on' column: the ledger, a promise, code, or partners. Each can fail in its own way.",
       "Ask: which row fits the jute escrow? (Smart contract; trust rests on the code.)"), null, { colW: [1.9, 2.2, 2.0, 2.9], rowH: 0.55, fs: 14 });
  H.bridge(S, "Lecture 12: Synthesis and your advice",
    "We have seven cases. Next: one checklist that turns them into advice for your own idea.",
    nt("We now have seven real cases across Lectures 9, 10 and 11.",
       "Next lecture we pull them together: what made cases work or fail.",
       "We build a six-question canvas and use it on the co-op and on an SKF example.",
       "Homework: think of one idea of your own, from your family business, a club or a future job."));
  H.threeThings(S, [["Code holds money", "Pays or refunds by fixed rules."], ["Partners matter", "TradeLens closed: rivals did not join."],
    ["Bugs cost", "The DAO lost a third."]],
    nt("Ask three students to say one each in their own words.",
       "1: a smart contract holds money and pays or refunds by fixed rules, like our ₹50,000 escrow.",
       "2: a shared exchange needs its members; TradeLens closed without them; solar pilots are still small.",
       "3: code runs exactly as written: The DAO lost about a third of its ether to one flaw."));
  H.mcq(S, 1, "In the escrow, the co-op asks for the money on day 4, before the buyer confirms. The contract…",
    ["pays half", "pays in full", "rejects the payout", "asks a bank"], 2,
    nt("Answer: C. The rule pays only after confirmation; on day 4 there is none, so it rejects.",
       "A is wrong: the contract has no 'half' rule; it does only what is written.",
       "B is wrong: paying before confirmation would break the escrow's purpose.",
       "D is wrong: there is no bank in the loop; the code is the neutral holder."));
  H.mcq(S, 2, "Nothing is shipped by day 10. On day 11 the buyer's wallet shows…",
    ["₹80,000", "₹30,000", "₹50,000", "₹0"], 0,
    nt("Answer: A. The refund returns the locked ₹50,000: ₹30,000 + ₹50,000 = ₹80,000.",
       "B is wrong: ₹30,000 is the balance while the money is still locked.",
       "C is wrong: ₹50,000 is the refund alone, not the wallet total.",
       "D is wrong: the buyer never loses everything; the contract cannot keep the money."));
  H.mcq(S, 3, "TradeLens, the shipping data platform, closed mainly because…",
    ["a hacker drained it", "rivals did not join", "the SEC banned it", "gas fees rose"], 1,
    nt("Answer: B. Maersk and IBM said full global industry collaboration was not achieved.",
       "A is wrong: that is The DAO's story, not TradeLens's.",
       "C is wrong: no regulator banned TradeLens.",
       "D is wrong: TradeLens was not run on a public chain's gas fees; cost of use was not the given reason."));
  H.readMore(S, [["Szabo", "Szabo, Smart Contracts (1994); Formalizing and Securing Relationships on Public Networks, First Monday 2(9), 1997"],
    ["Kaushik", BOOKS.kaushik + ": chapter on smart contracts"],
    ["Furlonger", BOOKS.furlonger + ": chapters on ecosystems"]],
    "Szabo essays (1994, 1997); SEC DAO report (25 Jul 2017); Maersk press release (29 Nov 2022); Power Ledger on UPPCL pilot (22 Dec 2020); " +
    "Tata Power-DDL press release (9 Mar 2021). Read 19–20 Dec 2026. Escrow and solar tariffs are example numbers.",
    nt("Szabo named smart contracts in a short 1994 essay; his 1997 essay gives the vending machine. Both are free.",
       "Kaushik's text book chapter on smart contracts uses Ethereum examples.",
       "Furlonger and Uzureau discuss why business ecosystems on blockchain succeed or stall.",
       "The press releases are one page each; read the TradeLens one in full."));
});

// ======================================================================= Lecture 12
decks[12] = () => H.build("lecture-12-synthesis-and-recommendations", "Lecture 12: Synthesis and recommendations", () => {
  const S = "Lecture 12", sc = L12.scores;
  H.titleSlide(S, "Synthesis: from cases to your recommendations", 12,
    nt("Lecture 12, the last of Unit III. Workshop style: you will fill a canvas.",
       "We pull the seven cases of Lectures 9 to 11 into four patterns and one six-question checklist.",
       "We use it on three ideas: the co-op's escrow, the co-op's ICO, and SKF certificates.",
       "Then a one-page summary of Unit III and the bridge to Unit IV."));
  H.hook(S, "Seven cases, one question for your business", "7 cases", "from Lectures 9 to 11",
    [["worked: 2"], ["failed or closed: 5", "hot"]],
    "Today: turn them into six questions you can ask of any idea.",
    nt("Count with the class the seven real cases we met in Lectures 9 to 11; the case map in a few minutes lists them all.",
       "Two worked or are being tested: Ethereum and the solar pilots. Five failed, closed or were frauds.",
       "That ratio is itself a lesson: most blockchain ventures in our list did not survive.",
       "Today's job: find what the two had that the five lacked."));
  H.trans(S, "From Lecture 11: cases, now one checklist", "Lectures 9–11", "Platforms, tokens, ICOs, contracts, exchanges.",
    "Today (Lecture 12)", "Patterns, one checklist, one recommendation.",
    nt("Lectures 9 to 11 gave us many cases, one at a time.",
       "Cases are easy to forget; patterns stay. Today we look for the patterns.",
       "Then we turn the patterns into a checklist and a recommendation: pilot, small test, or no blockchain.",
       "This is ILO 3.7 (synthesise) and ILO 3.8 (summarise Unit III)."), "Why synthesis?");
  H.cards(S, "Why pull the cases together", [["Cases fade", "Patterns stay with you."],
    ["Employers ask", "Should we use blockchain?"], ["Unit IV next", "Risks need a clear idea first."]],
    nt("You will forget most case details; a few patterns will stay with you for years.",
       "In a job, someone will ask: should we use blockchain for this? They want a clear yes or no with reasons.",
       "Unit IV studies risk, value and buy-in; it needs a clear idea to work on.",
       "So today ends with your own recommendation."), null, { hot: 1 });
  H.definition(S, "Definition: synthesis",
    "Synthesis: pull lessons from many cases into one reusable rule.",
    "Input", "7 cases with outcomes (Lectures 9–11)", "find patterns", "Output", "6-question canvas: pilot, test or no",
    nt("One input, one output. Input: seven real cases with what happened to each.",
       "Method: find what the successes share and what the failures share.",
       "Output: a six-question canvas that gives one of three answers: pilot it, small test first, or use a normal database.",
       "Formal name: synthesis, Bloom's 'create' level; here it produces recommendations."));
  H.outcomes(S, ["Make recommendations", "From the cases to your own idea."], ["Summarise Unit III", "Four lectures on one page."],
    "3.7 and 3.8", "CO3");
  mapSlide(S, 3, nt("Unit III map. Done: platforms (9), tokens and ICOs (10), smart contracts and exchanges (11).",
    "Today, Lecture 12: synthesis and recommendations, and the Unit III wrap-up.",
    "Next: Unit IV, risks, return and regulation, starting with Lecture 13.",
    "Today is in red."), "All seven cases on one page.");
  H.picture(S, "3-12-case-map.png", "Seven cases with outcome and main reason",
    nt("All seven cases on one page, with outcome and the main reason.",
       "Worked or tested: Ethereum's sale built a real product; the solar pilots have many small sellers and a clear rule.",
       "Failed or closed: 2017 ICOs without products, BitConnect's promises, The DAO's bug, TradeLens without partners, Azure's closed service.",
       "Ask: which reasons repeat? That is the next slide."));
  H.cards(S, "Four patterns behind the seven cases", [["Real product", "Ethereum built one."], ["Real rights", "BitConnect only promised."],
    ["Safe code", "Audit, cap, plan an exit."], ["Partners join", "An exchange needs members."]],
    nt("Pattern 1, real product: Ethereum shipped a platform; most 2017 ICOs never did.",
       "Pattern 2, real rights: a token must give a written right; BitConnect gave only promises.",
       "Pattern 3, safe code: code that holds money needs an audit, a cap and an exit (Lecture 11).",
       "Pattern 4, partners join: a shared exchange is only worth what its members put in (Lecture 11)."), null, { num: true, hot: 2 });
  H.picture(S, "3-12-canvas.png", "Blank innovation canvas: three gate questions, three more questions, and the verdict rule",
    nt("The canvas: six questions, each answered yes or no with one reason.",
       "Questions 1 to 3 are gates: many writers, no trusted middle party, a shared tamper-evident record. They follow Lecture 6's flow.",
       "One 'no' on any gate means a normal database, whatever the other answers. Just as in Lecture 6, that answer stops the flow.",
       "If all three gates say yes, count every yes: 5–6 pilot it, 3–4 small test first.",
       "Question 4 comes from smart contracts, 5 from shared exchanges (Lecture 11), 6 from tokens and the law (Lecture 10)."));
  H.picture(S, "3-12-canvas-ganga.png", "Filled canvas for the co-op's escrow and origin ledger: all gates yes, 6 of 6, pilot it",
    nt("The canvas filled for one idea: Ganga Jute Co-op's escrow plus origin ledger. Example answers.",
       "Many writers, no trusted middle party, a shared record, if-then rules: all yes.",
       "Partners: the exporter and two shops agreed (example). Legal: escrow in rupees, no token sold.",
       `All three gates say yes, and the score is ${sc["Jute escrow + origin ledger"]}/6: pilot it.`));
  H.mathRows(S, "Worked example: the co-op ICO idea stops at gate 1", [
    ["1 Many writers", "no: only the co-op issues (gate fails)"], ["2 No trusted middle", "yes: buyers are far away"],
    ["3 Shared record", "yes: who holds which tokens"], ["4 If-then rules", "yes: sale rules in code"],
    ["5 Partners join", "no: buyers are unknown"], ["6 Legal clear", "no: security? 30% tax"]],
    nt("Now a weaker idea: the co-op raises money with an ICO. Example answers.",
       "Question 1 is a gate. Only the co-op writes token records, so the answer is no, and the flow stops there, as in Lecture 6.",
       "The other answers do not rescue it: yes, yes, yes on 2 to 4; no on partners; no on legal (a security? 30% tax).",
       `It has ${sc["Jute co-op ICO"]} yes answers out of 6, but the gate decides: use a normal database. A loan or grant is the better route.`),
    null, { step: 0.52, fs: 18, lw: 2.6, foot: `Gate 1 says no → ${L12.verdicts["Jute co-op ICO"]}, even with ${sc["Jute co-op ICO"]}/6 yes (example answers).`, footY: 4.5 });
  H.picture(S, "3-12-scores.png", "Three ideas: escrow passes the gates and scores 6/6, pilot it; the ICO and SKF certificates stop at gate 1",
    nt("Same canvas, three ideas. Look at the shaded gate columns first.",
       `Escrow and origin ledger: all gates yes, ${sc["Jute escrow + origin ledger"]}/6, pilot it.`,
       `Co-op ICO (${sc["Jute co-op ICO"]}/6) and SKF certificate check (${sc["SKF certificate check"]}/6) both say no on gate 1: use a normal database.`,
       "The canvas does not love blockchain; it can say no."));
  H.codeSlide(S, "Python: the checklist as a calculator", L12.py,
    nt("Real output, captured by running this code. Each idea is a list of six answers: 1 for yes, 0 for no.",
       "yes[:3] is the three gate answers: one 0 there means a normal database. Otherwise sum() counts the yes answers.",
       "These are business numbers, not blockchain code: the calculator only adds and compares.",
       "Try it: add your own idea as a new line with your six answers."));
  H.bigStat(S, "When the answer is no: SKF certificates", `${sc["SKF certificate check"]}/6`,
    "Gate 1 says no: one trusted issuer writes every record. A database or signed PDF is enough.",
    "A good recommendation can be 'no blockchain'.",
    nt("Here the canvas says no, because blockchain would add nothing.",
       "SKF alone issues mark sheets and certificates, and employers already trust SKF.",
       "Gate 1 already says no (one writer). Only questions 3 and 6 get a yes. A normal database with a verification page, or a signed PDF, is enough.",
       "Saying 'no blockchain' with reasons is a strong answer in any job."), null, "1B2A4A");
  H.cards(S, "Your turn: fill the canvas for one idea", [["Pick an idea", "Family shop, club or future job."],
    ["Answer six", "Yes or no, one reason each."], ["Recommend", "Pilot, small test or database."]],
    nt("Workshop, 10 minutes. Pairs. Pick one idea from your own life: a family shop, a club, a future job.",
       "Answer the six questions with yes or no and one reason each.",
       "Add the score and write one line of advice: pilot it, small test first, or use a normal database.",
       "Two pairs read theirs aloud; the class checks each answer against a case."), null, { num: true, hot: 0 });
  H.picture(S, "3-12-unit3-summary.png", "Unit III in one line: platforms, tokens and ICOs, smart contracts, your plan",
    nt("ILO 3.8: Unit III in one line.",
       "L9: rent, build on or share a network; it wins with many writers, low trust and enough volume.",
       "L10: a token's right decides its type and value; most 2017 ICOs failed. L11: code holds money; bugs cost money.",
       "L12: six questions turn any idea into pilot, test or no."));
  H.bridge(S, "Unit IV, Lecture 13: the business case and its risks",
    "Your canvas may say 'pilot it'. Next: what can go wrong, and how to manage it.",
    nt("Unit III ends here. Your canvas gives a first recommendation.",
       "Unit IV starts with Lecture 13: the business case, identifying and managing risks, problems and challenges.",
       "Then value, buy-in from leaders, and governance and regulation.",
       "Bring your filled canvas to Lecture 13; we will add its risks."));
  H.threeThings(S, [["Patterns over cases", "Product, rights, safe code, partners."], ["Six questions", "Three gates, then the score."],
    ["No is fine", "A database often wins."]],
    nt("Ask three students to say one each in their own words.",
       "1: four patterns: a real product, real rights, safe code, partners who join.",
       "2: six yes/no questions; a 'no' on gates 1–3 means a normal database; else 5–6 yes pilot it, 3–4 small test first.",
       "3: a clear 'no blockchain' with reasons is a good recommendation."));
  H.mcq(S, 1, "An idea says yes on all three gates and has 4 yes answers out of 6. The advice is…",
    ["small test first", "pilot it", "use a normal database", "launch an ICO"], 0,
    nt("Answer: A. The gates are passed, and 3–4 yes answers mean a small test first.",
       "B is wrong: piloting needs 5 or 6 yes answers.",
       "C is wrong: a normal database follows only from a 'no' on a gate.",
       "D is wrong: an ICO is never the canvas's answer; it is one idea to be scored."));
  H.mcq(S, 2, "An idea says no on question 1 (one writer) and yes on the other five. The advice is…",
    ["pilot it, as 5 of 6 are yes", "small test first", "sell a token", "use a normal database"], 3,
    nt("Answer: D. Question 1 is a gate: one 'no' there means a normal database, whatever the other answers.",
       "A is wrong: the score counts only after all three gates say yes.",
       "B is wrong: a small test also needs all three gates to say yes.",
       "C is wrong: selling a token does not fix a one-writer record."));
  H.mcq(S, 3, "SKF alone issues certificates and employers trust SKF. Blockchain is weak here because…",
    ["hashing is too slow", "certificates are on paper", "one trusted issuer writes every record", "employers lack phones"], 2,
    nt("Answer: C. One writer that everyone trusts needs no shared ledger; a database is enough.",
       "A is wrong: SHA-256 hashing takes a fraction of a second.",
       "B is wrong: paper can be scanned; the issue is who writes, not the format.",
       "D is wrong: verification works through any web page; phones are not the issue."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ": closing chapters on strategy and action"],
    ["Kaushik", BOOKS.kaushik + ": chapter on blockchain use cases"],
    ["Wüst & Gervais", DATA.wust]],
    "Cases from Lectures 9–11 and their sources (Ethereum, EY, SEC, FINMA, Maersk, Power Ledger, Tata Power-DDL, Microsoft). " +
    "Canvas answers and scores are example answers.",
    nt("Furlonger and Uzureau's closing chapters ask the same question as our canvas: what should a firm actually do?",
       "Kaushik's use-case chapter gives more Indian examples to score with the canvas.",
       "Wüst and Gervais (2018) is the 'do you need a blockchain?' flowchart from Unit II; our three gates follow it.",
       "Fill one more canvas at home for an idea from the news."));
});

// ======================================================================= run
(async () => {
  const want = process.argv.slice(2).map(Number);
  const all = {};
  for (const k of Object.keys(decks).map(Number)) {
    if (want.length && !want.includes(k)) continue;
    all[k] = await decks[k]();
  }
  console.log(JSON.stringify(all));
})();
