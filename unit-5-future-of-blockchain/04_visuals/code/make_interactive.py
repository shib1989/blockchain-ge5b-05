"""make_interactive.py — writes 5-19-paper-prototype-interactive.html (Unit V, Lecture 19) and its slide picture
5-19-interactive.png. Self-contained page: no internet, no libraries. The student picks the problem, the users,
the chain type, what goes on chain, who validates and token yes/no; the page draws a one-page prototype card and
shows a warning wherever a choice breaks Unit II's six questions or a rule from Units I, IV or Lecture 18.
The rules are written twice: prototype_logic.py (Python) and the MATH block below (JavaScript);
check_interactive.js compares both on three designs.
Run: python3 make_interactive.py   then   node check_interactive.js"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "../../../shared")))
from prototype_logic import WARN, CASES, evaluate
OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u5_numbers.json")))
B = N["batch"]

MATH = r"""
// ---- MATH START (checked against Python by check_interactive.js) ----
function recommend(c) {
  if (c.writers === "one") return [false, "ordinary database", "ONE_WRITER"];
  if (c.trustedParty) return [false, "the trusted party's system", "TRUSTED_PARTY"];
  if (!c.writersKnown) return [true, "public", null];
  if (c.allTrusted) return [false, "shared database", "ALL_TRUSTED"];
  return [true, c.outsidersCheck ? "consortium" : "private", null];
}
function evaluate(c) {
  const [need, rec, w0] = recommend(c), w = [];
  if (w0) w.push(w0);
  if (need && c.chain !== rec) w.push("CHAIN_TYPE");
  const oc = c.onchain;
  if (oc.personal) w.push("PRIVACY");
  if (oc.files) w.push("FILES");
  if (!(oc.fingerprints || oc.amounts)) w.push("EMPTY");
  if (c.consensus === "pow" && c.writersKnown) w.push("ENERGY");
  if (c.consensus === "admin") w.push("ONE_BOSS");
  if (c.consensus === "vote" && c.chain === "public") w.push("OPEN_VOTE");
  if (c.token) w.push("TOKEN");
  return { need: need, recommended: rec, warnings: w, ready: w.length === 0 };
}
// ---- MATH END ----
"""

PROBLEMS = {
    "ganga": dict(title="Ganga Jute Co-op: proof of origin and fair pay", users="40 weavers, co-op office, Kolkata exporter, auditor, shops abroad",
                  screen=f"Shop scans QR: Origin Hooghly · Batch {B['batch']} · {B['bags']} bags · fair pay checked", c=CASES["ganga"]),
    "certificates": dict(title="College mark sheets checked by employers", users="exam office (writes), students, employers (read)",
                         screen="Employer scans QR: Grade matches the stored fingerprint", c=CASES["certificates"]),
    "rushed": dict(title="A rushed design (find its problems)", users="co-op members and buyers",
                   screen="Every member's name, phone and photo shown on a public chain", c=CASES["rushed"]),
    "own": dict(title="My own idea", users="(write your users here)", screen="(draw your first screen on paper)", c=None),
}

HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Paper prototype builder · Blockchain (GE 5B-05) · Unit V · Lecture 19</title>
<!-- 5-19-paper-prototype-interactive.html · Blockchain (GE 5B-05) · Unit V · Lecture 19 · SKF -->
<style>
 body{font-family:Calibri,Carlito,Inter,Arial,sans-serif;margin:0;background:#fff;color:#111827;font-size:20px}
 header{background:#1B2A4A;color:#fff;padding:14px 28px} header h1{margin:0;font-size:30px} header p{margin:4px 0 0;font-size:18px;color:#C9D1E3}
 main{display:flex;gap:28px;padding:20px 28px;flex-wrap:wrap}
 .form{flex:1 1 520px} .card{flex:1 1 520px;border:4px dashed #1B2A4A;border-radius:14px;padding:18px 22px;align-self:flex-start}
 fieldset{border:1px solid #D1D5DB;border-radius:10px;margin:0 0 12px;padding:8px 14px}
 legend{font-weight:bold;color:#1B2A4A;font-size:20px} label{margin-right:18px;display:inline-block;padding:3px 0}
 select{font-size:20px;padding:4px} input{transform:scale(1.4);margin-right:8px}
 .card h2{margin:0 0 6px;color:#1B2A4A;font-size:26px} .row{margin:6px 0} .k{font-weight:bold;color:#1B2A4A}
 .todo{background:#F3F4F6;color:#1B2A4A;border:2px solid #1B2A4A;padding:10px 14px;border-radius:8px;font-size:22px;font-weight:bold;margin-top:12px}
 .q{margin:4px 0} .q span{display:inline-block;min-width:470px} .note{color:#6B7280;font-size:17px;margin:6px 0 2px}
 .ok{background:#1B2A4A;color:#fff;padding:10px 14px;border-radius:8px;font-size:22px;font-weight:bold;margin-top:12px}
 .bad{background:#CC2027;color:#fff;padding:10px 14px;border-radius:8px;font-size:22px;font-weight:bold;margin-top:12px}
 ul{margin:8px 0 0 0;padding-left:24px} li{color:#CC2027;margin:6px 0} .unit{color:#6B7280;font-size:16px}
 footer{color:#6B7280;font-size:15px;padding:6px 28px 18px}
</style></head><body>
<header><h1>Build your paper prototype</h1><p>Pick each part. The card on the right is your one-page prototype. Red lines are warnings from Units I–V.</p></header>
<main><div class="form">
<fieldset><legend>1 Problem</legend><select id="problem">
 <option value="ganga">Ganga Jute Co-op (example business)</option><option value="certificates">College mark sheets</option>
 <option value="rushed">A rushed design: find its problems</option><option value="own">My own idea</option></select></fieldset>
<fieldset><legend>2 Who writes records?</legend><label><input type="radio" name="writers" value="one">one party</label><label><input type="radio" name="writers" value="several">several parties</label></fieldset>
<fieldset><legend>3 The six questions (Unit II)</legend>
 <div class="q"><span>one always-online party everyone trusts (like a bank)?</span><label><input type="radio" name="trustedParty" value="yes">yes</label><label><input type="radio" name="trustedParty" value="no">no</label></div>
 <div class="q"><span>all writers are known by name?</span><label><input type="radio" name="writersKnown" value="yes">yes</label><label><input type="radio" name="writersKnown" value="no">no</label></div>
 <div class="q"><span>all writers trust each other?</span><label><input type="radio" name="allTrusted" value="yes">yes</label><label><input type="radio" name="allTrusted" value="no">no</label></div>
 <div class="q"><span>outsiders must check the records?</span><label><input type="radio" name="outsidersCheck" value="yes">yes</label><label><input type="radio" name="outsidersCheck" value="no">no</label></div></fieldset>
<fieldset><legend>4 Chain type (Unit I)</legend><label><input type="radio" name="chain" value="public">public</label><label><input type="radio" name="chain" value="private">private</label><label><input type="radio" name="chain" value="consortium">consortium</label>
 <div class="note">Unit II's "public permissioned" means the same here: a consortium chain anyone can read.</div></fieldset>
<fieldset><legend>5 What goes on chain?</legend>
 <label><input type="checkbox" id="fingerprints">fingerprints (hashes)</label><label><input type="checkbox" id="amounts">amounts paid</label>
 <label><input type="checkbox" id="personal">names and phone numbers</label><label><input type="checkbox" id="files">photos and files</label></fieldset>
<fieldset><legend>6 Who validates?</legend><select id="consensus">
 <option value="">(pick one)</option><option value="vote">a vote of known members (n = 3f + 1)</option><option value="pos">proof of stake</option>
 <option value="pow">mining (proof of work)</option><option value="admin">one admin approves</option></select></fieldset>
<fieldset><legend>7 Token?</legend><label><input type="radio" name="token" value="no">no token</label><label><input type="radio" name="token" value="yes">issue a token</label></fieldset>
</div>
<div class="card" id="card"></div></main>
<footer>Blockchain (GE 5B-05) · Unit V · Lecture 19 · SKF. Example names and numbers are teaching examples. Rules: Wüst &amp; Gervais (2018) six questions; DPDP Act 2023 sec. 12; Income-tax sec. 115BBH and 194S.</footer>
<script>
const PROBLEMS = __PROBLEMS__;
const WARN = __WARN__;
__MATH__
const $ = (id) => document.getElementById(id);
function radio(name) { const r = document.querySelector('input[name="' + name + '"]:checked'); return r ? r.value : null; }
function setRadio(name, v) { document.querySelectorAll('input[name="' + name + '"]').forEach(r => r.checked = (r.value === v)); }
const QS = ["trustedParty", "writersKnown", "allTrusted", "outsidersCheck"], BOXES = ["fingerprints", "amounts", "personal", "files"];
function load(key) {
  const c = PROBLEMS[key].c;
  if (!c) {   // "My own idea": every part starts empty
    ["writers", "chain", "token"].concat(QS).forEach(n => setRadio(n, null));
    BOXES.forEach(k => $(k).checked = false); $("consensus").value = ""; draw(); return;
  }
  setRadio("writers", c.writers); setRadio("chain", c.chain); setRadio("token", c.token ? "yes" : "no");
  QS.forEach(k => setRadio(k, c[k] ? "yes" : "no"));
  BOXES.forEach(k => $(k).checked = c.onchain[k]);
  $("consensus").value = c.consensus; draw();
}
function missing() {   // which of the 7 parts are not filled yet (part 1, the problem, is always picked)
  const m = [];
  if (!radio("writers")) m.push("2 Who writes");
  if (QS.some(k => !radio(k))) m.push("3 The six questions");
  if (!radio("chain")) m.push("4 Chain type");
  if (!BOXES.some(k => $(k).checked)) m.push("5 What goes on chain");
  if (!$("consensus").value) m.push("6 Who validates");
  if (!radio("token")) m.push("7 Token");
  return m;
}
function read() {
  return { writers: radio("writers"), trustedParty: radio("trustedParty") === "yes", writersKnown: radio("writersKnown") === "yes",
    allTrusted: radio("allTrusted") === "yes", outsidersCheck: radio("outsidersCheck") === "yes", chain: radio("chain"),
    onchain: { fingerprints: $("fingerprints").checked, amounts: $("amounts").checked, personal: $("personal").checked, files: $("files").checked },
    consensus: $("consensus").value, token: radio("token") === "yes" };
}
const NAMES = { vote: "vote of known members", pos: "proof of stake", pow: "mining (proof of work)", admin: "one admin" };
function draw() {
  const p = PROBLEMS[$("problem").value], todo = missing();
  let h = "<h2>" + p.title + "</h2>";
  h += '<div class="row"><span class="k">Users: </span>' + p.users + "</div>";
  if (todo.length) {   // no checking until every part is filled
    h += '<div class="todo">Fill all 7 parts: ' + (7 - todo.length) + " of 7 done</div><ul>" +
      todo.map(t => '<li style="color:#1B2A4A">' + t + "</li>").join("") + "</ul>";
    $("card").innerHTML = h; return;
  }
  const c = read(), r = evaluate(c);
  const on = Object.keys(c.onchain).filter(k => c.onchain[k]).join(", ") || "nothing";
  h += '<div class="row"><span class="k">Needs a blockchain? </span>' + (r.need ? "yes" : "no") + " (suggested: " + r.recommended + ")</div>";
  h += '<div class="row"><span class="k">Chain type: </span>' + c.chain + "</div>";
  h += '<div class="row"><span class="k">On chain: </span>' + on + "</div>";
  h += '<div class="row"><span class="k">Validates: </span>' + NAMES[c.consensus] + "</div>";
  h += '<div class="row"><span class="k">Token: </span>' + (c.token ? "yes" : "no") + "</div>";
  h += '<div class="row"><span class="k">First screen: </span>' + p.screen + "</div>";
  if (r.ready) h += '<div class="ok">0 warnings: ready for peer review</div>';
  else h += '<div class="bad">' + r.warnings.length + " warning" + (r.warnings.length > 1 ? "s" : "") + ": fix before review</div><ul>" + r.warnings.map(k => "<li>" + WARN[k] + "</li>").join("") + "</ul>";
  $("card").innerHTML = h;
}
document.querySelectorAll("input, select").forEach(e => e.addEventListener("change", () => e.id === "problem" ? load(e.value) : draw()));
load("ganga");
</script></body></html>
"""
page = (HTML.replace("__PROBLEMS__", json.dumps(PROBLEMS, ensure_ascii=False))
        .replace("__WARN__", json.dumps(WARN, ensure_ascii=False)).replace("__MATH__", MATH))
open(os.path.join(OUT, "5-19-paper-prototype-interactive.html"), "w").write(page)
print("wrote 5-19-paper-prototype-interactive.html")

# ---------------- the slide picture: two cards drawn with the same rules ----------------
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
S.setup()
f = plt.figure(figsize=S.FIGSIZE)
S.title(f, "The page checks your design: a good one passes, a rushed one gets 5 warnings",
        "5-19-paper-prototype-interactive.html: pick the parts, get a one-page prototype card (example designs)")
S.footer(f, "Blockchain (GE 5B-05) · Unit V · Lecture 19 · SKF")
for i, key in enumerate(["ganga", "rushed"]):
    r = evaluate(CASES[key]); c = CASES[key]
    x = 0.04 + i * 0.48
    f.add_artist(FancyBboxPatch((x, 0.10), 0.44, 0.72, boxstyle="round,pad=0,rounding_size=0.02", transform=f.transFigure,
                                fc="white", ec=S.NAVY, lw=3, ls="--"))
    f.text(x + 0.02, 0.77, "Ganga Jute Co-op design" if key == "ganga" else "A rushed design", fontsize=21,
           fontweight="bold", color=S.NAVY)
    on = ", ".join(k for k, v in c["onchain"].items() if v)
    lines = [f"chain: {c['chain']} (suggested: {r['recommended']})", f"on chain: {on}",
             f"validates: {'vote of known members' if c['consensus'] == 'vote' else 'mining (PoW)'}",
             f"token: {'yes' if c['token'] else 'no'}"]
    for k, ln in enumerate(lines):
        f.text(x + 0.02, 0.70 - k * 0.055, ln, fontsize=16, color="#111827")
    if r["ready"]:
        f.text(x + 0.02, 0.44, "0 warnings: ready for peer review", fontsize=20, fontweight="bold", color="white",
               bbox=dict(boxstyle="round,pad=0.4", fc=S.NAVY, ec="none"))
    else:
        f.text(x + 0.02, 0.44, f"{len(r['warnings'])} warnings: fix before review", fontsize=20, fontweight="bold",
               color="white", bbox=dict(boxstyle="round,pad=0.4", fc=S.RED, ec="none"))
        short = {"CHAIN_TYPE": "public chain, but writers are known", "PRIVACY": "names on chain: cannot erase",
                 "FILES": "files on chain: slow, costly", "ENERGY": "mining among known members",
                 "TOKEN": "token: 30% tax, 1% TDS"}
        for k, w in enumerate(r["warnings"]):
            f.text(x + 0.02, 0.36 - k * 0.05, "• " + short[w], fontsize=16, color=S.RED)
S.save(f, os.path.join(OUT, "5-19-interactive.png")); print("wrote 5-19-interactive.png")
N["proto"] = {k: evaluate(v) for k, v in CASES.items()}
json.dump(N["proto"], open(os.path.join(HERE, "u5_proto_cases.json"), "w"), indent=1)
