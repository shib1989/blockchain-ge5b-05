// check_interactive.js — runs the token-sale page's own maths (between MATH START/END) in node and compares it
// with Python (token_sale in u3_numbers.py, recomputed here) for the three cases in u3_numbers.json.
// Run: node check_interactive.js
const fs = require("fs"), path = require("path"), cp = require("child_process");
const html = fs.readFileSync(path.join(__dirname, "..", "3-10-token-sale-interactive.html"), "utf8");
const math = html.slice(html.indexOf("// ---- MATH START"), html.indexOf("// ---- MATH END"));
const { tokenSale, inr } = new Function(math + "; return { tokenSale, inr };")();
const N = JSON.parse(fs.readFileSync(path.join(__dirname, "u3_numbers.json"), "utf8"));
const py = JSON.parse(cp.execFileSync("python3", ["-c", `
import json
C = json.load(open(${JSON.stringify(path.join(__dirname, "u3_numbers.json"))}))["L10"]["cases"]
out = []
for c in C:
    supply = c["sold"] / (1 - c["founders_pct"] / 100)
    out.append({"supply": round(supply), "raised": round(c["price"] * c["sold"]), "founders_tokens": round(supply - c["sold"]),
                "founders_paper_value": round(c["price"] * (supply - c["sold"])), "buyer_pct": round(100 * c["buyer_tokens"] / supply, 4)})
print(json.dumps(out))`]).toString());
let ok = true;
N.L10.cases.forEach((c, i) => {
  const j = tokenSale(c.price, c.sold, c.founders_pct, c.buyer_tokens), p = py[i];
  console.log(`case ${i + 1} (price ${c.price}, sold ${c.sold}, founders ${c.founders_pct}%)`);
  console.log(`  JS     raised ${j.raised} supply ${j.supply} founders ${j.founders_tokens} value ${j.founders_paper_value} buyer ${j.buyer_pct}%`);
  console.log(`  Python raised ${p.raised} supply ${p.supply} founders ${p.founders_tokens} value ${p.founders_paper_value} buyer ${p.buyer_pct}%`);
  for (const k of Object.keys(p)) if (Math.abs(j[k] - p[k]) > 1e-9 || Math.abs(j[k] - c[k]) > 1e-9) ok = false;
});
if (inr(1600000) !== "16,00,000" || inr(50000) !== "50,000") ok = false;
console.log(ok ? "MATCH" : "MISMATCH"); process.exit(ok ? 0 : 1);
