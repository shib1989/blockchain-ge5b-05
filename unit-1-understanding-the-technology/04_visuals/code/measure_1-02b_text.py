"""measure_1-02b_text.py — his last check 3 (20 Dec 2026): measure text sizes on REAL 1080p frames of the rendered
video 1-02b-how-a-blockchain-works-animation.mp4.

For each frame time: ffmpeg pulls the frame from the MP4 (1920x1080); the same frame is laid out again with matplotlib
only to find WHERE each text and each letter sits; the HEIGHT is then measured on the MP4 pixels (ink rows of one
capital letter or digit, ink = more than half the way from the background colour to the darkest/brightest pixel).
Prints, per item: font size in px (em) and the measured capital-letter height in px.
Run (from 04_visuals/code, after the video exists): python3 measure_1-02b_text.py
Writes the frames to /tmp/u1w-frames/ and the table to ../1-02b-how-a-blockchain-works-animation-text-sizes.txt
"""
import os, sys, subprocess, importlib.util
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
VIS = os.path.normpath(os.path.join(HERE, ".."))
MP4 = os.path.join(VIS, "1-02b-how-a-blockchain-works-animation.mp4")
FR = "/tmp/u1w-frames"; os.makedirs(FR, exist_ok=True)
sys.argv = [sys.argv[0], "none"]
spec = importlib.util.spec_from_file_location("anim", os.path.join(HERE, "make_how_it_works_animation.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
A = M.A
fig = M.plt.figure(figsize=(12.8, 7.2), dpi=150)
from matplotlib.font_manager import FontProperties


def mp4_frame(t, name):
    fn = os.path.join(FR, f"{name}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MP4, "-ss", f"{t:.4f}", "-frames:v", "1", fn], check=True)
    im = np.asarray(Image.open(fn).convert("RGB")).astype(int); assert im.shape[:2] == (1080, 1920); return fn, im


def char_height(im, txt, k):
    """Ink height (px) of character k of a one-line matplotlib text, measured on the MP4 frame im."""
    r = fig.canvas.get_renderer(); s = txt.get_text(); fp = txt.get_fontproperties()
    w = lambda u: r.get_text_width_height_descent(u, fp, ismath=False)[0] if u else 0.0
    bb = txt.get_window_extent(r); H = im.shape[0]
    x0 = bb.x0 + w(s[:k]); x1 = bb.x0 + w(s[:k + 1])
    crop = im[int(H - bb.y1):int(H - bb.y0) + 1, int(x0) + 1:int(x1)]
    bg = np.median(im[int(H - bb.y1):int(H - bb.y0) + 1, int(bb.x0):int(bb.x1) + 1].reshape(-1, 3), axis=0)
    d = np.abs(crop - bg).max(axis=2); ink = d > 0.5 * d.max()
    ys = np.where(ink.any(axis=1))[0]
    return int(ys[-1] - ys[0] + 1)


# (frame name, step key, fraction of the step, [(item name, pick(text), index of the capital/digit to measure)])
PLAN = [
    ("step2-beat1", "partshash", 5.5 / 12, [
        ("step-bar label '1 Genesis' (G)", lambda s: s == "1 Genesis", 2),
        ("step-bar label '2 Parts+Hash' (P)", lambda s: s == "2 Parts+Hash", 2),
        ("grey subtitle (S of SHA-256)", lambda s: s.startswith("header (6 fields)"), None)]),
    ("step2-beat2", "partshash", 11.5 / 12, [
        ("step-bar label '2 Parts+Hash' (P)", lambda s: s == "2 Parts+Hash", 2),
        ("grey subtitle (S of SHA-256)", lambda s: s.startswith("header (6 fields)"), None),
        ("step 2 hash line 1: text (R of Riya)", lambda s: s == "Riya pays Arif 50", 0),
        ("step 2 hash line 1: hash (digit 0)", lambda s: s == M.HD["ha"], 0),
        ("step 2 hash line 2: hash (digit 0, red)", lambda s: s == "0", None),
        ("step 2 heading 'Fingerprint = SHA-256' (F)", lambda s: s.startswith("Fingerprint = SHA"), 0)]),
    ("step7-mine", "mine", 9.5 / 10, [
        ("step-bar label '7 Mine' (M)", lambda s: s == "7 Mine", 2),
        ("grey subtitle (S of SHA-256)", lambda s: s.startswith("mining = proof"), None)]),
    ("recap", "summary", 4.0 / 5, [
        ("step-bar label '11 Tamper' (T)", lambda s: s == "11 Tamper", 3),
        ("grey subtitle (digit 1 of '11')", lambda s: s.startswith("all 11 steps"), 4)]),
]

rows = []
for name, key, frac, items in PLAN:
    t = A.at(key, frac); t = round(t * 24) / 24 + 0.5 / 24          # middle of one video frame
    fn, im = mp4_frame(t, name)
    A.frame(fig, t); fig.canvas.draw()
    for label, pick, k in items:
        cands = [x for x in fig.texts if pick(x.get_text())]
        if label.startswith("step 2 hash line 2"):                   # the red hash is drawn letter by letter
            r = fig.canvas.get_renderer()
            cands = sorted([x for x in fig.texts if len(x.get_text()) == 1 and x.get_text() == "0"
                            and abs(x.get_position()[1] - 0.122) < 1e-6], key=lambda x: x.get_position()[0]); k = 0
        txt = cands[0]
        if k is None:
            s = txt.get_text(); k = s.index("SHA") if "SHA" in s else s.index("PoW")
        ch = txt.get_text()[k]
        em = txt.get_fontsize() * 150 / 72
        rows.append((name, round(t, 2), label, txt.get_fontsize(), em, ch, char_height(im, txt, k)))

out = ["Text sizes measured on real 1920x1080 frames pulled from the MP4 (his last check 3, 20 Dec 2026).",
       "font px = font size in pixels (1 pt = 150/72 px at 1920x1080); caps px = measured ink height of one capital",
       "letter or digit on the video frame (in this font a capital is about 0.73 of the font size).", ""]
out.append(f"{'frame':<13} {'time s':>7}  {'item':<45} {'pt':>5} {'font px':>8} {'char':>5} {'caps px':>8}")
for name, t, label, pt, em, ch, hpx in rows:
    out.append(f"{name:<13} {t:>7.2f}  {label:<45} {pt:>5.1f} {em:>8.1f} {ch!r:>5} {hpx:>8d}")
open(os.path.join(VIS, "1-02b-how-a-blockchain-works-animation-text-sizes.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
