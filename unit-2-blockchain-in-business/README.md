# Blockchain (GE 5B-05) · Unit II · Applying blockchain in traditional business contexts
Lectures 5–8 · CO2 (K3): apply criteria to decide when blockchain is the right business answer; how it drives value.
Shibdas Bhattacharya, Assistant Professor, CSE, SKF Group of Institutions.

## What is here
| File | What |
|---|---|
| `02_slides/lecture-05-disrupt-or-sustain.pptx` + `.pdf` | L5, 27 slides (ILO 2.1, 2.2) |
| `02_slides/lecture-06-when-is-blockchain-the-answer.pptx` + `.pdf` | L6, 27 slides (ILO 2.3, 2.4) |
| `02_slides/lecture-07-action-principles.pptx` + `.pdf` | L7, 26 slides (ILO 2.5, 2.6) |
| `02_slides/lecture-08-your-action-plan.pptx` + `.pdf` | L8, 25 slides, workshop (ILO 2.7, 2.8) |
| `04_visuals/2-0*.png` | 16 figures, 1920×1080 |
| `04_visuals/2-06-do-you-need-a-blockchain-interactive.html` | the unit's interactive: six yes/no questions (Wüst & Gervais 2018); works offline |
| `04_visuals/2-06-interactive-check.txt` | node check: page logic = Python logic on 5 cases (4 different answers) |
| `04_visuals/code/` | `u2_numbers.py` (facts table + every number + real Python outputs → `u2_numbers.json`), `make_u2_figs.py`, `make_interactive.py`, `check_interactive.js`, `make_slides.js` |
| `07_sources.md` | books, papers, every web source with URL and date read |
| `lesson-plan-corrections.md` | where the decks differ from the session plan, and what to check |

Every deck: title, hook, transition, definition (one input → method → one output), outcomes, unit map, content,
local worked example (Ganga Jute Co-op, example numbers), Python with its real output, a real failure case, bridge,
3 things to remember, 3 MCQs, "Answers for self-check" slide right after them, Read more. Speaker notes on every slide.
"Where this is used today": Broadridge DLR, banks settling short loans on a shared ledger (L5). No animation in this unit.

## Rebuild
```
cd 04_visuals/code
python3 u2_numbers.py && python3 make_u2_figs.py && python3 make_interactive.py && node check_interactive.js
NODE_PATH=/tmp/pg/node_modules node make_slides.js
python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
cd ../../02_slides && soffice -env:UserInstallation=file:///tmp/lo_u2r --headless --convert-to pdf *.pptx
python3 ../../shared/check_slides.py *.pptx
```

## Please check
See `lesson-plan-corrections.md`: chapter names (written from memory), the web facts (read 19 Dec 2026), the
course's own lists (score sheet, six action principles, eight-box plan), the Python choice for L6–L8, and whether
Changes made after the 20 Dec review are listed at the end of `lesson-plan-corrections.md`.
