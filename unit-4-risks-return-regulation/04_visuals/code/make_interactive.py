"""make_interactive.py — writes 4-14-risk-value-interactive.html (Blockchain GE 5B-05, Unit IV, Lecture 14).

One self-contained page (no internet, no libraries): value inputs and risk sliders -> net saving, payback, NPV,
value score, highest risk and the go / no-go decision. Start values and the three example cases come from
u4_numbers.json, so the page shows the same numbers as the slides. check_interactive.js runs the page's maths in
node and compares it with Python (u4_numbers.py evaluate()).
Run: python3 u4_numbers.py && python3 make_interactive.py && node check_interactive.js
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u4_numbers.json")))
L = N["L14"]
CFG = dict(weights=[w for _, w, _ in L["score"]], names=[n for n, _, _ in L["score"]], cases=L["cases"],
           riskNames=["Wrong data typed in", "Exporter will not join", "Payment-rule bug"])

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Is it worth the risk? · Blockchain (GE 5B-05) · Lecture 14</title>
<style>
:root{--navy:#1B2A4A;--red:#CC2027;--grey:#6B7280;--light:#F3F4F6;--line:#D1D5DB}
*{box-sizing:border-box}
body{margin:0;font-family:Calibri,"Segoe UI",Arial,sans-serif;color:#111827;background:#fff;font-size:20px}
header{background:var(--navy);color:#fff;padding:18px 28px}
header h1{margin:0;font-size:32px} header p{margin:6px 0 0;font-size:18px;color:#C9D1E3}
main{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:20px 28px}
section{background:var(--light);border-radius:10px;padding:16px 20px}
h2{margin:0 0 10px;color:var(--navy);font-size:24px}
label{display:flex;justify-content:space-between;align-items:center;margin:8px 0;gap:12px}
input[type=number]{width:160px;font-size:20px;padding:4px 8px;border:1px solid var(--line);border-radius:6px;text-align:right}
input[type=range]{width:180px;accent-color:var(--red)}
.v{display:inline-block;width:28px;text-align:right;font-weight:bold;color:var(--navy)}
label.risk{flex-wrap:wrap} .pair{display:flex;flex-direction:column;align-items:flex-end;gap:4px}
.sl{font-size:18px;color:#374151} .sl input[type=range]{width:150px}
.inr{display:block;font-size:16px;color:var(--grey);text-align:right}
.row{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--line);font-size:22px}
.row b{color:var(--navy)}
#decision{margin:18px 0 8px;padding:16px;border-radius:10px;text-align:center;font-size:40px;font-weight:bold;color:#fff;background:var(--navy)}
#why{font-size:19px;color:var(--navy);min-height:3em}
.bad{color:var(--red)!important}
button{font-size:18px;padding:6px 12px;margin:4px 6px 4px 0;border:1px solid var(--navy);background:#fff;color:var(--navy);border-radius:6px;cursor:pointer}
footer{padding:8px 28px 20px;color:var(--grey);font-size:16px}
@media (max-width:900px){main{grid-template-columns:1fr}}
</style></head><body>
<header><h1>Is it worth the risk?</h1>
<p>Blockchain (GE 5B-05) · Unit IV · Lecture 14 · Ganga Jute Co-op (example business, example numbers)</p></header>
<main>
<div>
<section><h2>Value inputs (rupees)</h2>
<label>One-time set-up cost <span><input type="number" id="setup" step="10000" min="0"><span class="inr" id="setup_inr"></span></span></label>
<label>Running cost per year <span><input type="number" id="run" step="10000" min="0"><span class="inr" id="run_inr"></span></span></label>
<label>Benefit per year <span><input type="number" id="benefit" step="10000" min="0"><span class="inr" id="benefit_inr"></span></span></label>
<label>Rate per year (%) <input type="number" id="rate" step="1" min="0" max="50"></label>
<label>Years counted <input type="number" id="years" step="1" min="1" max="20"></label>
</section>
<section style="margin-top:16px"><h2>Value scorecard (1 poor to 5 strong)</h2><div id="scores"></div></section>
<section style="margin-top:16px"><h2>Three biggest risks (likelihood, impact: 1 to 5)</h2><div id="risks"></div></section>
</div>
<div>
<section><h2>Result</h2>
<div class="row"><span>Net saving per year</span><b id="o_net"></b></div>
<div class="row"><span>Payback</span><b id="o_pay"></b></div>
<div class="row"><span>NPV (net present value)</span><b id="o_npv"></b></div>
<div class="row"><span>Value score</span><b id="o_score"></b></div>
<div class="row"><span>Highest risk score</span><b id="o_risk"></b></div>
<div id="decision"></div><div id="why"></div>
</section>
<section style="margin-top:16px"><h2>Load an example</h2><div id="cases"></div>
<p style="font-size:17px;color:#374151">Rule (teaching example): value is high when NPV &gt; 0, payback is within the years counted and the score is 60 or more.
Risk is high when any risk scores 15 or more. High value + low risk: GO. High value + high risk: PILOT FIRST.
Low value + low risk: WAIT. Low value + high risk: NO-GO.</p></section>
</div>
</main>
<footer>Same maths as the Python on the Lecture 14 slides (checked for 3 cases). Teaching tool, not financial advice. SKF · Shibdas Bhattacharya, Assistant Professor.</footer>
<script>
const CFG = __CFG__;
// ---- MATH START
function evaluate(c, weights) {
  const net = c.benefit - c.run;
  const payback = net > 0 ? c.setup / net : null;
  let npv = -c.setup;
  for (let t = 1; t <= c.years; t++) npv += net / Math.pow(1 + c.rate, t);
  let s = 0;
  for (let k = 0; k < weights.length; k++) s += weights[k] * c.scores[k];
  const score = s / 5;
  let maxRisk = 0;
  for (const [l, i] of c.risks) maxRisk = Math.max(maxRisk, l * i);
  const valueHigh = npv > 0 && (payback === null ? 1e9 : payback) <= c.years && score >= 60;
  const riskHigh = maxRisk >= 15;
  let decision;
  if (valueHigh && !riskHigh) decision = "GO";
  else if (valueHigh && riskHigh) decision = "PILOT FIRST";
  else if (!valueHigh && !riskHigh) decision = "WAIT";
  else decision = "NO-GO";
  return { net, payback, npv, score, maxRisk, valueHigh, riskHigh, decision };
}
// ---- MATH END
function inr(x){x=Math.round(x);const neg=x<0;let s=String(Math.abs(x));if(s.length>3){let h=s.slice(0,-3);const t=s.slice(-3),p=[];while(h.length>2){p.unshift(h.slice(-2));h=h.slice(0,-2);}if(h)p.unshift(h);s=p.join(",")+","+t;}return (neg?"-":"")+"₹"+s;}
const $ = (id) => document.getElementById(id);
function slider(parent, id, label, val) {
  const l = document.createElement("label");
  l.innerHTML = `<span>${label}</span><span><input type="range" min="1" max="5" step="1" id="${id}" value="${val}"> <span class="v" id="${id}_v">${val}</span></span>`;
  parent.appendChild(l);
}
CFG.names.forEach((n, k) => slider($("scores"), "s" + k, `${n} (weight ${CFG.weights[k]})`, 3));
CFG.riskNames.forEach((n, k) => {
  const l = document.createElement("label");
  l.className = "risk";
  l.innerHTML = `<span class="rname">${n}</span><span class="pair"><span class="sl">likelihood <input type="range" min="1" max="5" id="rl${k}"> <span class="v" id="rl${k}_v"></span></span>
  <span class="sl">impact <input type="range" min="1" max="5" id="ri${k}"> <span class="v" id="ri${k}_v"></span></span></span>`;
  $("risks").appendChild(l);
});
function load(c) {
  $("setup").value = c.setup; $("run").value = c.run; $("benefit").value = c.benefit;
  $("rate").value = Math.round(c.rate * 100); $("years").value = c.years;
  c.scores.forEach((v, k) => { $("s" + k).value = v; });
  c.risks.forEach(([l, i], k) => { $("rl" + k).value = l; $("ri" + k).value = i; });
  update();
}
function read() {
  return { setup: +$("setup").value, run: +$("run").value, benefit: +$("benefit").value, rate: +$("rate").value / 100,
    years: Math.max(1, Math.round(+$("years").value)), scores: CFG.names.map((_, k) => +$("s" + k).value),
    risks: CFG.riskNames.map((_, k) => [+$("rl" + k).value, +$("ri" + k).value]) };
}
function update() {
  document.querySelectorAll("input[type=range]").forEach((r) => { $(r.id + "_v").textContent = r.value; });
  const c = read(), r = evaluate(c, CFG.weights);
  ["setup", "run", "benefit"].forEach((k) => { $(k + "_inr").textContent = "= " + inr(c[k]); });
  $("o_net").textContent = inr(r.net); $("o_net").className = r.net > 0 ? "" : "bad";
  $("o_pay").textContent = r.payback === null ? "never" : r.payback.toFixed(1) + " years";
  $("o_pay").className = r.payback !== null && r.payback <= c.years ? "" : "bad";
  $("o_npv").textContent = inr(r.npv); $("o_npv").className = r.npv > 0 ? "" : "bad";
  $("o_score").textContent = (Math.round(r.score * 10) / 10) + " of 100"; $("o_score").className = r.score >= 60 ? "" : "bad";
  $("o_risk").textContent = r.maxRisk; $("o_risk").className = r.riskHigh ? "bad" : "";
  $("decision").textContent = r.decision;
  $("decision").style.background = r.decision === "GO" ? "#1B2A4A" : (r.decision === "NO-GO" ? "#CC2027" : "#6B7280");
  $("why").textContent = `Value is ${r.valueHigh ? "high" : "low"}; risk is ${r.riskHigh ? "high (a risk scores 15 or more)" : "not high"}.`;
}
CFG.cases.forEach((c) => { const b = document.createElement("button"); b.textContent = c.name; b.onclick = () => load(c); $("cases").appendChild(b); });
document.querySelectorAll("input").forEach((i) => i.addEventListener("input", update));
load(CFG.cases[0]);
</script></body></html>
"""
path = os.path.join(OUT, "4-14-risk-value-interactive.html")
open(path, "w").write(HTML.replace("__CFG__", json.dumps(CFG, ensure_ascii=False)))
print("wrote", path)
