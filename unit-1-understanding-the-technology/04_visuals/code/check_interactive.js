// check_interactive.js — checks the SHA-256 inside 1-03-proof-of-work-interactive.html against Python hashlib
// for 3 inputs, re-finds block 1's nonce (3 zeros) and the whole 1-5 zeros ladder from u1_numbers.json.
// Run: node check_interactive.js
const fs = require("fs"), path = require("path"), vm = require("vm"), { execFileSync } = require("child_process");
const html = fs.readFileSync(path.join(__dirname, "..", "1-03-proof-of-work-interactive.html"), "utf8");
const js = html.split("<script>")[1].split("</script>")[0];
const ctx = { module: {}, TextEncoder, console }; vm.createContext(ctx); vm.runInContext(js, ctx);
const { sha256, mineSync, DEFAULT, inr, LADDER } = ctx.module.exports;
const N = JSON.parse(fs.readFileSync(path.join(__dirname, "u1_numbers.json"), "utf8"));
const B1 = N.toy_chain.blocks[1];
const inputs = ["Riya pays Arif 500", "riya pays Arif 500", B1.text];
let ok = true;
for (const s of inputs) {
  const py = execFileSync("python3", ["-c", "import hashlib,sys; print(hashlib.sha256(sys.argv[1].encode()).hexdigest())", s]).toString().trim();
  const j = sha256(s); const same = py === j; ok = ok && same;
  console.log(`input: ${s.length > 40 ? s.slice(0, 40) + "..." : s}\n  python: ${py}\n  js:     ${j}  ${same ? "SAME" : "DIFFERENT"}`);
}
ok = ok && DEFAULT === B1.head && `${DEFAULT} | nonce ${B1.nonce}` === B1.text;
const [n, h] = mineSync(DEFAULT, 3, 100000);
console.log(`Mine block 1 with 3 zeros in JS: nonce ${n} in ${inr(n + 1)} tries, hash ${h.slice(0, 16)}...` +
  `  (Python: nonce ${B1.nonce} in ${inr(B1.tries)} tries, hash ${B1.hash.slice(0, 16)}...)`);
ok = ok && n === B1.nonce && n + 1 === B1.tries && h === B1.hash;
for (const l of N.ladder) {
  const [m, hh] = mineSync(DEFAULT, l.zeros, l.tries + 10);
  console.log(`  ${l.zeros} zeros: JS ${inr(m + 1)} tries, Python ${inr(l.tries)} tries`); ok = ok && m === l.nonce && hh === l.hash;
}
// Indian digit grouping used on the page (his rule, 20 Dec): same as Python's inr() in u1_numbers.py
// the Python side copies inr() from u1_numbers.py (read from the file, so both stay the same)
const pysrc = fs.readFileSync(path.join(__dirname, "u1_numbers.py"), "utf8");
const NUMS = [...N.ladder.map((l) => l.tries), N.tamper.redo_tries, 1138124, 1048576, 65536];
const pydef = pysrc.slice(pysrc.indexOf("def inr(n):"), pysrc.indexOf("\n\n\nassert inr("));
const py_inr = execFileSync("python3", ["-c", pydef + "\nimport sys\nprint(' '.join(inr(int(x)) for x in sys.argv[1:]))",
  ...NUMS.map(String)]).toString().trim();
const js_inr = NUMS.map(inr).join(" ");
console.log(`digit grouping  python: ${py_inr}\n                js:     ${js_inr}  ${py_inr === js_inr ? "SAME" : "DIFFERENT"}`);
console.log("ladder on the page: " + LADDER.map(([z, t]) => `${z} zeros ${inr(t)} (about ${inr(16 ** z)})`).join("; "));
ok = ok && py_inr === js_inr && js_inr.endsWith("11,38,124 10,48,576 65,536");
console.log(ok ? "ALL CHECKS PASS" : "CHECK FAILED"); process.exit(ok ? 0 : 1);
