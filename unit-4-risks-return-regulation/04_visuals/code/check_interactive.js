// check_interactive.js — runs the page's own maths (between MATH START/END) in node and compares it with Python
// (evaluate() in u4_numbers.py, saved as case_results in u4_numbers.json) for the 3 example cases.
// Run: python3 u4_numbers.py && python3 make_interactive.py && node check_interactive.js
const fs = require("fs"), path = require("path"), cp = require("child_process");
const html = fs.readFileSync(path.join(__dirname, "..", "4-14-risk-value-interactive.html"), "utf8");
const math = html.slice(html.indexOf("// ---- MATH START"), html.indexOf("// ---- MATH END"));
const evaluate = new Function(math + "; return evaluate;")();
// fresh Python run (not only the saved JSON), so the check is live
cp.execFileSync("python3", [path.join(__dirname, "u4_numbers.py")]);
const N = JSON.parse(fs.readFileSync(path.join(__dirname, "u4_numbers.json"), "utf8")).L14;
const weights = N.score.map((s) => s[1]);
let ok = true;
N.cases.forEach((c, k) => {
  const j = evaluate(c, weights), p = N.case_results[k];
  console.log(`${c.name}:`);
  console.log(`  JS     net ${j.net} payback ${j.payback === null ? "none" : j.payback.toFixed(4)} NPV ${j.npv.toFixed(2)} score ${j.score} max risk ${j.maxRisk} -> ${j.decision}`);
  console.log(`  Python net ${p.net} payback ${p.payback === null ? "none" : p.payback.toFixed(4)} NPV ${p.npv.toFixed(2)} score ${p.score} max risk ${p.max_risk} -> ${p.decision}`);
  if (j.net !== p.net || Math.abs(j.npv - p.npv) > 0.01 || j.score !== p.score || j.maxRisk !== p.max_risk || j.decision !== p.decision ||
      (p.payback === null) !== (j.payback === null) || (p.payback !== null && Math.abs(j.payback - p.payback) > 1e-3)) ok = false;
});
console.log(ok ? "MATCH" : "MISMATCH"); process.exit(ok ? 0 : 1);
