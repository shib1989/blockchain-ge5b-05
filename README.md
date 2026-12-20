# Blockchain (GE 5B-05) · lecture materials

Shibdas Bhattacharya, Assistant Professor, Department of CSE,
Supreme Knowledge Foundation (SKF) Group of Institutions, Mankundu, Hooghly.

Built from the session plan: 19 one-hour lectures in 5 units.

| Unit | Lectures | Topic |
|---|---|---|
| I | 1–4 | Understanding the technology |
| II | 5–8 | Applying blockchain in traditional business contexts |
| III | 9–12 | Blockchain and radical business innovation |
| IV | 13–16 | Risks, return and regulation |
| V | 17–19 | The future of blockchain |

## What is here
- `unit-*/02_slides/`: one deck per lecture, PPTX (with speaker notes) and PDF. Each deck has a hook, why this topic,
  a definition with one input and one output, outcomes, a unit map, a local worked example, Python with its real
  output, a real failure case, the next lecture, 3 things to remember, 3 MCQs, an "Answers for self-check" slide
  and Read more with book editions.
- Animations (1920×1080, no sound), each with a numbers file, contact sheet, storyboard and corrections note:
  - Unit I, Lecture 2: how a blockchain works, from the genesis block to mining, consensus and the chain (113 s).
  - Unit III, Lecture 11: a smart contract that holds the money for a jute order (escrow, 76 s).
- Interactive pages (open in a browser, work offline), one per unit: proof of work (L3), do you need a blockchain? (L6),
  token sale (L10), risk and value go / no-go (L14), paper-prototype builder (L19).
- `unit-*/04_visuals/code/`: every script and numbers file behind every number on a slide or in a video.
  Real-world facts sit in a facts table with the source link and the date read.
- `unit-*/07_sources.md`, `unit-*/lesson-plan-corrections.md`, `unit-*/README.md`.
- `shared/`: the slide kit (bc_base.js), the plot style, the animation tools and the deck checker.

All names, ledgers and amounts in the worked examples are teaching examples, not real records.

## Rebuild a unit
    cd unit-N-.../04_visuals/code
    python3 u<N>_numbers.py && python3 make_*figs.py
    NODE_PATH=<pptxgenjs node_modules> node make_slides.js
    python3 ../../../shared/post_answers.py ../../02_slides/*.pptx
    cd ../../02_slides && soffice --headless --convert-to pdf *.pptx
    python3 ../../shared/check_slides.py *.pptx

## Licence
CC BY-NC 4.0 (Creative Commons Attribution-NonCommercial 4.0 International).
See LICENSE.
