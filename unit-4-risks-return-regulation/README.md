# Blockchain (GE 5B-05) · Unit IV · Risks, return and regulation (Lectures 13–16, CO4)

Shibdas Bhattacharya, Assistant Professor, CSE, SKF. One deck per lecture, built from the session plan.

## What is here
| Lecture | Deck (02_slides, .pptx + .pdf) | Slides | MCQ answers |
|---|---|---|---|
| 13 Risks, problems and challenges (ILO 4.1, 4.2) | lecture-13-risks-and-challenges | 26 | C, D, B |
| 14 Assessing business value (ILO 4.3, 4.4) | lecture-14-business-value | 26 | B, A, D |
| 15 Buy-in and leadership support (ILO 4.5, 4.6) | lecture-15-buy-in-and-leadership | 25 | D, B, A |
| 16 Governance and regulation; Unit IV wrap-up (ILO 4.7, 4.8) | lecture-16-governance-and-regulation | 25 | A, C, D |

Each deck: title, hook, transition from the last lecture, why, definition (one input → one output), outcomes, unit
map, content, a worked example by hand, Python with its real output, a failure case (real and sourced), bridge,
3 things to remember, 3 MCQs, "Answers for self-check", Read more. Speaker notes on every slide.

- 04_visuals/: 23 pictures (4-13-… to 4-16-…, 1920×1080), the interactive page 4-14-risk-value-interactive.html
  (open in any browser; no internet needed) and 4-14-interactive-check.txt (JS vs Python, MATCH).
- 04_visuals/code/: u4_numbers.py (facts table with sources + every number; writes u4_numbers.json and checks the
  Python slides in py/), make_u4_figs.py, make_interactive.py, check_interactive.js, make_slides.js.
- 07_sources.md: books with editions and every web fact with its URL and date read.
- lesson-plan-corrections.md: where the decks differ from the session plan, and what to check.

## Rebuild
    cd 04_visuals/code
    python3 u4_numbers.py && python3 make_u4_figs.py && python3 make_interactive.py && node check_interactive.js
    NODE_PATH=/tmp/pg/node_modules node make_slides.js
    python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
    cd ../../02_slides && soffice -env:UserInstallation=file:///tmp/lo_u4r --headless --convert-to pdf *.pptx
    python3 ../../shared/check_slides.py *.pptx

## What to check
- India's rules (30% tax, 1% TDS, FIU-IND, e₹, National Blockchain Framework, Income-tax Act 2025) as read on
  19–20 Dec 2026: rules change, check the latest before Lecture 16.
- Book chapter names on Read more slides (no numbers given).
- The Python calculators in place of a toy chain for these business lectures.
- No animation in this unit (none was planned).

## After his review (20 Dec 2026)
See "Changes after your review (20 Dec)" in lesson-plan-corrections.md: new real cases (Parity L13, Project Jasper L14,
B3i L15, Bitcoin Cash split L16), new MCQ letters, notes without build labels, India's law status as of Dec 2026.
The picture 4-16-dao-fork.png is replaced by 4-16-bitcoin-cash-fork.png.
