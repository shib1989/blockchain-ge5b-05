"""make_interactive.py — writes 04_visuals/1-03-proof-of-work-interactive.html (Blockchain GE 5B-05, Unit I, Lecture 3).

One self-contained HTML file (works offline, no libraries): a difficulty slider (1 to 5 leading zeros), a box with
the block text, and a "Mine" button that tries nonce 0, 1, 2, ... and counts the tries until the SHA-256 hash starts
with the chosen number of zeros. SHA-256 is written in plain JavaScript; check_interactive.js compares it with
Python hashlib for 3 inputs and re-finds the toy chain's nonce for block 1 (from u1_numbers.json).
Since 20 Dec 2026 the default block text is the block 1 header of the 1-02b chain (the Lecture 2 animation).
Run: python3 make_interactive.py && node check_interactive.js
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.normpath(os.path.join(HERE, ".."))
N = json.load(open(os.path.join(HERE, "u1_numbers.json")))
B1 = N["toy_chain"]["blocks"][1]
DEFAULT = B1["head"]                 # "block 1 | prev ... | time ... | root ... | target 000" (the page adds " | nonce n")
assert f"{DEFAULT} | nonce {B1['nonce']}" == B1["text"]
LADDER = [[l["zeros"], l["tries"]] for l in N["ladder"]]

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proof of work: find the nonce · Blockchain (GE 5B-05) · Unit I · Lecture 3</title>
<style>
 :root { --navy:#1B2A4A; --red:#CC2027; --grey:#6B7280; --light:#F3F4F6; --line:#D1D5DB; }
 body { font-family: Inter, Calibri, "Segoe UI", Arial, sans-serif; color: var(--navy); margin: 0; background: #fff; }
 header { background: var(--navy); color: #fff; padding: 18px 32px; }
 header h1 { margin: 0; font-size: 30px; } header p { margin: 4px 0 0; font-size: 17px; color: #C9D1E3; }
 main { max-width: 1150px; margin: 0 auto; padding: 22px 32px; }
 label { font-size: 21px; font-weight: 700; display: block; margin: 18px 0 8px; }
 textarea { width: 100%; font: 18px "Courier New", monospace; padding: 10px; border: 2px solid var(--line); border-radius: 8px; box-sizing: border-box; color: var(--navy); }
 .row { display: flex; align-items: center; gap: 22px; flex-wrap: wrap; }
 input[type=range] { width: 340px; accent-color: var(--red); }
 #zeros { font-size: 34px; font-weight: 800; color: var(--red); min-width: 40px; }
 button { font-size: 22px; font-weight: 700; padding: 12px 30px; border: 0; border-radius: 10px; cursor: pointer; }
 #mine { background: var(--red); color: #fff; } #stop { background: var(--light); color: var(--navy); }
 .panel { background: var(--light); border-radius: 12px; padding: 16px 22px; margin-top: 18px; }
 .big { font-size: 26px; font-weight: 800; } .mono { font-family: "Courier New", monospace; word-break: break-all; }
 #hash { font-size: 22px; margin-top: 6px; } #msg { font-size: 22px; font-weight: 700; margin-top: 10px; }
 .ok { color: var(--navy); } .bad { color: var(--red); }
 table { border-collapse: collapse; font-size: 19px; margin-top: 10px; } td, th { border: 1px solid var(--line); padding: 6px 16px; text-align: right; }
 th { background: var(--navy); color: #fff; } footer { color: var(--grey); font-size: 15px; padding: 10px 32px 24px; }
</style></head>
<body>
<header><h1>Proof of work: guess the nonce until the hash starts with zeros</h1>
<p>Blockchain (GE 5B-05) · Unit I · Lecture 3 · SKF · SHA-256 runs inside this page, no internet needed</p></header>
<main>
 <label for="block">1. The block text (change it if you like)</label>
 <textarea id="block" rows="3"></textarea>
 <div class="row">
  <div><label for="diff">2. Difficulty: the hash must start with</label>
   <div class="row"><input id="diff" type="range" min="1" max="5" step="1" value="3"><span id="zeros">3</span><span style="font-size:21px">zeros</span></div></div>
  <div style="margin-top:38px"><button id="mine">Mine</button> <button id="stop">Stop</button></div>
 </div>
 <div class="panel">
  <div>Trying: <span class="mono" id="text" style="font-size:17px"></span></div>
  <div class="big">nonce <span id="nonce">–</span> · tries <span id="tries">0</span></div>
  <div class="mono" id="hash">–</div>
  <div id="msg">Press Mine.</div>
 </div>
 <div class="panel">
  <div style="font-size:20px;font-weight:700">Same block, more zeros: real tries for our toy block 1</div>
  <table id="ladder"><tr><th>zeros</th><th>tries</th><th>about 16<sup>zeros</sup></th></tr></table>
  <div style="font-size:18px;margin-top:8px">One more zero means about 16 times more guesses. Checking a found nonce takes one hash.</div>
 </div>
</main>
<footer>Example block: block 1 of the Lecture 2 animation, with Riya pays Arif 500 and three more payments
 (a made-up teaching example); "root" is the fingerprint of its 4 payments. Hash: SHA-256 (NIST FIPS 180-4).
 Text hashed = block text + " | nonce " + the nonce, exactly as in the Python toy chain. The table keeps the block
 text as it is ("target 000" included) and changes only how many zeros the check asks for.</footer>
<script>
// ---------- SHA-256 in plain JavaScript (NIST FIPS 180-4) ----------
function sha256(msg) {
  const K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,
    0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,
    0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,
    0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,
    0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  const bytes = new TextEncoder().encode(msg);
  const L = bytes.length, total = ((L + 9 + 63) >> 6) << 6;
  const m = new Uint8Array(total); m.set(bytes); m[L] = 0x80;
  const bits = L * 8; const dv = new DataView(m.buffer);
  dv.setUint32(total - 8, Math.floor(bits / 4294967296)); dv.setUint32(total - 4, bits >>> 0);
  let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const W = new Uint32Array(64);
  const rotr = (x, n) => (x >>> n) | (x << (32 - n));
  for (let off = 0; off < total; off += 64) {
    for (let i = 0; i < 16; i++) W[i] = dv.getUint32(off + 4 * i);
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(W[i-15], 7) ^ rotr(W[i-15], 18) ^ (W[i-15] >>> 3);
      const s1 = rotr(W[i-2], 17) ^ rotr(W[i-2], 19) ^ (W[i-2] >>> 10);
      W[i] = (W[i-16] + s0 + W[i-7] + s1) >>> 0;
    }
    let [a, b, c, d, e, f, g, h] = H;
    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25), ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[i] + W[i]) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22), mj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + mj) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    H = [H[0]+a, H[1]+b, H[2]+c, H[3]+d, H[4]+e, H[5]+f, H[6]+g, H[7]+h].map(x => x >>> 0);
  }
  return H.map(x => x.toString(16).padStart(8, "0")).join("");
}
// Indian digit grouping (3 digits, then 2s: 11,38,124), written out so every browser shows the same
function inr(x) {
  let s = String(Math.trunc(x)), head = s.slice(0, -3), tail = s.slice(-3);
  while (head.length > 2) { tail = head.slice(-2) + "," + tail; head = head.slice(0, -2); }
  return head ? head + "," + tail : tail;
}
function blockText(text, nonce) { return text + " | nonce " + nonce; }
// find the first nonce whose hash starts with z zeros (used by the page and by the node check)
function mineSync(text, z, limit) {
  const target = "0".repeat(z);
  for (let n = 0; n < limit; n++) { const h = sha256(blockText(text, n)); if (h.startsWith(target)) return [n, h]; }
  return [-1, ""];
}
// ---------- the page ----------
const DEFAULT = __DEFAULT__, LADDER = __LADDER__;
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  $("block").value = DEFAULT;
  $("diff").oninput = () => { $("zeros").textContent = $("diff").value; };
  const tbl = $("ladder");
  for (const [z, t] of LADDER) tbl.insertAdjacentHTML("beforeend", `<tr><td>${z}</td><td>${inr(t)}</td><td>${inr(16 ** z)}</td></tr>`);
  let run = 0;
  $("stop").onclick = () => { run++; $("msg").textContent = "Stopped."; $("msg").className = "bad"; };
  $("mine").onclick = () => {
    const my = ++run, text = $("block").value.trim(), z = +$("diff").value, target = "0".repeat(z);
    let n = 0;
    $("msg").textContent = "Mining…"; $("msg").className = "";
    function chunk() {
      if (my !== run) return;
      const end = n + 4000; let h = "";
      for (; n < end; n++) {
        h = sha256(blockText(text, n));
        if (h.startsWith(target)) {
          $("nonce").textContent = n; $("tries").textContent = inr(n + 1);
          $("text").textContent = blockText(text, n); $("hash").innerHTML = `<b style="color:#CC2027">${h.slice(0, z)}</b>${h.slice(z)}`;
          $("msg").textContent = `Found! ${inr(n + 1)} tries to find it; anyone can check it with 1 hash.`;
          $("msg").className = "ok"; return;
        }
      }
      $("nonce").textContent = n - 1; $("tries").textContent = inr(n);
      $("text").textContent = blockText(text, n - 1); $("hash").textContent = h;
      setTimeout(chunk, 0);
    }
    chunk();
  };
}
if (typeof module !== "undefined") module.exports = { sha256, mineSync, blockText, DEFAULT, inr, LADDER };
</script>
</body></html>
"""
html = HTML.replace("__DEFAULT__", json.dumps(DEFAULT)).replace("__LADDER__", json.dumps(LADDER))
out = os.path.join(OUT, "1-03-proof-of-work-interactive.html")
open(out, "w").write(html); print("wrote", out)
