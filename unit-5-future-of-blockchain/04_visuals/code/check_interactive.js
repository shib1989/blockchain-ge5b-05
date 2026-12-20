// check_interactive.js — runs the page's own rules (between MATH START/END) in node and compares them with
// prototype_logic.py on three designs (Ganga Jute Co-op, college mark sheets, a rushed design).
// Run: node check_interactive.js   (prints both; exit 1 on a mismatch)
const fs = require("fs"), path = require("path"), cp = require("child_process");
const html = fs.readFileSync(path.join(__dirname, "..", "5-19-paper-prototype-interactive.html"), "utf8");
const math = html.slice(html.indexOf("// ---- MATH START"), html.indexOf("// ---- MATH END"));
const evaluate = new Function(math + "; return evaluate;")();
const cases = JSON.parse(cp.execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, '" + __dirname + "'); from prototype_logic import CASES; print(json.dumps(CASES))"]).toString());
const py = JSON.parse(cp.execFileSync("python3", [path.join(__dirname, "prototype_logic.py")]).toString());
let ok = true;
for (const k of Object.keys(cases)) {
  const js = evaluate(cases[k]);
  console.log(`${k}: JS ${js.recommended} [${js.warnings.join(",")}] | Python ${py[k].recommended} [${py[k].warnings.join(",")}]`);
  if (JSON.stringify(js) !== JSON.stringify(py[k])) ok = false;
}
console.log(ok ? "MATCH" : "MISMATCH"); process.exit(ok ? 0 : 1);
