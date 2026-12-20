# 3-11 smart-contract escrow animation · corrections note
Blockchain (GE 5B-05) · Unit III · Lecture 11. Made 19 Dec 2026.

- Example: a Kolkata jute buyer and the Ganga Jute Co-op (example business). 500 bags × ₹100 = ₹50,000; buyer starts with
  ₹80,000; ship by day 10; shipped day 3; confirmed day 6. Deal fingerprint (SHA-256, first 16 hex) 90a2db42ae243a45;
  changed deal (₹5000) gives 5d957f2d69e82449. All numbers: 3-11-smart-contract-escrow-animation-numbers.txt.
- Steps (10 + recap, 76 s): Agree · Fingerprint · Lock · Ship · Early grab (rejected) · Confirm · Pay out · No ship ·
  Deadline · Refund · Recap (5 s). Each step 7 s (Fingerprint 8 s); the finished state holds about 2.5 s.
- Checked before render: contact sheet and full storyboard looked at; fixes made: messages moved below the hook line,
  recap row kept inside the frame, summary label. Smallest text 25 px (footer).
- Render: 1920×1080, 24 fps, H.264, yuv420p, no sound; decoded fully with ffmpeg (no errors); 3 frames looked at.
- His SOP asks to see the contact sheet first: 3-11-smart-contract-escrow-animation-contact-sheet.png. His fix list goes here.

## His fixes
(none yet)
