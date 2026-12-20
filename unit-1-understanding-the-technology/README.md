# Blockchain (GE 5B-05) · Unit I · Understanding the technology (Lectures 1–4, CO1)

## What is here
- `02_slides/` four decks, PPTX (with speaker notes) + PDF, each ending with 3 MCQs, then "Answers for self-check", then Read more:
  - `lecture-01-how-blockchain-began` (26 slides): nutshell of the subject, why it is taught, origins 2008–2022, market size by firm, geographies, players, India (e₹ pilots, 30% tax). MCQ answers C, B, D.
  - `lecture-02-protocols` (26): public / private / consortium, block anatomy (block 1: header + body), transaction flow, the animation 1-02b "how a blockchain works", nonce search, consensus (PoW, PoS, voting). MCQ A, D, B.
  - `lecture-03-design-principles` (25): hash fingerprint, avalanche, tamper test, mark-sheet check, proof-of-work interactive, privacy, keys and rights, right to erasure. MCQ B, C, A.
  - `lecture-04-business-framework` (25): 4-step framework walked through the Ganga Jute Co-op (example business), garbage in, pilot numbers, Walmart (where used today), TradeLens (failure), Unit I summary. MCQ D, A, C.
- `04_visuals/` 22 figures (1920×1080); the animation 1-02b `1-02b-how-a-blockchain-works` (`1-02b-how-a-blockchain-works-animation.mp4`, 113 s, 11 steps + recap, 1920×1080, 24 fps, H.264, no sound, 6.7 MB; with numbers file, storyboard, 6-frame contact sheet, cover, text sizes measured on the video, corrections note); it plays on the Lecture 2 video slide; the interactive `1-03-proof-of-work-interactive.html` with its check output; `old/` keeps the replaced 1-02 video and its files.
- `04_visuals/code/` every script: `u1_numbers.py` (the one source: facts table with sources, the toy chain with keys, signatures and Merkle roots, all numbers → `u1_numbers.json`; its part "how" is also copied to `how_numbers.json`), `how_numbers.py` (a short way in: runs u1_numbers.py), `make_u1_figs.py`, `make_how_it_works_animation.py`, `verify_1-02b_numbers.py` (re-hashes every block printed in the numbers file with hashlib), `measure_1-02b_text.py` (text sizes on real video frames), `make_interactive.py`, `check_interactive.js`, `make_slides.js`.
- `07_sources.md`, `lesson-plan-corrections.md` (what to check), `PROGRESS-u1.md`.

## The toy chain (other units may reuse it)
`04_visuals/code/u1_numbers.json` → `toy_chain`: the chain of the animation 1-02b. 4 blocks (0 genesis, 1, 2, 3), header text
`block i | prev <hash> | time <time> | root <Merkle root> | target 000 | nonce n`, SHA-256 must start "000".
Block 0 = "new coins to Riya 1000", nonce 566. Block 1 = "Riya pays Arif 500" + 3 payments, nonce 1619 (1,620 tries), hash 0000f7db….
The full animation data (keys, signatures, rival and fake blocks, tamper test) is in the part `how`.

## Rebuild
```
cd 04_visuals/code
python3 u1_numbers.py && python3 make_u1_figs.py
python3 make_how_it_works_animation.py numbers && python3 verify_1-02b_numbers.py
python3 make_how_it_works_animation.py check     # then: contact | cover | storyboard | video (about 6 min)
python3 measure_1-02b_text.py                     # after the video: text sizes on real 1080p frames
python3 make_interactive.py && node check_interactive.js
NODE_PATH=/tmp/pg/node_modules node make_slides.js
python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
cd ../../02_slides && soffice -env:UserInstallation=file:///tmp/lo_u1w --headless --convert-to pdf *.pptx
python3 ../../shared/check_slides.py *.pptx
```

## Review of 20 Dec 2026
His last checks on 1-02b (all blocks printed in full, step 2 in two beats, text sizes on real frames) and the render:
see `04_visuals/1-02b-how-a-blockchain-works-animation-corrections.md`, section "Last checks".
All fixes are listed in `lesson-plan-corrections.md` under "Changes after your review (20 Dec)" and
"1-02b replaces 1-02 (20 Dec)".

## Please check before teaching
See `lesson-plan-corrections.md`: chapter names (from memory), every web fact (with URL, read 19 Dec 2026), the tax
section numbers under the new Income-tax Act, the Lecture 4 framework (our own), and open the interactive once in a browser.
