"""make_interactive.py — writes ../2-06-do-you-need-a-blockchain-interactive.html (Unit II, Lecture 6).
Six yes/no questions from Wust & Gervais (2018) lead to "use a normal database" or a blockchain type.
Questions and example cases come from u2_numbers.json, so the page, the Python slide and the figures agree.
Self-contained: no internet, no libraries. Check the JavaScript with: node check_interactive.js
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = json.load(open(os.path.join(HERE, "u2_numbers.json")))
L6 = N["L6"]
qs = [{"key": k, "text": t} for k, t in L6["questions"]]
cases = {name: c["answers"] for name, c in L6["cases"].items()}

html = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Do you need a blockchain? · Blockchain (GE 5B-05) · Unit II · Lecture 6</title>
<style>
 :root { --navy:#1B2A4A; --red:#CC2027; --grey:#6B7280; --light:#F3F4F6; --line:#D1D5DB; --ink:#111827; }
 * { box-sizing:border-box; }
 body { margin:0; font-family: Calibri, "Segoe UI", Arial, sans-serif; color:var(--ink); background:#fff; }
 header { background:var(--navy); color:#fff; padding:18px 28px; }
 header h1 { margin:0; font-size:32px; } header p { margin:6px 0 0; font-size:18px; color:#C9D1E3; }
 main { display:flex; flex-wrap:wrap; gap:28px; padding:24px 28px; }
 #qs { flex:3 1 560px; } #side { flex:2 1 360px; }
 .q { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px 16px; margin-bottom:10px;
      border-radius:10px; background:var(--light); font-size:22px; }
 .q.off { opacity:.35; } .q.stop { outline:3px solid var(--red); }
 .q button { font-size:20px; padding:8px 18px; margin-left:6px; border-radius:8px; border:2px solid var(--line);
      background:#fff; color:var(--grey); cursor:pointer; font-weight:bold; }
 .q button.on { background:var(--navy); color:#fff; border-color:var(--navy); }
 #answer { border-radius:12px; padding:22px; color:#fff; background:var(--navy); font-size:30px; font-weight:bold; min-height:120px; }
 #answer.db { background:var(--red); }
 #why { font-size:20px; margin:14px 0; } #path { font-size:18px; color:var(--grey); font-family:"Courier New", monospace; }
 .ex button { font-size:18px; margin:4px 6px 4px 0; padding:8px 12px; border-radius:8px; border:2px solid var(--navy);
      background:#fff; color:var(--navy); cursor:pointer; }
 footer { padding:10px 28px 20px; font-size:15px; color:var(--grey); }
</style></head>
<body>
<header><h1>Do you need a blockchain?</h1>
<p>Answer six yes/no questions. Wüst &amp; Gervais (2018) flow · Blockchain (GE 5B-05) · Unit II · Lecture 6 · SKF</p></header>
<main>
 <section id="qs"></section>
 <section id="side">
  <div id="answer"></div>
  <div id="why"></div>
  <div id="path"></div>
  <div class="ex"><p style="font-size:18px;margin:16px 0 6px">Load an example (teaching examples):</p><div id="exbtn"></div></div>
 </section>
</main>
<footer>Source: K. Wüst and A. Gervais, "Do you need a Blockchain?", Crypto Valley Conference on Blockchain Technology (CVCBT), 2018.
Red answer = a normal database is enough. Faded questions are not needed for this answer.<br>
Public permissioned here = a consortium chain (Lecture 2) that anyone can read.</footer>
<script>
const QUESTIONS = __QS__;
const CASES = __CASES__;
// LOGIC START  (the same rules as decide() on the Python slide and wg_decide() in u2_numbers.py)
function decide(a) {
  const asked = [];
  const stops = [["state", false], ["writers", false], ["ttp", true]];
  for (const [k, stopOn] of stops) {
    asked.push(k);
    if (a[k] === stopOn) return { result: "Use a normal database", asked };
  }
  asked.push("known");
  if (!a.known) return { result: "Permissionless blockchain", asked };
  asked.push("trusted");
  if (a.trusted) return { result: "Use a normal database", asked };
  asked.push("public");
  return { result: a.public ? "Public permissioned blockchain" : "Private permissioned blockchain", asked };
}
// LOGIC END
const WHY = {
  state: "No record to keep, so nothing to share.",
  writers: "Only one writer: one database, one owner, is faster and cheaper.",
  ttp: "A trusted party is always online: let it keep the record.",
  known: "Anyone may write: an open (permissionless) chain, like Bitcoin.",
  trusted: "All writers trust each other: a shared database is enough.",
  public: "Known writers who don't fully trust each other: a permissioned chain. Public permissioned here = a consortium chain (Lecture 2) that anyone can read."
};
let ans = Object.assign({}, CASES["Ganga Jute Co-op proof of origin"]);
function draw() {
  const r = decide(ans), last = r.asked[r.asked.length - 1];
  const box = document.getElementById("qs"); box.innerHTML = "";
  QUESTIONS.forEach((q, i) => {
    const d = document.createElement("div");
    d.className = "q" + (r.asked.includes(q.key) ? "" : " off") + (r.result.startsWith("Use") && q.key === last ? " stop" : "");
    d.innerHTML = `<span>${i + 1}. ${q.text}</span><span></span>`;
    for (const v of [true, false]) {
      const b = document.createElement("button");
      b.textContent = v ? "Yes" : "No"; if (ans[q.key] === v) b.className = "on";
      b.onclick = () => { ans[q.key] = v; draw(); };
      d.lastChild.appendChild(b);
    }
    box.appendChild(d);
  });
  const A = document.getElementById("answer");
  A.textContent = "Answer: " + r.result + (r.result.startsWith("Public") ? " (a consortium chain)" : ""); A.className = r.result.startsWith("Use") ? "db" : "";
  document.getElementById("why").textContent = WHY[last];
  document.getElementById("path").textContent = "Path: " + r.asked.map((k) => {
    const i = QUESTIONS.findIndex((q) => q.key === k); return `Q${i + 1} ${ans[k] ? "yes" : "no"}`; }).join(" → ");
}
const ex = document.getElementById("exbtn");
for (const name of Object.keys(CASES)) {
  const b = document.createElement("button"); b.textContent = name;
  b.onclick = () => { ans = Object.assign({}, CASES[name]); draw(); }; ex.appendChild(b);
}
draw();
</script>
</body></html>
"""
html = html.replace("__QS__", json.dumps(qs, ensure_ascii=False)).replace("__CASES__", json.dumps(cases, ensure_ascii=False))
out = os.path.normpath(os.path.join(HERE, "..", "2-06-do-you-need-a-blockchain-interactive.html"))
open(out, "w").write(html)
print("wrote", out, len(html), "bytes")
