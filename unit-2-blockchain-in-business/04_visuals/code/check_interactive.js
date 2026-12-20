// check_interactive.js — runs the decide() function from the interactive HTML on every example case and
// compares it with the Python result stored in u2_numbers.json (wg_decide in u2_numbers.py).
// Run: node check_interactive.js   (prints both answers per case; exit 1 on any mismatch)
const fs = require("fs"), path = require("path");
const html = fs.readFileSync(path.join(__dirname, "..", "2-06-do-you-need-a-blockchain-interactive.html"), "utf8");
const src = html.split("// LOGIC START")[1].split("// LOGIC END")[0];
const decide = new Function(src.slice(src.indexOf("\n")) + "\nreturn decide;")();
const N = require("./u2_numbers.json");
let bad = 0;
for (const [name, c] of Object.entries(N.L6.cases)) {
  const js = decide(c.answers);
  const ok = js.result === c.result && js.asked.join() === c.asked.join();
  if (!ok) bad++;
  console.log(`${ok ? "OK  " : "FAIL"} ${name}\n     python: ${c.result} [${c.asked.join(" ")}]\n     js:     ${js.result} [${js.asked.join(" ")}]`);
}
const paths = new Set(Object.values(N.L6.cases).map((c) => c.result));
console.log(`${Object.keys(N.L6.cases).length} cases, ${paths.size} different answers, ${bad} mismatches`);
process.exit(bad ? 1 : 0);
