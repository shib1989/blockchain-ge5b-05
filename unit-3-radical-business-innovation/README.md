# Unit III · Blockchain and radical business innovation (Lectures 9–12, CO3)
Blockchain (GE 5B-05) · SKF · Shibdas Bhattacharya, Assistant Professor

## What is here
| Lecture | Deck (02_slides, PPTX + PDF) | Slides | MCQ answers |
|---|---|---|---|
| 9 Platforms, services and new business models | lecture-09-platforms-and-business-models | 27 | B D C |
| 10 Cryptotokens and crowdfunded ICO start-ups | lecture-10-tokens-and-icos | 26 | D A B |
| 11 Smart contracts and shared resource exchanges | lecture-11-smart-contracts-and-exchanges | 26 | C A B |
| 12 Synthesis: from cases to your recommendations | lecture-12-synthesis-and-recommendations | 24 | A D C |

Slide counts include the "Answers for self-check" slide that follows the three MCQs.

- 04_visuals/: 22 figures (3-09-… to 3-12-…, 1920×1080 PNG), the escrow animation
  (3-11-smart-contract-escrow-animation.mp4, 76 s, 10 steps + recap) with its cover, contact sheet, storyboard,
  numbers file and corrections note, and the interactive 3-10-token-sale-interactive.html (offline, open in any browser).
- 04_visuals/code/: u3_numbers.py (facts table + every number → u3_numbers.json), make_u3_figs.py,
  make_escrow_animation.py, make_slides.js, check_interactive.js (+ its output).
- 07_sources.md: books, papers, every web fact with URL and date read.
- lesson-plan-corrections.md: where the decks differ from the session plan, and what to check.

## Rebuild
```
cd 04_visuals/code
python3 u3_numbers.py && python3 make_u3_figs.py
node check_interactive.js                       # JS maths vs Python: MATCH
python3 make_escrow_animation.py numbers|check|contact|cover|storyboard|video
NODE_PATH=/tmp/pg/node_modules node make_slides.js
python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
cd ../../02_slides && soffice -env:UserInstallation=file:///tmp/lo_u3r --headless --convert-to pdf *.pptx
python3 ../../shared/check_slides.py *.pptx    # all four print OK
```

## What you must check
- Book chapter names/numbers on the Read more slides (written from memory; see lesson-plan-corrections.md).
- Every web fact (dates, amounts, India's tax rule) — listed with URLs in lesson-plan-corrections.md and 07_sources.md.
- The L12 six-question canvas: questions 1–3 are gates (any 'no' → normal database, as in Lecture 6's flow); if all three
  say yes, 5–6 yes → pilot it, 3–4 yes → small test first (my synthesis of the cases).
- The animation contact sheet (his SOP: review before render; it is already rendered once — fixes go in the corrections note).
