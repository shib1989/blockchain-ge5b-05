// test_page_script.js — runs the whole <script> of the interactive page in node with a tiny fake page,
// loads each example problem and prints the card's headline, to catch any runtime error.
// Also checks "My own idea": it must open with every part empty and the card reading "Fill all 7 parts",
// and must give the same result as the co-op once the student fills the same answers.
// Run: node test_page_script.js   (exit 1 on a failed check)
const fs = require("fs"), path = require("path");
const html = fs.readFileSync(path.join(__dirname, "..", "5-19-paper-prototype-interactive.html"), "utf8");
const script = html.slice(html.indexOf("<script>") + 8, html.indexOf("</script>"));
const els = {}, radios = {};
for (const m of html.matchAll(/<input type="radio" name="(\w+)" value="(\w+)">/g)) (radios[m[1]] ||= []).push({ value: m[2], checked: false, addEventListener() {} });
for (const m of html.matchAll(/id="(\w+)"/g)) els[m[1]] = { id: m[1], checked: false, value: "", innerHTML: "", addEventListener() {} };
els.problem.value = "ganga";
const document = {
  getElementById: (id) => els[id],
  querySelector: (sel) => { const n = sel.match(/name="(\w+)"/)[1]; return radios[n].find((r) => r.checked) || null; },
  querySelectorAll: (sel) => sel.startsWith("input[name") ? radios[sel.match(/name="(\w+)"/)[1]] : [],
};
const api = new Function("document", script + "; return { load, draw, setRadio };")(document);
const head = () => els.card.innerHTML.match(/class="(ok|bad|todo)">([^<]+)/)[2];
let ok = true;
const expect = (cond, msg) => { console.log((cond ? "ok   " : "FAIL ") + msg); if (!cond) ok = false; };
for (const k of ["ganga", "certificates", "rushed", "own"]) {
  els.problem.value = k; api.load(k);
  console.log(k, "->", head());
}
// "My own idea" straight after the co-op example: nothing may stay filled
els.problem.value = "ganga"; api.load("ganga");
els.problem.value = "own"; api.load("own");
const anyRadio = Object.values(radios).some((rs) => rs.some((r) => r.checked));
const anyBox = ["fingerprints", "amounts", "personal", "files"].some((k) => els[k].checked);
expect(!anyRadio && !anyBox && els.consensus.value === "", "own idea opens with every part empty");
expect(head().startsWith("Fill all 7 parts"), `own idea card reads "${head()}"`);
expect(!/warning/.test(els.card.innerHTML), "own idea shows no warning count before the student acts");
// the student fills in part by part; the card asks until all 7 are done
api.setRadio("writers", "several"); api.draw();
expect(head().startsWith("Fill all 7 parts: 2 of 7"), `after part 2: "${head()}"`);
["trustedParty", "allTrusted"].forEach((q) => api.setRadio(q, "no"));
["writersKnown", "outsidersCheck"].forEach((q) => api.setRadio(q, "yes"));
api.setRadio("chain", "consortium"); els.fingerprints.checked = true; els.amounts.checked = true;
els.consensus.value = "vote"; api.draw();
expect(head().startsWith("Fill all 7 parts: 6 of 7"), `after parts 3-6: "${head()}"`);
api.setRadio("token", "no"); api.draw();
expect(head() === "0 warnings: ready for peer review", `all 7 filled like the co-op: "${head()}"`);
console.log(ok ? "ALL OK" : "SOME CHECKS FAILED"); process.exit(ok ? 0 : 1);
