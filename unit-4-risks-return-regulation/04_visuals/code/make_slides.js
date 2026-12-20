// make_slides.js — Blockchain (GE 5B-05) · Unit IV "Risks, return and regulation" · Lectures 13–16, one deck per lecture.
// Every number comes from u4_numbers.json (made by u4_numbers.py); every picture from make_u4_figs.py.
// Run: python3 u4_numbers.py && python3 make_u4_figs.py && NODE_PATH=/tmp/pg/node_modules node make_slides.js [13 14 ...]
// Then: python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
const path = require("path");
const B = require("/mnt/project-files/course-materials/blockchain/shared/bc_base.js");
const UNIT = path.resolve(__dirname, "../..");
const N = require("./u4_numbers.json");
const H = B.init({ unit: "IV", unitTitle: "Risks, return and regulation", unitDir: UNIT,
  steps: [["13", "Risks & problems"], ["14", "Business value"], ["15", "Buy-in"], ["16", "Governance & rules"]] });
const { nt, assert } = H;
const { BOOKS } = B;
const MAP = "Unit IV map: four lectures, one decision";
const READ = N.read_on, READ2 = N.read_on2;
const FK = Object.fromEntries(N.facts.map((f) => [f.key, f]));

// Indian digit grouping: 347697 -> 3,47,697
function inr(x) {
  x = Math.round(x); const neg = x < 0; let s = String(Math.abs(x));
  if (s.length > 3) {
    let head = s.slice(0, -3); const tail = s.slice(-3), parts = [];
    while (head.length > 2) { parts.unshift(head.slice(-2)); head = head.slice(0, -2); }
    if (head) parts.unshift(head);
    s = parts.join(",") + "," + tail;
  }
  return (neg ? "-" : "") + s;
}
const lakh = (x) => String(+(x / 100000).toFixed(2));
const SUP = ["⁰", "¹", "²", "³", "⁴", "⁵"];
function mapSlide(S, cur, notes, nextT) { return H.unitMap(S, MAP, cur, notes, nextT); }

const decks = {};

// ======================================================================= Lecture 13
decks[13] = () => H.build("lecture-13-risks-and-challenges", "Lecture 13: Risks, problems and challenges", () => {
  const L = N.L13, S = "Lecture 13", R = Object.fromEntries(L.risks.map((r) => [r.id, r]));
  H.titleSlide(S, "The business case: what can go wrong?", 13,
    nt("Lecture 13, the first lecture of Unit IV: risks, return and regulation.",
       "Units I to III showed what blockchain is and what new business it can create.",
       "Unit IV asks the hard questions a manager asks before spending money.",
       "Today: find the risks, score them, and give each one an owner and an action."));
  H.hook(S, "What can go wrong at a Puja pandal?", "Rain?", "listed before building",
    [["fire", "hot"], ["rain"], ["crowd"]],
    "Good committees plan for trouble first. A blockchain project must too.",
    nt("Every Puja committee in Chinsurah or Chandannagar asks one question before the bamboo goes up: what can go wrong?",
       "Rain, fire, a crowd crush, a power cut. For each, someone is in charge: tarpaulin, fire buckets, volunteers, a generator.",
       "That habit has a business name: risk management.",
       "Today we do exactly this for a blockchain project."));
  H.trans(S, "From Lecture 12: big ideas, now hard questions", "Last time (Lecture 12)",
    "Big ideas for new business models.", "Today (Lecture 13)", "What can go wrong; how to manage it.",
    nt("In Lecture 12 we pulled together the innovation ideas of Unit III: tokens, ICOs, smart contracts.",
       "Ideas are cheap. Before a board spends money, it asks: what could go wrong, and how bad would it be?",
       "That question opens Unit IV. It runs through four lectures: risk, value, people, rules.",
       "The formal name of today's topic is the business case: risks, problems and challenges."));
  H.bigStat(S, "Why risk comes first", "5,13,774 ETH", "frozen for good in 587 Parity wallets by one code mistake (Nov 2017)",
    "A good idea with an unmanaged risk can still lose everything.",
    nt("Here is a real case. Parity made wallets for Ethereum. Many wallets shared one library contract (shared code on the chain).",
       "In November 2017 nobody had set up that library's owner. A user claimed it, then deleted it by mistake.",
       `Every wallet that used it froze: ${FK.parity.number}. No one can open them. So risk comes first in this unit.`,
       `Source: Parity Technologies' own postmortem (Nov 2017), read ${READ2}.`));
  H.definition(S, "Definition: a risk and its score",
    "Risk: an event that may happen and hurt the plan.",
    "Input", "Weavers type bag data on phones", "score\nL × I", "Output", `Wrong data: score ${R.R1.score}, ${R.R1.band}`,
    nt("One input, one output. Input: a plan step of our example business, the Ganga Jute Co-op: weavers type bag data on phones.",
       "Method: ask what can go wrong, then score it. L = likelihood (how likely, 1 to 5), I = impact (how bad, 1 to 5).",
       `Output: 'wrong data typed in' scores ${R.R1.L} × ${R.R1.I} = ${R.R1.score}, which is High.`,
       "The formal name is risk assessment with a likelihood-impact matrix."));
  H.outcomes(S, ["Identify risks", "Name risks, problems and challenges by family."], ["Apply a framework", "Score, own and act on a sample."], "4.1 and 4.2", "CO4");
  mapSlide(S, 0, nt("Unit IV has four lectures, all for CO4: evaluate risks, returns, people challenges, governance and rules.",
    "Lecture 13 risks, Lecture 14 value, Lecture 15 buy-in, Lecture 16 governance and law.",
    "One example business runs through all four: the Ganga Jute Co-op, 40 jute-bag weavers in Hooghly.",
    "At the end of Lecture 16 we give the co-op a go or no-go answer."), "First: the kinds of risk.");
  H.picture(S, "4-13-risk-families.png", "Five risk families: technical, business, legal, people, security, with one example each",
    nt("Five families of risk. Technical: a bug in the payment rule, the smart contract (a program on the chain).",
       "Business: partners will not join. Legal: the rules on tokens change. People: wrong data typed in.",
       "Security: lost keys, or a 51% attack (a majority of miners rewriting history).",
       "So the chain itself may run perfectly. Most trouble comes from around it."));
  H.cards(S, "Risk, problem, challenge: not the same", [["Risk", "May happen: lost key."],
    ["Problem", "Has happened: bad data."], ["Challenge", "Known hard job: partners."]],
    nt("A risk may happen: it has a likelihood. We manage it before it happens.",
       "A problem has already happened: we fix it now. A risk that happens becomes a problem.",
       "A challenge is a known hard job: getting partners on board is certain work, not a chance.",
       "The session plan names all three. Today's register lists risks; Lecture 15 takes the biggest challenge."),
    "Three risks are special to blockchain.", { num: true, hot: 0 });
  H.cards(S, "Three risks special to blockchain", [["Lost keys", "No reset button."],
    ["Code bugs", "The bug runs too."], ["51% attack", "Majority rewrites history."]],
    nt("Lost keys: a private key (a secret password) controls the coins. No bank can reset it.",
       "Code bugs: a smart contract runs exactly as written, bug included, on every node.",
       "51% attack: if one group controls most of the mining power, it can rewrite recent blocks.",
       `This really happened: Ethereum Classic suffered 51% attacks in August 2020 (${FK.etc51.number}).`),
    "And bad data in, bad data out.", { num: true, hot: 2 });
  H.picture(S, "4-13-real-failures.png", "Four real cases: Parity wallet bug 2017, Ethereum Classic 51% attack 2020, Mango Markets price feed 2022, QuadrigaCX fraud",
    nt("Four real cases, one per family. Parity wallets, November 2017: a code mistake froze the coins.",
       "Ethereum Classic, August 2020: a 51% attack; coins were spent twice. The DAO bug of 2016, from Lecture 11, is in the same family as Parity.",
       "Mango Markets, October 2022: a price feed was pushed up; more on the next slide. QuadrigaCX: a people risk, insider fraud.",
       `Amounts are as each source reports them, read ${READ} and ${READ2}. Links are in the unit's sources list.`));
  H.picture(S, "4-13-garbage-in.png", "Oracle risk: a price feed pushed up 13-fold; the smart contract believes it and lends against fake value",
    nt("An oracle is an outside data feed: a price, a temperature, a delivery scan. The chain cannot check the real world.",
       `Mango Markets, October 2022: a trader pushed the token's price feed up 13-fold in about 30 minutes; ${FK.mango.number}.`,
       "Every node agreed. The record was honest. The input was false. Garbage in, garbage out.",
       "For our co-op the same risk is a weaver typing the wrong weight or village. Source: CFTC press release 8647-23."));
  H.picture(S, "4-13-risk-steps.png", "Four steps: identify, score likelihood times impact, give an owner and action, watch and repeat",
    nt("The framework for today, in four steps. 1 Identify: list what can go wrong, family by family.",
       "2 Score: likelihood times impact, each 1 to 5, so the score runs from 1 to 25.",
       "3 Own and act: every risk gets one owner (a person, not a committee) and one action.",
       "4 Watch: re-score every month. The written result is a risk register."));
  H.picture(S, "4-13-risk-matrix.png", "Risk matrix with six co-op risks: wrong data 16 and exporter not joining 15 are high",
    nt("Six risks of the example co-op placed on the matrix. Across: impact. Up: likelihood.",
       `Two are in the red corner: ${R.R1.name} (${R.R1.score}) and ${R.R2.name} (${R.R2.score}). Bands: 15 or more High, 5 to 14 Medium, below 5 Low.`,
       `The 51% attack scores only ${R.R6.score}: the co-op's chain has known members, so the attack is unlikely.`,
       "Ask the class which they would fix first. (The top-right ones.)"));
  H.table(S, "Risk register: one owner, one action each", [["Risk", "L × I", "Owner", "Action"],
    ...L.risks.map((r) => [`${r.id} ${r.name}`, `${r.L} × ${r.I} = ${r.score}`, r.owner, r.action])],
    nt("This is the risk register of the example co-op: example numbers, made for teaching.",
       "Each row: the risk, its score, one owner and one action. The owner is named so nothing falls between chairs.",
       `Note R5: if token rules change, the co-op simply pays weavers in rupees by UPI, so the legal risk stays small.`,
       "In class: ask students to add one more risk and score it."),
    "example numbers", { colW: [3.0, 1.5, 1.8, 2.7], rowH: 0.45, fs: 14 });
  H.mathRows(S, "Worked example: score and act by hand", [
    ["R1 now", `L ${R.R1.L} × I ${R.R1.I} = ${R.R1.score}  → ${R.R1.band}`],
    ["action", `photo + supervisor check: L ${R.R1.L} → ${R.R1.L2}`],
    ["R1 after", `L ${R.R1.L2} × I ${R.R1.I2} = ${R.R1.score2}  → ${R.R1.band2}`, 20, true],
    ["R4 now", `L ${R.R4.L} × I ${R.R4.I} = ${R.R4.score}  → ${R.R4.band}`],
    ["R4 after", `key backup: ${R.R4.L2} × ${R.R4.I2} = ${R.R4.score2}  → ${R.R4.band2}`, 20, true]],
    nt("Do this on paper. R1, wrong data typed in: likelihood 4, impact 4, score 16, High.",
       `Action: each entry needs a photo of the bag and a supervisor check. Likelihood drops to ${R.R1.L2}; impact stays ${R.R1.I2}.`,
       `New score ${R.R1.score2}: Medium. R4, a weaver loses the phone key: a backup at the co-op office takes it from ${R.R4.score} to ${R.R4.score2}.`,
       "So most actions lower the chance, not the damage. Example numbers."),
    null, { lw: 1.6, step: 0.66 });
  H.picture(S, "4-13-risk-after.png", "After one action per risk the highest score falls from 16 to 10 and no risk is high",
    nt(`After one action per risk, every risk moves down. Highest score: ${L.max_before} before, ${L.max_after} after.`,
       `High risks: ${L.n_high} before, ${L.n_high_after} after. The arrows point down because actions lower the likelihood.`,
       "The formal name is residual risk: the risk left after the action.",
       "Keep these two numbers, 16 and 10. Lecture 14 uses them in the go / no-go decision."));
  H.codeSlide(S, "Python: rank the risks", L.py,
    nt("A short calculator, not blockchain code: it sorts the register by score. Real output, captured by running it.",
       "Each risk is a pair: likelihood and impact. band() turns a score into High, Medium or Low.",
       "sorted(... -score) puts the biggest risk first, so the team starts at the top of the list.",
       "Same numbers as the matrix and the register. Example numbers."));
  H.bigStat(S, "When the risk list misses a risk", "CAD 169 million", `QuadrigaCX: ${FK.quadriga.number.split(";")[0]} lost money`,
    "Many blamed lost keys. The official review found insider fraud: a people risk nobody watched.",
    nt("Now a case where the method failed. QuadrigaCX was a Canadian crypto exchange. After its co-founder died, clients could not get their money.",
       "The story was 'the keys died with him'. The Ontario Securities Commission review (2020) found most of the loss came from his fraud.",
       "A register is only as good as its list. Insider risk (one person with all the keys and no checks) was not managed.",
       `So always list people risks, and never let one person hold every key. Source: osc.ca, read ${READ}.`));
  H.bridge(S, "Lecture 14: Assessing business value", `Risks are scored (top score ${L.max_before}, then ${L.max_after}). Next: is the value worth the risk?`,
    nt("Today we found, scored and acted on the risks of the co-op.",
       "Next lecture we put rupees on the other side: what does the project give back, and when?",
       "Then we weigh risk against value and say go, pilot first, wait or no-go.",
       "Homework: list three risks of a college certificate system on a blockchain, with L and I."));
  H.threeThings(S, [["Five families", "Tech, business, legal, people, security."], ["Score = L × I", "15 or more is High."],
    ["Owner + action", "One each; re-score monthly."]],
    nt("Ask three students to say one each in their own words.",
       "1: five families of risk; most trouble is around the chain, not in it.",
       "2: score = likelihood times impact, each 1 to 5; 15 or more is High.",
       "3: every risk needs one owner and one action, and the list is checked again every month."));
  H.mcq(S, 1, "A weaver's phone holding the only private key is lost. Which risk family is this?", ["Legal", "Business", "Security", "Technical"], 2,
    nt("Answer: C. Losing a private key is a security risk: nobody can reset it.",
       "A, legal, is about laws and rules changing.",
       "B, business, is about partners, prices and markets.",
       "D, technical, is about bugs and software; the software worked, the key was lost."));
  H.mcq(S, 2, "A risk has likelihood 3 and impact 5. What are its score and band?", ["8, Medium", "15, Medium", "5, Low", "15, High"], 3,
    nt("Answer: D. Score = 3 × 5 = 15, and 15 or more is High.",
       "A adds instead of multiplying: 3 + 5 = 8.",
       "B has the right score but the wrong band; the High band starts at 15.",
       "C uses only the impact."));
  H.mcq(S, 3, "Mango Markets (2022) lost over USD 110 million mainly because…", ["of a 51% attack", "a false price feed was believed", "a private key was lost", "tax rules changed"], 1,
    nt("Answer: B. A price feed (oracle) was pushed up 13-fold and the smart contract believed it.",
       "A: no mining majority rewrote blocks; the chain worked normally.",
       "C: no key was lost; the attacker used his own accounts.",
       "D: no rule change was involved."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ", parts on risk"], ["Kaushik", BOOKS.kaushik + ", security chapter"],
    ["Narayanan", BOOKS.narayanan + ", mining and attacks"]],
    `Parity postmortem (Nov 2017); CFTC press release 8647-23 (Mango Markets); Ontario Securities Commission QuadrigaCX report; The Block on Ethereum Classic (article 6 Aug 2020) and The DAO (article 18 Jun 2026); read ${READ}–${READ2}. Co-op risks are example numbers.`,
    nt("Furlonger and Uzureau write for managers: read their parts on risk before Lecture 14.",
       "Kaushik is the session-plan text book; its security material covers keys and attacks.",
       "Narayanan's chapter on mining explains the 51% attack in plain steps.",
       "Every real case on the slides has its source in the unit's sources list."));
});

// ======================================================================= Lecture 14
decks[14] = () => H.build("lecture-14-business-value", "Lecture 14: Assessing business value", () => {
  const L = N.L14, R = N.L13, S = "Lecture 14";
  H.titleSlide(S, "Is it worth it? Assessing business value", 14,
    nt("Lecture 14 of Unit IV: assessing the likely business value of a blockchain project.",
       "Four simple methods anyone can do by hand: cost vs saving, payback, NPV and a value scorecard.",
       "Then we weigh risk against value and decide: go, pilot first, wait or no-go.",
       "No finance background is needed. A calculator is enough."));
  H.hook(S, "Would you buy a ₹6 lakh loom?", "₹6 lakh?", "a new machine for a jute workshop",
    [["cost"], ["saving a year"], ["years to get it back", "hot"]],
    "Every owner asks: how soon does the money come back?",
    nt("Picture a small jute workshop in Hooghly. A salesman offers a new loom for ₹6 lakh.",
       "The owner does not ask about the motor. She asks: how much will I save each year, and when do I get my ₹6 lakh back?",
       "A blockchain project faces exactly the same question from a board.",
       "Today we answer it with numbers."));
  H.trans(S, "From Lecture 13: risks scored, now value", "Last time (Lecture 13)",
    `Risks scored: top score ${R.max_before}, then ${R.max_after}.`, "Today (Lecture 14)", "Is the value worth the risk?",
    nt(`Last time we scored the co-op's risks. The top score fell from ${R.max_before} to ${R.max_after} after actions.`,
       "A risk list alone cannot say yes or no. We need the other side of the scale: value.",
       "Today we put rupees on that side, then weigh the two.",
       "The formal name is value assessment, then a go / no-go decision."));
  H.cards(S, "Why value is checked by hand", [["Leaders ask", "'When is it back?'"],
    ["Buzzwords mislead", "Not a benefit."], ["Simple wins", "Four methods, one page."]],
    nt("Why this lecture? One: every leader asks when the money comes back. You must answer in one line.",
       "Two: 'blockchain' sounds modern. A modern word is not a saving. Only numbers show a benefit.",
       "Three: the methods are simple. Payback, NPV and a scorecard fit on one sheet of paper.",
       "These are the same methods used for any machine or software purchase."),
    "Definition first.", { num: true, hot: 1 });
  H.definition(S, "Definition: business value",
    "Business value: what a project gives back for its cost.",
    "Input", "Costs and yearly benefits", "compare", "Output", `Payback ${L.payback} years`,
    nt(`One input, one output. Input: the co-op's costs (₹${inr(L.setup)} once, ₹${inr(L.run)} a year) and benefits (₹${inr(L.benefit)} a year).`,
       "Method: compare what goes out with what comes back, year by year.",
       `Output: the money comes back in ${L.payback} years. That one number is the payback period.`,
       "Value is not only money: time saved and trust also count. We score those too."));
  H.outcomes(S, ["Apply value methods", "Payback, NPV and a value scorecard."], ["Weigh risk vs value", "Decide go, pilot, wait or no-go."], "4.3 and 4.4", "CO4");
  mapSlide(S, 1, nt("Unit IV map. Lecture 13 (grey) found the risks. Today, Lecture 14 in red: value.",
    "Lecture 15: people and leaders. Lecture 16: governance and law.",
    "The co-op example runs through all four.",
    "By the end of today the co-op gets its first go / no-go answer."), "Four methods, in order.");
  H.cards(S, "Four ways to judge value", [["Cost vs saving", "Out vs in."], ["Payback", "Years to recover."],
    ["NPV", "Savings in today's rupees."], ["Scorecard", "What money misses."]],
    nt("Four methods, from simplest to richest. Cost vs saving: what goes out and what comes in each year.",
       "Payback: how many years until the set-up cost is back.",
       "NPV (net present value): savings in later years are worth less today, so we shrink them.",
       "Scorecard: things money misses, like buyer demand and partner readiness."),
    "Start with one year.", { num: true, hot: 0 });
  H.picture(S, "4-14-cost-benefit.png", "Benefit 4 lakh a year from premium, paperwork and disputes against running cost 1.5 lakh; net 2.5 lakh",
    nt(`The co-op sells ${inr(L.bags)} bags a year. Shops abroad pay ₹${L.premium} more per bag for proven origin: ₹${inr(L.bags * L.premium)}.`,
       `Less paperwork saves ₹${inr(L.benefits["Less paperwork"])}; fewer disputes save ₹${inr(L.benefits["Fewer disputes"])}. Total benefit ₹${inr(L.benefit)} a year.`,
       `Running cost: hosting, support, data checks, ₹${inr(L.run)} a year. Net saving ₹${inr(L.net)}.`,
       `The one-time set-up cost is ₹${inr(L.setup)}. Example numbers.`));
  H.cards(S, "Value is not only money", [["Time saved", "Hours, not days."],
    ["Trust gained", "Buyers check proof."], ["Fewer fights", "One shared record."]],
    nt("A value check counts more than rupees. Time saved: a buyer's question answered in hours, not days.",
       "Trust gained: shops abroad can check the proof of origin themselves, so they order again.",
       "Fewer fights: when everyone sees the same record, a dispute ends faster.",
       `You met Walmart's mango trace in Lecture 4: about 7 days down to 2.2 seconds. Later today the scorecard gives such gains a number.`),
    "When does the money come back?", { num: true, hot: 0 });
  H.picture(S, "4-14-payback.png", "Cumulative money back crosses zero at 2.4 years",
    nt(`Payback = one-time cost ÷ net saving per year = ${inr(L.setup)} ÷ ${inr(L.net)} = ${L.payback} years.`,
       `The line starts at minus ₹${lakh(L.setup)} lakh and climbs ₹${lakh(L.net)} lakh each year.`,
       `It crosses zero at ${L.payback} years: after that every rupee is profit.`,
       "One weakness: payback ignores what happens after the crossing, and treats a rupee in year 5 like a rupee today."));
  H.picture(S, "4-14-npv.png", "Each year's 2.5 lakh saving is worth less today; the five add to 9.48 lakh and NPV is 3.48 lakh",
    nt(`A rupee next year is worth less than a rupee today: today's rupee could earn ${L.rate * 100}% in a bank. That ${L.rate * 100}% is our stated rate.`,
       "So each year's saving is divided by 1.1 once for each year of waiting (the red discount factors).",
       `Sum of 'worth today' is ₹${inr(L.pv.reduce((a, b) => a + b, 0))}. Minus the set-up cost gives NPV = ₹${inr(L.npv)}.`,
       "NPV above zero: the project gives back more than it costs, even after waiting is counted."));
  H.mathRows(S, "Worked example: NPV by hand at 10%", [
    ...L.pv.map((p, i) => [`year ${i + 1}`, `${inr(L.net)} ÷ 1.1${SUP[i + 1]} = ${inr(p)}`]),
    ["NPV", `−${inr(L.setup)} + ${inr(L.pv.reduce((a, b) => a + b, 0))} = ${inr(L.npv)}`, 19, true]],
    nt(`Do this on paper with a calculator. Year 1: ${inr(L.net)} ÷ 1.1 = ${inr(L.pv[0])}.`,
       `Year 2: divide by 1.1 twice (1.21): ${inr(L.pv[1])}. Keep going to year 5.`,
       `Add the five and subtract the set-up cost: NPV = ₹${inr(L.npv)}.`,
       "A different rate gives a different NPV, so always state the rate you used. Example numbers."),
    null, { lw: 1.4, step: 0.6, fs: 19 });
  H.picture(S, "4-14-scorecard.png", "Value scorecard: buyers want proof 4, saves money 3, partners ready 2, rules clear 4; score 65 of 100",
    nt("Money is not everything. The scorecard has four questions, each scored 1 (poor) to 5 (strong), with a weight.",
       `Working: 30×4 + 25×3 + 25×2 + 20×4 = ${L.value_score * 5} out of 500; divide by 5: ${L.value_score} out of 100.`,
       "Weakest line: partners ready, only 2. The exporter and shops are not yet signed up.",
       "That weak line is the topic of Lecture 15. Weights and scores are example numbers."));
  H.picture(S, "4-14-risk-value-grid.png", "Go / no-go grid: value high and risk high gives pilot first; after actions the co-op moves to go",
    nt(`Now weigh risk against value. Value is high when NPV is above 0, payback is within ${L.years} years and the score is 60 or more.`,
       `Risk is high when any risk scores 15 or more. Before actions the co-op's top risk is ${R.max_before}: value high, risk high, so ${L.dec_before}.`,
       `After actions the top risk is ${R.max_after}: value high, risk not high, so ${L.dec_after}.`,
       "Value low and risk low: WAIT and gather facts. Value low and risk high: NO-GO. This rule is a teaching example."));
  H.codeSlide(S, "Python: payback and NPV", L.py,
    nt("A short calculator, not blockchain code: payback and NPV for the co-op. Real output, captured by running it.",
       "net = benefit − running cost. Payback = set-up ÷ net. The code prints money in lakh, so the numbers stay short.",
       "The loop adds each year's saving divided by 1.1 to the power of the year: later money is worth less.",
       `It prints ${lakh(L.net)} lakh (₹${inr(L.net)}), ${L.payback} years and ${lakh(L.npv)} lakh (₹${inr(L.npv)}): the same as our hand working.`));
  H.picture(S, "4-14-interactive.png", "Interactive page: value inputs and risk sliders give net saving, payback, NPV, score and the decision",
    nt("Open the file 4-14-risk-value-interactive.html in any browser. It needs no internet.",
       "Left: type the costs and benefit, and move the risk sliders. Right: payback, NPV, score and the decision update at once.",
       `Try it in class: move risk 1 back to likelihood 4, impact 4. The decision turns to ${L.dec_before}.`,
       "Its maths was checked against Python for three cases."));
  H.picture(S, "4-14-no-premium.png", "Without the price premium, net saving is 10,000 a year and payback takes 60 years",
    nt("Here the method itself can fail. Every number above rests on one guess: that shops pay ₹10 more per bag.",
       `If they pay nothing extra, net saving falls to ₹${inr(L.net0)} a year. Payback becomes ${L.payback0} years; NPV ₹${inr(L.npv0)}.`,
       "The method gave a confident answer from a weak guess. That is how many projects fail on paper first.",
       "The fix is to test the biggest guess with real buyers before spending. Example numbers."));
  H.bigStat(S, "Real case: the value test said no", "7 banks", "tested blockchain payments with Canada's central bank (Project Jasper, 2017)",
    "Finding: 'unlikely to match the efficiency and net benefits of a centralized system'.",
    nt("Here is a real value test. In Project Jasper, the Bank of Canada, Payments Canada, R3 and seven banks built a test payment system on a blockchain.",
       "They compared its value with the normal central system the banks already use. On 25 May 2017 they said the blockchain alone would not beat it.",
       "This is a good result, not a shame: a cheap test stopped a costly build. Australia's stock exchange, ASX, learned it late (Lecture 6): it wrote off its blockchain project in 2022.",
       `Source: Payments Canada news release, 25 May 2017 (payments.ca), read ${READ2}.`));
  H.bridge(S, "Lecture 15: Winning buy-in", "The weakest score was 'partners ready' (2 of 5). Next: bringing people and leaders on board.",
    nt("Today the numbers said GO, but only after actions, and with a weak score for partner readiness.",
       "Numbers do not sign contracts. People do.",
       "Next lecture: who gains, who loses, and how to win senior leadership support.",
       "Homework: compute the payback for a ₹2 lakh software that saves ₹50,000 a year net."));
  H.threeThings(S, [["Payback", "Set-up ÷ net saving per year."], ["NPV", "Later rupees shrunk; above 0 is good."],
    ["Weigh both", "Value high, risk high: pilot first."]],
    nt("Ask three students to say one each in their own words.",
       `1: payback = one-time cost ÷ net saving a year; the co-op's is ${L.payback} years.`,
       `2: NPV shrinks later savings at a stated rate; the co-op's is ₹${inr(L.npv)} at 10%.`,
       "3: never decide on value alone: high value with a high risk means pilot first."));
  H.mcq(S, 1, "Set-up costs ₹6 lakh and the net saving is ₹2 lakh a year. What is the payback period?", ["2 years", "3 years", "12 years", "8 years"], 1,
    nt("Answer: B. Payback = 6 lakh ÷ 2 lakh a year = 3 years.",
       "A uses the yearly saving as the answer.",
       "C multiplies instead of dividing.",
       "D adds the two numbers."));
  H.mcq(S, 2, "In NPV, why does a saving in year 5 count for less than the same saving in year 1?", ["Later rupees are worth less today", "Running costs are counted twice", "Tax is removed first", "The scorecard lowers it"], 0,
    nt("Answer: A. A rupee today can earn interest, so a later rupee is worth less now.",
       "B: running cost is subtracted once, in the net saving.",
       "C: our simple NPV has no tax step.",
       "D: the scorecard is a separate method and does not change NPV."));
  H.mcq(S, 3, "Value is high and the highest risk score is 16. On our grid, the decision is…", ["GO", "NO-GO", "WAIT", "PILOT FIRST"], 3,
    nt("Answer: D. Value high with a risk of 15 or more means pilot first.",
       "A, GO, needs the risk below 15.",
       "B, NO-GO, is for low value with high risk.",
       "C, WAIT, is for low value with low risk."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ", parts on business value"], ["Kaushik", BOOKS.kaushik + ", applications chapters"],
    ["Hegadekatti", BOOKS.hegadekatti + ", use cases"]],
    `Payments Canada, Project Jasper results, 25 May 2017 (read ${READ2}); LF Decentralized Trust, Walmart case study; ASX CHESS announcement, 17 Nov 2022 (read ${READ}). Co-op costs, benefits, scores and the decision rule are example numbers.`,
    nt("Furlonger and Uzureau explain where blockchain value really comes from, with business cases.",
       "Kaushik (the text book) and Hegadekatti give many application examples to practise scoring.",
       "The Project Jasper news release is short; read the Bank of Canada's own words.",
       "Try the interactive page at home with your own project idea."));
});

// ======================================================================= Lecture 15
decks[15] = () => H.build("lecture-15-buy-in-and-leadership", "Lecture 15: Buy-in and leadership support", () => {
  const L = N.L15, V = N.L14, S = "Lecture 15", P = L.pilot;
  const st = Object.fromEntries(L.stake.map((s) => [s.name, s]));
  H.titleSlide(S, "Winning people: buy-in and leadership support", 15,
    nt("Lecture 15 of Unit IV: organisational challenges of putting blockchain to work.",
       "The technology may be ready; the people may not be. Today is about people.",
       "Two ideas: stakeholder buy-in, and senior leadership support.",
       "Tools: a power-interest map, a pilot, and a one-page pitch."));
  H.hook(S, "Who fights when the price gap is seen?", "Middleman?", "a wholesale trader at a Kolkata market",
    [["buys low"], ["sells high"], ["price gap hidden", "hot"]],
    "Show the price gap, and the trader may fight the change.",
    nt("At a Kolkata wholesale market a trader buys from farmers and sells to shops. Nobody sees both prices.",
       "Now imagine a shared record that shows both prices to everyone. The farmer smiles. The trader may not.",
       "That is the biggest people problem of blockchain: it makes hidden things visible.",
       "Today: how to bring such people on board, or at least not have them block the project."));
  H.trans(S, "From Lecture 14: numbers said go, now people", "Last time (Lecture 14)",
    `Value: ${V.dec_after} after actions. Weakest: partners ready.`, "Today (Lecture 15)", "Bring partners and leaders on board.",
    nt(`Last lecture the co-op scored payback ${V.payback} years and NPV ₹${inr(V.npv)}: ${V.dec_after} after actions.`,
       "But its weakest score was 'partners ready': 2 out of 5.",
       "Numbers do not sign contracts. Today we work on that weak line.",
       "The formal names are stakeholder buy-in and senior leadership support (ILO 4.5 and 4.6)."));
  H.cards(S, "Why people decide success", [["Nobody uses it", "Then it is worth zero."],
    ["Some lose", "Hidden margins become visible."], ["Leaders fund", "No sponsor, no money."]],
    nt("Why this lecture? One: a shared ledger nobody types into is an empty book.",
       "Two: blockchain shows things some people prefer hidden, like margins and delays. They may resist.",
       "Three: projects need money, staff time and cover when trouble comes. Only senior leaders give those.",
       "Many blockchain pilots stopped not for technical reasons but for these."),
    "Definition first.", { num: true, hot: 1 });
  H.definition(S, "Definition: stakeholder buy-in",
    "Buy-in: the people who matter agree to support and use the system.",
    "Input", "Six stakeholder groups", "map\npower ×\ninterest", "Output", "Who to manage closely",
    nt("A stakeholder is anyone the change touches: the board, the exporter, shops, weavers, the secretary, the bank.",
       "Input: the six groups of our example co-op. Method: place each on a map of power and interest.",
       `Output: who to manage closely (the co-op board), who to keep satisfied (the exporter, shops), and so on.`,
       "Buy-in means they agree and act. Silence is not buy-in."));
  H.outcomes(S, ["Explain buy-in", "Why stakeholders and leaders decide success."], ["Plan for support", "Map people; pitch with pilot proof."], "4.5 and 4.6", "CO4");
  mapSlide(S, 2, nt("Unit IV map. Lecture 13 risks and Lecture 14 value are done (grey). Today, Lecture 15: buy-in.",
    "Lecture 16 closes the unit with governance and the law.",
    "The co-op is still our example: 40 weavers, one exporter, shops abroad.",
    "Today the co-op's weakest line, partner readiness, gets a plan."), "First: who gains and who loses.");
  H.picture(S, "4-15-gain-lose.png", "Weavers and shops gain from a shared record; the Kolkata exporter may lose a hidden margin",
    nt("The co-op's chain: weavers in Hooghly, an exporter in Kolkata, shops abroad. A shared record shows who made each bag and what was paid.",
       "Weavers gain: they see fair pay on time. Shops gain: proof of origin without paperwork.",
       "The exporter may lose: the price gap becomes visible. And the exporter has the power to say no.",
       "Rule: find the person who may lose before you announce anything. Example business."));
  H.picture(S, "4-15-power-interest.png", "Power-interest map: board manage closely, exporter and shops keep satisfied, weavers and secretary keep informed, bank monitor",
    nt("Across: power, can this person stop or start the project? Up: interest, how much does it touch them? Both 1 to 10.",
       `Top right, manage closely: the co-op board (${st["Co-op board"].power}, ${st["Co-op board"].interest}). Bottom right, keep satisfied: exporter and shops.`,
       "Top left, keep informed: weavers and the secretary. Bottom left, monitor: the local bank.",
       "Red dots may lose. The danger is a red dot on the right: high power, may lose. Scores are example numbers."));
  H.table(S, "The co-op's stakeholder map in one table", [["Stakeholder", "Power", "Interest", "Gains or loses", "Box"],
    ...L.stake.map((s) => [s.name, String(s.power), String(s.interest), s.side + ": " + s.why, s.quad])],
    nt("Same map as a table: power and interest from 1 to 10, what each gains or loses, and the box.",
       "The two who may lose are the exporter (price gap visible) and the secretary (more data work at first).",
       "The secretary has little power but does the daily work: a quiet loser can kill a system by not using it.",
       "Example numbers, made for teaching."),
    "example numbers", { colW: [1.9, 0.9, 1.0, 3.4, 1.8], rowH: 0.45, fs: 13 });
  H.codeSlide(S, "Python: put each stakeholder in a box", L.py,
    nt("A short calculator, not blockchain code: it places each stakeholder in a box. Real output, captured by running it.",
       "box() uses a cut at 6: power 6 or more is high; interest 6 or more is high.",
       "The loop prints each name with its box: the same as the map.",
       "Change the exporter's interest to 7 and run it again: the exporter moves to 'Manage closely'."));
  H.cards(S, "What each box needs from you", [["Manage closely", "Meet often; decide together."], ["Keep satisfied", "Updates; protect their gain."],
    ["Keep informed", "Train; show benefit."], ["Monitor", "Light touch."]],
    nt("Manage closely: the co-op board. Meet every week, decide together.",
       "Keep satisfied: the exporter and shops. Short, regular updates; make sure they keep a gain.",
       "Keep informed: weavers and the secretary. Training sessions in Bengali, and show them their benefit.",
       "Monitor: the local bank. A note each quarter is enough."),
    "Now: the exporter.", { num: true, hot: 1, headH: 0.8 });
  H.cards(S, "Turning a possible loser into a supporter", [["Their fear", "Margin becomes visible."],
    ["Their gain", "Faster orders; fewer disputes."], ["The offer", "A paid role checking shipments."]],
    nt("Listen first: the exporter fears that shops will see the margin and squeeze it.",
       "Show what they keep: proof of origin brings more orders, and disputes about shipments fall.",
       "Make an offer: a paid role as the party who checks and signs each shipment on the chain.",
       "This is example thinking for our example business; real talks need real numbers."),
    "Buy-in comes in steps.", { num: true, hot: 0 });
  H.picture(S, "4-15-buyin-steps.png", "Five steps to buy-in: map, listen, pilot, pitch, sponsor",
    nt("Buy-in is built, not announced. Five steps.",
       "Map who gains and who loses. Listen to the ones who may lose, before anything is public.",
       "Pilot: small, cheap and measured. Pitch: one page with the pilot's proof.",
       "Sponsor: one senior leader who owns the project and gives money, time and cover."));
  H.picture(S, "4-15-pilot.png", "Pilot results: answer time 72 hours to 0.5, disputes 4 to 1, weavers paid on time 60% to 95%",
    nt(`The pilot: ${P.weavers} weavers, ${P.months} months, ${P.bags} bags. Before and after on three measures.`,
       `Time to answer a buyer's 'where was this made?': ${P.rows[0][1]} hours before, ${P.rows[0][2]} hour in the pilot.`,
       `Disputes about a shipment: ${P.rows[1][1]} to ${P.rows[1][2]}. Weavers paid within 7 days: ${P.rows[2][1]}% to ${P.rows[2][2]}%.`,
       "Leaders believe measured results more than promises. Example numbers; a real pilot measures its own."));
  H.mathRows(S, "Worked example: the pilot is the cheap test", [
    ["pilot cost", `₹${inr(L.pilot_cost)}`], ["full cost", `₹${inr(V.setup)}`],
    ["share", `${inr(L.pilot_cost)} ÷ ${inr(V.setup)} = ${Math.round(100 * L.pilot_cost / V.setup)}%`, 20, true],
    ["weavers", `${P.weavers} of 40 = ${(100 * P.weavers / 40).toFixed(1)}% of the co-op`],
    ["answer time", `${P.rows[0][1]} h → ${P.rows[0][2]} h`]],
    nt(`Do this on paper. The pilot costs ₹${inr(L.pilot_cost)}; the full system ₹${inr(V.setup)}.`,
       `So the pilot risks only ${Math.round(100 * L.pilot_cost / V.setup)}% of the money, with ${(100 * P.weavers / 40).toFixed(1)}% of the weavers.`,
       "If it fails, the loss is small. If it works, leaders get proof they can check.",
       "Example numbers."),
    null, { lw: 1.9, step: 0.66 });
  H.picture(S, "4-15-pitch.png", "One-page pitch: problem, idea, proof from the pilot, money, and the ask",
    nt("The pitch to senior leadership fits on one page: five boxes a busy leader reads in two minutes.",
       "Problem, idea, proof (the pilot's numbers), money (cost, payback, NPV from Lecture 14), and the ask.",
       "The ask is specific: approve phase 2 for all 40 weavers, by the next board meeting.",
       "Senior leadership support means a sponsor who says yes, funds it and defends it. Example numbers."));
  H.bigStat(S, "Real case: big names, not enough support", "2016 → 2022", "B3i, the insurers' blockchain group (Allianz, Munich Re, Swiss Re…), then insolvency",
    "In its own words: 'not sufficient support to continue'.",
    nt("Here is a real case. B3i began in 2016 when five big insurers (Aegon, Allianz, Munich Re, Swiss Re, Zurich) teamed up to try blockchain.",
       "Ten more joined in 2017. A company, B3i Services AG, was set up in Zurich in 2018; by 2020 about 20 insurers had put in money.",
       "Then its funding rounds failed. In July 2022 it stopped work and filed for insolvency: 'not sufficient support to continue'. Swiss Re's finance chief: 'we did not see the volumes in the demand'.",
       `The lesson: owners are not users; buy-in means daily use. Shipping's TradeLens closed the same way (Lecture 11). Source: Insurance Journal, 29 Jul 2022, read ${READ2}.`));
  H.bridge(S, "Lecture 16: Governance and the law", "Partners on board. Next: who decides inside the group, and what India's law says.",
    nt("Today we mapped people, won over the exporter on paper, ran a pilot and wrote a pitch.",
       "Once several partners share one chain, they need rules: who decides upgrades, who may join, how fights end.",
       "And outside the group sits the law of the land. Lecture 16 covers both and closes Unit IV.",
       "Homework: draw a power-interest map for a college certificate blockchain."));
  H.threeThings(S, [["Map people", "Power × interest; who gains, who loses."], ["Pilot first", "Small, cheap, measured proof."],
    ["One sponsor", "A leader who funds and defends it."]],
    nt("Ask three students to say one each in their own words.",
       "1: map every stakeholder by power and interest, and mark who may lose.",
       "2: a small pilot gives leaders proof, not promises.",
       "3: senior leadership support means one sponsor who gives money, time and cover."));
  H.mcq(S, 1, "A stakeholder has high power but low interest. Which box of the map?", ["Manage closely", "Monitor", "Keep informed", "Keep satisfied"], 3,
    nt("Answer: D. High power with low interest means keep satisfied.",
       "A, manage closely, needs high power and high interest.",
       "B, monitor, is for low power and low interest.",
       "C, keep informed, is for low power and high interest."));
  H.mcq(S, 2, "What evidence best wins a senior leader's support?", ["A long technical manual", "Measured pilot results", "A list of buzzwords", "A promise of 100% savings"], 1,
    nt("Answer: B. Measured pilot results are proof a leader can check.",
       "A: leaders rarely read manuals; it shows no business result.",
       "C: buzzwords are not benefits.",
       "D: a promise is not proof, and 100% savings is not believable."));
  H.mcq(S, 3, "B3i, the insurers' blockchain group, stopped in 2022 mainly because…", ["members gave too little support", "of a 51% attack", "of a tax on tokens", "of a smart-contract bug"], 0,
    nt("Answer: A. B3i said there was not sufficient support to continue; its funding rounds failed.",
       "B: no attack was reported.",
       "C: no tax rule was involved.",
       "D: the end was not due to a bug; it was a buy-in problem."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ", parts on leading change"], ["Kaushik", BOOKS.kaushik + ", applications chapters"],
    ["Jacobs", BOOKS.jacobs + ", business uses"]],
    `Insurance Journal, 29 Jul 2022 (B3i), read ${READ2}; Maersk press release, 29 Nov 2022 (TradeLens), read ${READ}. Co-op stakeholders, scores, pilot and pitch are example numbers.`,
    nt("Furlonger and Uzureau discuss how organisations take up blockchain, with many leadership examples.",
       "Kaushik and Jacobs give use cases you can map with power and interest.",
       "The Insurance Journal report on B3i is short and worth reading in full.",
       "Bring your own power-interest map to Lecture 16."));
});

// ======================================================================= Lecture 16
decks[16] = () => H.build("lecture-16-governance-and-regulation", "Lecture 16: Governance and regulation", () => {
  const L = N.L16, T = L.tax, S = "Lecture 16", V = N.L14, R = N.L13;
  H.titleSlide(S, "Who decides, and what does the law say?", 16,
    nt("Lecture 16, the last lecture of Unit IV: shared governance models and the regulatory environment.",
       "Governance is the rulebook inside a group that shares one chain. Regulation is the law of the land outside it.",
       `India first: tax, anti-money-laundering registration, the digital rupee and the national framework, as read on ${READ}.`,
       "We end with the Unit IV wrap-up and the co-op's final answer."));
  H.hook(S, "Who decides at the Puja committee?", "Who decides?", "budget, members and quarrels",
    [["who joins"], ["who changes rules"], ["who settles fights", "hot"]],
    "Every shared effort needs written rules. A shared ledger needs them most.",
    nt("Think of your para's Puja committee. Who decides the budget? Who may join the committee? Who settles a quarrel?",
       "Good committees write these down. Bad ones fight every year.",
       "A blockchain shared by many companies is a committee with a computer. It needs the same three answers.",
       "Then there is the police and the tax office: the law outside the committee."));
  H.trans(S, "From Lecture 15: partners in, now the rules", "Last time (Lecture 15)",
    "Partners and leaders on board.", "Today (Lecture 16)", "Rules inside the group, and the law outside.",
    nt("Last time we won partners and a sponsor for the co-op's chain.",
       "Now several organisations share one ledger. Who may change it? Who may join? What if two disagree?",
       "And what does Indian law say about crypto tokens and blockchain?",
       "The formal names are shared governance models (ILO 4.7) and the regulatory environment (ILO 4.8)."));
  H.picture(S, "4-16-three-questions.png", "Governance answers three questions: who decides upgrades, who may join, how disputes are settled",
    nt("Why this topic? Because a shared chain has no single boss. Three questions must be answered before the first block.",
       "Who decides upgrades, meaning changes to the software rules?",
       "Who may join as a member or run a node? How are disputes settled?",
       "No written answer means a fight later, exactly as in a committee."));
  H.definition(S, "Definition: governance",
    "Governance: agreed rules for deciding, joining and settling disputes.",
    "Input", "Shop B wants an upgrade", "board\nvote", "Output", `${L.upgrade_need} of ${L.seats} yes: passes`,
    nt("One input, one output. Input: in the co-op's chain, Shop B asks for a software upgrade.",
       `Method: the board of ${L.seats} members votes, as the written rules say.`,
       `Output: ${L.upgrade_need} of ${L.seats} vote yes, so the upgrade passes. Without the rule, nobody knows if 3 votes are enough.`,
       "The formal name is on-chain or off-chain governance; ours is a written board rule (off-chain). Example numbers."));
  H.outcomes(S, ["Compare governance models", "Public, consortium, founder-led."], ["Read the rules", "India first; one global example."], "4.7 and 4.8", "CO4");
  mapSlide(S, 3, nt("Unit IV map. Lectures 13 to 15 are done: risks, value, buy-in.",
    "Today, Lecture 16 in red: governance and rules, and the Unit IV wrap-up.",
    "After today the co-op gets its final answer.",
    "Next lecture starts Unit V, the future of blockchain."), "Three models of governance.");
  H.table(S, "Three governance models, three answers", [["Model", "Who upgrades?", "Who joins?", "Disputes?"],
    ["Open / public", "nodes adopt or refuse new software", "anyone", "no judge; a fork"],
    ["Consortium", `board vote, ${L.upgrade_need} of ${L.seats}`, `board vote, ${L.join_need} of ${L.seats}`, `board, within ${L.dispute_days} days`],
    ["Founder-led", "the founding company", "whom the founder allows", "the founder's terms"]],
    nt("Open or public chains, like Bitcoin: anyone may join; an upgrade happens only if node operators choose to run the new software.",
       `Consortium, like our co-op: known members and a board. Upgrade ${L.upgrade_need} of ${L.seats} votes, join ${L.join_need} of ${L.seats}, disputes settled by the board within ${L.dispute_days} days (example numbers).`,
       "Founder-led: one company built it and makes the rules. Fast, but members must trust that company.",
       "None is best for everything. The job decides."),
    "Each model fits a different job.", { colW: [1.8, 2.7, 2.2, 2.3], rowH: 0.62, fs: 15 });
  H.cards(S, "Which model fits which job", [["Public", "Open to all; slow to change."], ["Consortium", "Known members; board decides."],
    ["Founder-led", "Fast; trust one company."]],
    nt("Public: best when nobody should be in charge, like a global currency. Changes are slow and can split the chain.",
       "Consortium: best for a group of known businesses, like our co-op, its exporter, shops and bank.",
       "Founder-led: best for a quick start; the risk is that members depend on one company.",
       "Many consortium projects begin founder-led and move to a board later."),
    "Our co-op chooses a consortium.", { num: true, hot: 1 });
  H.picture(S, "4-16-board-vote.png", "Co-op consortium board of five: an upgrade needs 4 yes votes, joining 3, disputes decided within 30 days",
    nt(`The co-op's consortium board has ${L.seats} seats: ${L.board.join(", ")}.`,
       `Written rules: an upgrade needs ${L.upgrade_need} yes votes, a new member needs ${L.join_need}, a dispute is decided within ${L.dispute_days} days.`,
       "A higher bar for upgrades protects members from a change they did not want.",
       "Example numbers: a real consortium writes these into its members' agreement."));
  H.picture(S, "4-16-bitcoin-cash-fork.png", "Bitcoin block-size dispute: on 1 Aug 2017 Bitcoin Cash split off with 8 MB blocks; Bitcoin kept 1 MB",
    nt("Now a case where public governance failed. For years Bitcoin users argued: should a block hold more than 1 MB of payments?",
       "Bigger blocks mean more payments per block. Bitcoin's code keepers said no: big blocks would push out small miners.",
       "No board could settle it. On 1 August 2017 the big-block side made a hard fork (a rule change old nodes reject): Bitcoin Cash, with 8 MB blocks. Both coins still run.",
       `Ethereum split the same way after The DAO in 2016 (Lecture 11). Sources: MIT Technology Review (1 Aug 2017), Fox Business (8 Aug 2017), read ${READ2}.`));
  H.picture(S, "4-16-india-timeline.png", "India's rules 2018 to 2026: RBI circular, Supreme Court, 30% tax and 1% TDS, digital rupee pilots, FIU-IND, national framework, new Income-tax Act",
    nt(`Now the law outside, India first, as read on ${READ}. April 2018: RBI told banks not to serve crypto businesses. March 2020: the Supreme Court set that circular aside.`,
       "2022: VDA (virtual digital asset) income taxed at a flat 30%; 1% TDS from 1 July 2022. Nov and Dec 2022: RBI's digital rupee pilots.",
       "March 2023: crypto service providers under the anti-money-laundering law, PMLA; they register with FIU-IND. September 2024: MeitY's National Blockchain Framework.",
       "April 2026: the Income-tax Act 2025 came into force; reports say the 30% and 1% are unchanged. Rules change: check the latest."));
  H.cards(S, "India today: three rules to know", [["Tax", "30% on gains; 1% TDS."], ["Anti-money-laundering", "Exchanges register with FIU-IND."],
    ["e₹", "RBI's digital rupee pilots."]],
    nt("Tax: profit on a VDA is taxed at a flat 30% plus cess. Only the buying cost is subtracted; losses cannot be set off. 1% TDS is cut on the sale.",
       `Anti-money-laundering: crypto exchanges, Indian or offshore, must register with FIU-IND. PIB, Dec 2023: ${FK.fiu.number.split("; ")[1]}.`,
       "e₹: the RBI's own digital rupee, a central bank digital currency, is not a crypto token.",
       `As of Dec 2026 India still has no full crypto law. On 16 Dec 2026 a Parliament panel said crypto should not be made legal yet (The Crypto Times, article 17 Dec 2026, read ${READ2}).`),
    null, { foot: `As of Dec 2026 (read 19–20 Dec 2026).` });
  H.mathRows(S, "Worked example: Riya's crypto tax", [
    ["bought, sold", `₹${inr(T.buy)}, ₹${inr(T.sell)}`], ["gain", `${inr(T.sell)} − ${inr(T.buy)} = ${inr(T.gain)}`],
    ["tax 30%", `0.30 × ${inr(T.gain)} = ${inr(T.tax)}`], ["TDS 1%", `0.01 × ${inr(T.sell)} = ${inr(T.tds)}`],
    ["still to pay", `${inr(T.tax)} − ${inr(T.tds)} = ${inr(T.balance)}`, 20, true]],
    nt(`Teaching example, not tax advice. Riya buys a token for ₹${inr(T.buy)} and sells it for ₹${inr(T.sell)}.`,
       `Gain ₹${inr(T.gain)}. Tax at 30%: ₹${inr(T.tax)} (cess not shown). The exchange already cut 1% TDS on the sale: ₹${inr(T.tds)}.`,
       `She still pays ₹${inr(T.balance)}. Her ₹${inr(T.other_loss)} loss on another coin cannot reduce this gain.`,
       "Compare: ordinary business losses can often be set off. For VDAs, the law says no."),
    "Lost ₹2,000 on another coin? It cannot be set off.", { lw: 2.0, step: 0.64 });
  H.codeSlide(S, "Python: the same tax sum", L.py,
    nt("A short calculator: Riya's tax under India's VDA rules. Real output, captured by running it.",
       "gain = sold − bought: only the buying cost may be subtracted.",
       "tax is 30% of the gain; TDS is 1% of the sale value, already cut by the exchange.",
       "The last line prints the rule on losses: no set-off. Teaching example, not tax advice."));
  H.bigStat(S, "Where this is used today: India's framework", "34 crore", "documents verified on India's National Blockchain Framework (21 Oct 2025)",
    "Launched by MeitY on 4 Sep 2024. Source: PIB.",
    nt("Where is this used today? MeitY launched the National Blockchain Framework on 4 September 2024.",
       "It is hosted at NIC data centres in Bhubaneswar, Pune and Hyderabad; its parts include the Vishvasya stack and the NBFLite sandbox.",
       `PIB backgrounder, 24 Oct 2025: ${FK.nbf_use.number.replace("; ", " verified; telecom DLT covers ")} (as of 21 Oct 2025).`,
       "So government is a user of blockchain, while it taxes and watches crypto tokens. Both can be true."), null, B.NAVY);
  H.cards(S, "One global example: EU MiCA", [["What", "One crypto rulebook, whole EU."], ["When", "Fully from 30 Dec 2024."],
    ["India vs EU", "India: tax, AML; no full law."]],
    nt("MiCA is the Markets in Crypto-Assets Regulation, EU law (EU) 2023/1114.",
       "Its stablecoin parts applied from 30 June 2024, and the whole regulation from 30 December 2024.",
       "It licenses crypto service providers across the EU with one set of rules.",
       `As of Dec 2026 India taxes and watches crypto but has no single law like MiCA. Source: ESMA, read ${READ}.`),
    null, { num: true, hot: 2 });
  H.picture(S, "4-16-unit-chain.png", "Unit IV in one line: risk, value, buy-in and rules all pass, so the co-op's answer is go",
    nt(`Unit IV wrap-up. Risk (Lecture 13): top score ${R.max_before}, ${R.max_after} after actions.`,
       `Value (Lecture 14): payback ${V.payback} years, NPV ₹${inr(V.npv)}. Buy-in (Lecture 15): a pilot and a sponsor.`,
       `Rules (Lecture 16): a board with written votes, and weavers paid in rupees by UPI so token rules do not bite.`,
       `All four pass, so the co-op's answer is ${V.dec_after}. Fail any one and the answer is wait, pilot or no-go. Example business.`));
  H.bridge(S, "Lecture 17: Where is it all going?", "Unit V begins: emerging uses of blockchain and new areas, tied back to Units I to IV.",
    nt("Unit IV is complete: risk, value, buy-in, governance and rules, CO4.",
       "Unit V looks ahead: where blockchain is going, new uses and new risks.",
       "In Lecture 19 you design your own paper prototype; today's tools will be your checklist.",
       "Homework: write the three governance answers for a college certificate chain."));
  H.threeThings(S, [["Three questions", "Who upgrades, who joins, who settles."], ["Three models", "Public, consortium, founder-led."],
    ["India's rules", "30% tax, 1% TDS, FIU-IND."]],
    nt("Ask three students to say one each in their own words.",
       "1: governance answers who decides upgrades, who may join and how disputes are settled.",
       "2: public, consortium and founder-led models answer them differently; the job decides.",
       `3: in India, VDA gains are taxed at 30% with 1% TDS, and exchanges register with FIU-IND, as read on ${READ}.`));
  H.mcq(S, 1, "In a consortium blockchain, who usually decides a software upgrade?", ["A board vote of members", "Any single user", "The tax department", "The fastest miner"], 0,
    nt("Answer: A. A consortium has known members and a board that votes by written rules.",
       "B: one user cannot change a shared system alone.",
       "C: the tax department makes tax rules, not software upgrades.",
       "D: miners belong to public chains, and speed gives no right to change rules."));
  H.mcq(S, 2, "Riya gains ₹10,000 on a VDA. Tax at India's flat rate, before cess?", ["₹100", "₹1,000", "₹3,000", "₹10,000"], 2,
    nt("Answer: C. The flat rate is 30%: 0.30 × 10,000 = ₹3,000.",
       "A is 1% of the gain; 1% is the TDS rate, and TDS is on the sale value.",
       "B is 10%, not the VDA rate.",
       "D is the whole gain, not the tax."));
  H.mcq(S, 3, "In India, crypto exchanges must register under the anti-money-laundering law with…", ["SEBI", "TRAI", "NPCI", "FIU-IND"], 3,
    nt("Answer: D. Since March 2023, crypto service providers register with FIU-IND under PMLA.",
       "A, SEBI, regulates shares and markets, not crypto registration.",
       "B, TRAI, regulates telecom; it uses blockchain for SMS senders but does not register exchanges.",
       "C, NPCI, runs UPI and RuPay."));
  H.readMore(S, [["Furlonger", BOOKS.furlonger + ", parts on governance"], ["Kaushik", BOOKS.kaushik + ", regulation material"],
    ["Narayanan", BOOKS.narayanan + ", community and regulation"]],
    `Income Tax Dept (sections 115BBH, 194S); PIB (FIU-IND 28 Dec 2023; NBF 4 Sep 2024, 24 Oct 2025); RBI e₹ press releases 2022; Supreme Court 4 Mar 2020; ESMA (MiCA); read ${READ}. MIT Technology Review (1 Aug 2017), Fox Business (8 Aug 2017), The Crypto Times (17 Dec 2026); read ${READ2}. Co-op board and Riya's sum are example numbers.`,
    nt("Furlonger and Uzureau discuss governance of shared blockchains for managers.",
       "Kaushik, the text book, covers the Indian setting; check the latest rules, because books date fast.",
       "Narayanan's later chapters discuss community decisions and regulation of Bitcoin.",
       "For current Indian rules, always prefer the Income Tax Department, PIB and RBI websites."));
});

(async () => {
  const want = process.argv.slice(2).map(Number);
  const all = Object.keys(decks).map(Number);
  const ans = {};
  for (const k of (want.length ? want : all)) ans[k] = await decks[k]();
  console.log(JSON.stringify(ans));
})();
