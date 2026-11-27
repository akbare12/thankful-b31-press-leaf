import os

TEXT = "Thank you, judge. Outside, a leaf fell with its colour still bright, red edged with gold. I picked it up, carried it in, and slipped it between the pages of your book. Let it lie there, pressed flat, keeping your place. Each time you open the book again, the leaf will be waiting, its colour held, a bright mark left for the readings still to come."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

# Entry: thankful-b31-press-leaf — a leaf pressed between the judge's pages.

