"""Entry generator: Sauvage at Home, One DIY Recipe.

A short do-it-yourself cologne recipe that recreates the Dior Sauvage
scent from its public notes: Calabrian bergamot on top, Sichuan pepper,
lavender and star anise in the heart, ambroxan and vanilla at the base.
Measurable proportions, mixing order, maceration time, final
concentration and the safety notes a home blender needs.
Writes the entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = """Sauvage-style DIY cologne, 10 ml (~15%): blend 0.6 ml bergamot oil, 0.35 ml lavender oil, 0.25 ml vanilla absolute, 0.2 ml ambroxan 10% solution, 3 drops Sichuan pepper oil and 2 drops star anise oil, then add 8.5 ml perfumer's alcohol. Shake, macerate 2 weeks in a cool dark place, shaking daily. Patch-test first; alcohol is flammable, so no flame, ventilate, and store sealed away from sun."""

LIMIT = 500


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
