"""Sauvage at home: one DIY recipe - make.fun bounty entry.

A single-paragraph recipe for a Sauvage-style DIY cologne in a 10 ml
batch at roughly 15% concentration. The entry lists the oils and the
alcohol in blending order, then the maceration, safety and storage
notes, so the whole recipe reads as one self-contained instruction.
The amounts add up to a 10 ml batch, and the safety warning at the
end is part of the entry itself, not an afterthought.
"""

import os

ENTRY = """Sauvage-style DIY cologne, 10 ml (~15%): blend 0.6 ml bergamot oil, 0.35 ml lavender oil, 0.25 ml vanilla absolute, 0.2 ml ambroxan 10% solution, 3 drops Sichuan pepper oil and 2 drops star anise oil, then add 8.5 ml perfumer's alcohol. Shake, macerate 2 weeks in a cool dark place, shaking daily. Patch-test first; alcohol is flammable, so no flame, ventilate, and store sealed away from sun."""

LIMIT = 500


def main():
    text = ENTRY
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Characters: {len(text)}")


if __name__ == "__main__":
    main()
