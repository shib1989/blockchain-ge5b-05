# Blockchain (GE 5B-05) · Unit V · The future of blockchain

Lectures 17–19 (CO5), Shibdas Bhattacharya, Assistant Professor, SKF.

## What is here
| File | What it is |
|---|---|
| 02_slides/lecture-17-where-is-blockchain-going.pptx / .pdf | L17, 27 slides: eight emerging areas, each linked to an earlier unit (ILO 5.1, 5.2) |
| 02_slides/lecture-18-risks-and-solutions.pptx / .pdf | L18, 25 slides: six risks and a fix for each, risk → solution table (ILO 5.3, 5.4) |
| 02_slides/lecture-19-design-and-paper-prototype.pptx / .pdf | L19, 26 slides: workshop, design canvas, paper screens, peer-review rubric, course wrap-up (ILO 5.5–5.7) |
| 04_visuals/5-*.png | 15 figures, 1920×1080, made by the scripts |
| 04_visuals/5-19-paper-prototype-interactive.html | the unit's interactive page: pick the design parts, get a one-page prototype card with warnings (works offline) |
| 04_visuals/code/u5_numbers.py → u5_numbers.json | facts table (source + date read) and every number on the slides; runs the three Python slides |
| 04_visuals/code/make_u5_figs.py | the figures |
| 04_visuals/code/prototype_logic.py, make_interactive.py | the design rules (Python) and the page builder |
| 04_visuals/code/check_interactive.js, check_interactive_output.txt | page rules vs Python on 3 designs: MATCH |
| 04_visuals/code/test_page_script.js, test_page_script_output.txt | runs the page's whole script in node: the 4 examples, and "My own idea" opening empty with "Fill all 7 parts" |
| 04_visuals/code/make_slides.js | the three decks |
| 07_sources.md | books, papers, every web fact with URL and date read |
| lesson-plan-corrections.md | where the decks differ from the session plan; facts and choices to check |

MCQ answers (after the answers slide): L17 D, C, A · L18 B, C, D · L19 C, B, A (changed 20 Dec).

## Rebuild
```
cd 04_visuals/code
python3 u5_numbers.py && python3 make_u5_figs.py && python3 make_interactive.py && node check_interactive.js && node test_page_script.js
NODE_PATH=/tmp/pg/node_modules node make_slides.js
python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
cd ../../02_slides && soffice -env:UserInstallation=file:///tmp/lo_u5r --headless --convert-to pdf *.pptx
python3 ../../shared/check_slides.py *.pptx
```

## Please check
- The web facts (they change): list in lesson-plan-corrections.md, section 4.
- The eight L17 areas and six L18 risks (the session plan gives no list).
- Kaushik chapter numbers, if you want them on the Read-more slides.
- Section numbers of the Income-tax Act, 2025 (the slides use 115BBH and 194S).
