# 1-02b how a blockchain works animation · corrections note

Blockchain (GE 5B-05) · Unit I · Lecture 2 (ILO 1.4) · planned file 1-02b-how-a-blockchain-works-animation.mp4
Rendered on 20 Dec 2026 after his last checks: 1-02b-how-a-blockchain-works-animation.mp4, 113 s, 1920×1080,
24 fps, H.264 (yuv420p), no sound, 6.7 MB. Also: numbers, storyboard (all 12 frames), 6-frame contact sheet, cover,
text sizes measured on the video (see "Last checks" at the end).

## Length and steps (after round 2, his speed plan, 20 Dec 2026)
113 s = 11 steps + 5 s recap: inside the SOP (8–12 steps, 60–120 s). Steps exactly as his speed plan:
1 Genesis 8 s · 2 Parts+Hash 12 s · 3 Keys+Sign 10 s · 4 Verify 8 s · 5 Pool 8 s · 6 Merkle 10 s · 7 Mine 10 s ·
8 Consensus 12 s · 9 Fork 10 s · 10 Chain 8 s · 11 Tamper 12 s · recap 5 s.
Every step ends on a still, finished picture for at least 2 s (Mine and Tamper at least 3 s); the check mode proves it
on rendered 1920×1080 frames. (Round 0 was 142 s, 13 steps; round 1 was 117 s.)

## One example all the way (example names and amounts)
Block 0 (20 Dec 2026, 09:50) gives Riya 1000 new coins. Pool: Riya pays Arif 500, Arif pays Mina 200, Mina pays
Tapan 100, Tapan pays Riya 50, Riya pays Mina 30. Miner A puts the first four in block 1 (10:00). Miner B's rival
block 1 (10:00) has Riya pays Arif 500 and Riya pays Mina 30. Block 2 (10:10, on A's block): Arif pays Tapan 100,
Mina pays Riya 20. Block 3 (10:20): Riya pays Mina 30.
Every number is in 1-02b-how-a-blockchain-works-animation-numbers.txt, made by code/u1_numbers.py (the one source for
Unit I since round 2) and checked again by code/make_how_it_works_animation.py.

## Choices to confirm (from round 0, still open)
1. Keys and signatures come before Lecture 3 (design principles: security), which teaches them. Here they are an
   overview (what a key does, sign, check), not the rules. Keep the video in Lecture 2, or move it to Lecture 3, or
   show it again at the end of Unit I?
2. Simplified on purpose (said in small words on screen where it matters):
   - the block hash is SHA-256 of the header text once (Bitcoin: binary header, SHA-256 twice);
   - a Merkle leaf is the fingerprint of the payment text only (Bitcoin also fingerprints the signature);
   - the address is the first 10 hex letters of SHA-256(public key) (Bitcoin uses RIPEMD-160 and Base58);
   - demo keys come from fixed numbers so every run is the same (never make real keys this way);
   - the block reward is one line in step 7, marked "(reward payment left out here)".
3. Signatures are real ECDSA on secp256k1 (the curve Bitcoin uses), with deterministic signing. On screen: Riya's
   signature checks valid; with "5000" it fails; with Arif's public key it fails.
4. Consensus step: the fake block has good proof of work (hash 00023e…) but one bad signature (Arif pays Tapan 300,
   signed with Tapan's key), so node 4 rejects it. The node is still labelled "Cheat" (kept until he says otherwise).
5. The contact sheet shows steps 2 Parts+Hash, 3 Keys+Sign, 6 Merkle, 7 Mine, 8 Consensus and 11 Tamper. The
   storyboard shows all 12 frames.

## Please check (web fact on screen)
- "Bitcoin's genesis block: 3 Jan 2009, by Satoshi Nakamoto (a pen-name)" (step 1, small grey line).
  Source: https://en.bitcoin.it/wiki/Genesis_block (written from memory, please check).

## Fix list from his review (round 1, 20 Dec 2026, his words)

"1-02b HOW A BLOCKCHAIN WORKS: FIXES BEFORE RENDER (20 Dec 2026)

MUST FIX
1. Two videos in one lecture tell the same story with different numbers.
   1-02 (already made): "Bank pays Riya 1000" is in block 1. "Riya pays Arif 500" is
   block 2, nonce 617, hash 0003fe...
   1-02b: "new coins to Riya 1000" is genesis block 0. "Riya pays Arif 500" is in
   block 1, nonce 4608, hash 0001f9...
   Students will mix them up. Also, the SOP allows only one animation per unit.
   Decide: 1-02b REPLACES 1-02, or 1-02 is cut down to the parts 1-02b lacks.
   If both stay, use one chain and the same numbers in both.
2. Confirmations clash. Step 12 says "Block 1 now has 1 confirmation (one block on top
   of it)". 1-02 counts the block itself as 1, which is also Bitcoin's rule.
   Fix: "Block 1 now has 2 confirmations (its own block + one on top)".
3. 13 steps + recap is longer than the SOP allows (8–12 steps, 60–120 s).
   Fix: merge Keys + Sign into one step, and Hash + Parts into one step. That gives
   11 steps. If 1-02 stays, also drop Pool and Tamper here, since 1-02 already shows them.
4. Step 7 Pool: the note says "the payer has the money (Riya starts with 1000)".
   But Arif, Mina and Tapan start with 0. So "Arif pays Mina 200" fails that check.
   Fix: add one line: "Arif can pay because Riya's 500 comes first in the same block",
   or give everyone coins in genesis.

SMALL FIXES
5. Times: genesis is 2026-12-01 09:00 but block 1 is 2026-12-20 10:00. Step 12 then
   shows 09:00, 10:00, 10:10, which looks like a 60-minute gap and then a 10-minute gap.
   Fix: put all three on the same date: 09:50, 10:00, 10:10.
6. Step 13: say the strongest point clearly. Even after redoing 3 blocks (7,213 tries),
   Riya's signature still fails. So the cheat can never make the edit pass.
   Fix: "Even if he redoes all 3 blocks, the signature check still says no."
7. Step 4: the line "Arif, Mina and Tapan have their own pairs" shows 10-character
   values (90397b66be...). Those are addresses, not keys, and step 6 shows Arif's key
   as 033f37... Fix: "...have their own keys; their addresses:".
8. Step 9 says "The winner earns new coins (block reward)". But block 1 holds no reward
   payment. Add "(reward payment left out here)" in small text, or add it to block 1
   and recompute.
9. The recap has 9 boxes. It leaves out Fork and Tamper. Add them, or use one end box:
   "Fork / Tamper".
10. Text size: these look smaller than 24 px at 1080p, so check them on a real frame:
    step-bar labels, grey subtitle lines, step 9 "first tries..." line,
    step 10 red reject reason, step 4 demo-key line, footer.
11. Speed: steps 10 (consensus table) and 13 (tamper) carry the most reading.
    Give them 10–12 s each."

## What was done (round 1, stage 1 again: numbers, storyboard, contact sheet, cover; no video)
Step numbers below are the NEW ones (old step in brackets).
1. Not done: he decides (replace 1-02, or cut 1-02 down). Both chains kept as they are. With the new times, 1-02b's
   block 1 is now nonce 1619, hash 0000f7… (1-02 still: block 2, nonce 617, hash 0003fe…), so the clash stays until
   he decides. Pool and Tamper kept (dropping them depends on item 1).
2. Done. Step 10 Chain (old 12): "Block 1 now has 2 confirmations (its own block + one on top)." Step 11 Tamper
   (old 13) follows the same rule: "Block 1 now has 3 confirmations (its own block + 2 on top): harder to change."
   The script counts confirmations with the block itself as 1 and asserts 2 and 3.
3. Done. Parts + Hash → step 2 "Parts+Hash" (block 0 header and body on top, the SHA-256 avalanche demo below);
   Keys + Sign → step 3 "Keys+Sign" (three key cards on top, the signing below). 11 steps, 117 s (≤ 120 s).
4. Done with the one-line fix (no genesis change). Step 5 Pool now says: "Riya starts with 1000. Arif can pay because
   Riya's 500 comes first in the same block. Same for Mina, then Tapan." how_numbers.py asserts, payment by payment,
   that after genesis only Riya has coins, that Arif, Mina and Tapan each pay only from the payment just before
   theirs in block 1, that the pool order works, and that the swapped order would fail.
5. Done. Genesis 2026-12-20 09:50, block 1 10:00 (and miner B's block 1, and the fake block), block 2 10:10,
   block 3 10:20. All hashes and nonces recomputed (see the numbers file; changed values below).
6. Done. Step 11 Tamper has, in a grey band: "Even if he redoes all 3 blocks, the signature check still says no."
   The hook line now names him: "A cheat changes 500 to 5000: the hash and the link break". New redo count: 16,187
   tries (was 7,213).
7. Done. Step 3: "Riya's keys (demo values). Arif, Mina and Tapan have their own keys; their addresses:".
8. Done. Step 7 Mine: "The winner earns new coins (block reward)." + small grey "(reward payment left out here)".
9. Done. Recap now has 11 boxes, one per step, in step order: Genesis → Parts & hash → Keys & sign → Verify → Pool →
   Merkle root → Mining → Consensus → Fork → Chain → Tamper (box width = measured text width).
10. Done. Smallest text anywhere is now 14.5 pt = 30 px (was 12 pt = 25 px). Raised: step-bar labels 12 → 15 pt
    (31 px), grey subtitle lines 15 → 17 pt (35 px), "first tries" line 16 → 17 pt (35 px), red reject reason
    13.5 → 15 pt (31 px), demo-key line 17 → 18 pt (37.5 px), footer 12 → 15 pt (31 px), recap boxes 14 → 16 pt.
    The check mode now (a) fails on any text under 14.5 pt, (b) renders real 1920×1080 frames and prints each named
    item's font size and drawn (ink) height in pixels, and (c) flags text on text, text off the frame, text over the
    title or under the watermark, and step labels wider than their box. Capital letters at 31 px font size are
    about 23 px tall.
11. Done. Step 8 Consensus 12 s, step 11 Tamper 12 s.
Also: "Cheat" label kept. Pronouns in on-screen lines about Riya replaced by her name ("Riya's public key"), except
his own sentence in item 6, kept word for word.

## Changed real numbers (round 0 → round 1)
- Genesis block 0: time 2026-12-01 09:00 → 2026-12-20 09:50; nonce 14716 → 566; hash 00088ebcc36f… → 00072000202667ae…
- Block 1 (miner A): nonce 4608 (4,609 tries) → 1619 (1,620 tries); hash 0001f9899761… → 0000f7db9ee0… (root 0c34ea60… unchanged)
- Block 1 (miner B): nonce 647 → 539; hash 000d47ceed1d… → 000131dd9c48…
- Block 2: nonce 8844 → 3190; hash 0003a8… → 000f6a0b7085…
- Block 3: nonce 504 → 571; hash 000db9… → 000010373a3d…
- Fake block 1: nonce 1458 → 646; hash 00067f1c5996… → 00023e2ad7e6…
- Tamper: edited block 1 hash 0862ea… → e62067a294af…; redo 7,213 tries → 16,187 tries (8,545 + 851 + 6,791)
- Not changed: keys, addresses, signatures, the hash demo (59 of 64 characters change), all Merkle roots.

## Round 2 (20 Dec 2026): his speed plan, and "1-02b REPLACES 1-02" (his words)

"1-02b SPEED PLAN (11 steps + recap)
1  Genesis            8 s
2  Parts + Hash      12 s   (64-character hash, 59 red letters to read)
3  Keys + Sign       10 s
4  Verify             8 s
5  Pool               8 s
6  Merkle            10 s   (4 → 2 → 1, build it level by level)
7  Mine              10 s   (show the tries counting up, then hold 3 s on 4,609)
8  Consensus         12 s   (table with 4 nodes; show rows one by one, cheat row last)
9  Fork              10 s
10 Chain              8 s
11 Tamper            12 s   (red break, then the signature fails, hold 3 s)
   Recap              5 s
TOTAL               113 s"

"IF 1-02b REPLACES 1-02, ALSO CHANGE THESE
1. Step 10 (Chain): add the confirmations line from 1-02:
   "Block 1 now has 2 confirmations (its own block + one on top). Big payments wait for more."
2. Lecture 2 deck: the slides use block 2, nonce 617, prev 000a5e2a…, hash 0003fecd…,
   "Bank pays Riya 1000" and the Python output "block 1: nonce 1075 / block 2: nonce 617".
   Change them to the 1-02b chain: genesis block 0 "new coins to Riya 1000", nonce 14716;
   Riya pays Arif 500 in block 1, nonce 4608, 4,609 tries, hash 0001f9…
   Re-run the Python slide with the 1-02b header format so the output is real.
   Change the "Play the 84-second animation… ten steps" note to 113 s and 11 steps.
3. Lecture 3 deck: change the recap "block 2, nonce 617" and the tamper numbers
   (e827d8…, 14,018 tries) to the 1-02b numbers (0862ea…, 7,213 tries).
   Re-run the tries ladder (6 / 618 / 618 / 52,513 / 11,38,124) on the new block 1 header.
4. 1-03 proof-of-work interactive: change the default block text to the 1-02b block 1
   header (prev 00088ebc…, root 0c34ea60…). Check that Mine finds nonce 4608 in 4,609 tries.
   Update the table under it from the same script.
5. Make u1_numbers.py the one source: rebuild it for the 1-02b chain. Every number in
   the video, the decks and 1-03 then comes from it.
6. Move the old 1-02 files (mp4, storyboard, contact sheet, numbers, corrections) to an
   "old" folder. Do not leave them in 04_visuals."

### Number mapping (his list quotes the first storyboard; round 1's date fix changed them; we use the current ones)
| his number | current number (u1_numbers.py) |
|---|---|
| genesis nonce 14716, hash 00088ebc… | nonce 566 (567 tries), hash 00072000202667ae… |
| block 1 nonce 4608, 4,609 tries, hash 0001f9… | nonce 1619, 1,620 tries, hash 0000f7db9ee08c1e… |
| block 1 root 0c34ea60… | 0c34ea60… (unchanged) |
| tamper hash 0862ea…, 7,213 tries | e62067a294af…, 16,187 tries (8,545 + 851 + 6,791) |
| ladder 6 / 618 / 618 / 52,513 / 11,38,124 (old block 2) | 14 / 96 / 1,620 / 1,620 / 33,73,814 (block 1 header) |

### What was done (stage 1 again: numbers, storyboard, contact sheet, cover; no video)
A. Speed plan: step lengths exactly as his plan (asserted), 113 s. Staged builds checked on frames: Merkle builds 4
   leaves, then the 2 middle boxes, then the root; Mine shows nonce 0, 1, 2, 3 one by one, then counts up to 1619 and
   holds 4 s on "found after 1,620 tries" (the speed plan's 3 s on the final count); Consensus shows node rows 1, 2, 3
   one by one, then the cheat's row last; Tamper shows the red break first, then "Riya's signature no longer fits:
   fails", and everything is on screen by 8.4 s, so the end holds 3.6 s. Parts+Hash keeps the 64-character hash with
   59 red letters (12 s). The storyboard frames are taken at 97% of each step, so they show the finished states.
B1. Done: step 10 Chain now ends "Block 1 now has 2 confirmations (its own block + one on top). Big payments wait for
   more." (lines moved up so nothing sits on the footer).
B2–B4. Decks and the interactive: see lesson-plan-corrections.md, section "1-02b replaces 1-02 (20 Dec)".
B5. Done: u1_numbers.py is the one source; the animation reads u1_numbers.json (part "how"); how_numbers.py only runs
   u1_numbers.py. how_numbers.json is rewritten as a copy and is byte-for-byte the same numbers as before.
B6. Done: old 1-02 files moved to 04_visuals/old/ (code in old/code/), with a README there. Nothing deleted.

## Last checks (20 Dec 2026, his words)

"1-02b: LAST CHECKS (20 Dec 2026)
1. Step 11 "16,187 tries" and the block 2 and 3 hashes (000f6a…, 000010…): I could not
   rebuild them, because block 2's two payments are not shown. Make sure the numbers
   script prints them.
2. Step 2 is the busiest frame. Build it in two beats: the header table first (6 s),
   then the avalanche lines (6 s).
3. After render, open one real 1080p frame. Check that the step-bar labels, grey
   subtitles and the step 2 hash lines are about 24 px.

NOTE: my earlier list for the Lecture 2/3 decks and the 1-03 interactive used the
old numbers. Use these new ones instead:
genesis nonce 566, hash 00072000…; block 1 nonce 1619 (1,620 tries), hash 0000f7db…;
tamper hash e62067…, redo 16,187 tries."

### What was done
1. Done. u1_numbers.py and the numbers file now print every block in full: block 0, block 1 (miner A), miner B's
   block 1, block 2, block 3, the fake block 1, the tampered block 1 (500 → 5000, old nonce kept) and the redo of
   blocks 1, 2 and 3. For each: the payments, the Merkle root, the nonce and tries, the full header text that is
   hashed, and the full hash. Block 2's two payments: "Arif pays Tapan 100", "Mina pays Riya 20" (nonce 3190, 3,191
   tries, hash 000f6a0b7085…). Block 3: "Riya pays Mina 30" (nonce 571, 572 tries, hash 000010373a3d…).
   Redo work: block 1 nonce 8544 (8,545 tries) → block 2 nonce 850 (851 tries) → block 3 nonce 6790 (6,791 tries);
   8,545 + 851 + 6,791 = 16,187 tries. The new script code/verify_1-02b_numbers.py reads the numbers file and, with
   hashlib only, re-hashes every printed header, rebuilds every Merkle root from the printed payments, checks the
   tries, the target and every link, and the 16,187 total: all 10 blocks verified. (A test with one changed nonce
   makes it stop with an error, as it should.) Old numbers did not change.
2. Done. Step 2 (12 s) now has two beats. Beat 1 (0–6 s): the header table, the body and the block hash appear,
   all in place by 3.9 s, then the picture stays still for 2.1 s. Beat 2 (6–12 s): the fingerprint heading, the two
   SHA-256 lines (59 red letters) and the red avalanche line, all in place by 9.1 s, then still for 2.9 s. The
   check mode proves both stills on rendered frames. Total still 113 s.
3. Done on real frames pulled from the MP4 (code/measure_1-02b_text.py; table in
   1-02b-how-a-blockchain-works-animation-text-sizes.txt). Font size / measured capital height:
   - step-bar labels: 31 px font, capitals 23 px (frames at 13.5 s, 19.5 s, 65.5 s, 112 s);
   - grey subtitle lines: 35 px font, capitals 27 px;
   - step 2 hash lines: 31 px font; capital R 23 px, digits 24 px (both lines, navy and red).
   So all three are above 24 px font size (capital letters about 23–27 px tall). No second render was needed.
NOTE (new numbers): already in use everywhere (video, decks, 1-03 interactive); see the mapping table above.
