"""how_numbers.py — kept only as a short way in: the numbers for the animation "How a blockchain works"
(1-02b-how-a-blockchain-works) now live in u1_numbers.py, the one source for every number in Unit I
(the video, the four decks, the figures and the 1-03 interactive). Since 20 Dec 2026 (1-02b replaced 1-02).

Run: python3 how_numbers.py   (the same as python3 u1_numbers.py: writes u1_numbers.json, whose "how" part is
also copied to how_numbers.json, and prints the summary)
"""
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "u1_numbers.py"), run_name="__main__")
