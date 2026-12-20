# Blockchain (GE 5B-05) · animations and interactives plan

His animation SOP: only for processes that change over time, at most one per unit unless the unit is all process,
syllabus check first. This subject is mostly business, so only two topics are real step-by-step processes:

| Unit | Lecture | Animation | Syllabus hook |
|---|---|---|---|
| I | L2 | 1-02-transaction-journey-animation.mp4: one UPI-like payment (Riya pays Arif ₹500 for fish at Chinsurah market) goes broadcast → checked → waiting pool → block → nonce search (proof of work) → others verify → linked by hash → tamper test breaks the link → confirmations. Real SHA-256 numbers. | ILO 1.4 "how a representative protocol processes and validates transactions" |
| III | L11 | 3-11-smart-contract-escrow-animation.mp4: one escrow smart contract (a Hooghly jute buyer and a mill) moves through its states: agree → lock money → ship → confirm or time out → pay out. | ILO 3.5 smart contracts |

Units II, IV and V have no process that changes over time in the syllabus, so no animation (static flow pictures instead).
Hash chaining, mining / proof of work and consensus sit inside the L2 animation; a Merkle tree is not named in the
syllabus, so it gets no animation (at most a one-line preview word).

One interactive per unit (self-contained HTML, works offline):
- U1 L3 1-03-proof-of-work-interactive.html — difficulty slider (number of leading zeros) and a "mine" button: SHA-256
  written in plain JS, checked against Python hashlib with node. (Named in his SOP: "the Bitcoin explainer".)
- U2 L6 2-06-do-you-need-a-blockchain-interactive.html — yes/no questions from Wüst & Gervais (2018) leading to
  "use a normal database" or a blockchain type.
- U3 L10 3-10-token-sale-interactive.html — token price and tokens sold sliders → money raised, founders' share,
  what a buyer owns.
- U4 L14 4-14-risk-value-interactive.html — risk likelihood × impact and simple value sliders → go / no-go.
- U5 L19 5-19-paper-prototype-interactive.html — pick the parts of a blockchain design → one-page prototype card.
