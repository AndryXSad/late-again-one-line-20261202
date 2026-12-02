"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single line, the funniest excuse for being late to work,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, deterministic: the same line every run.

Design (see DESIGN.md): a neighbour's toddler locks the narrator in
the hallway and demands a biscuit as ransom — a deadpan report to
the boss, vivid specific detail, payoff on the last words, premise
the field is unlikely to use (no alarm, traffic or dog).
"""

import os

ENTRY = "My neighbour's toddler locked me in the hallway and demanded a ransom of one biscuit."


def main() -> None:
    # Guard the gate before writing: one line, 1-159 chars, not blank.
    # A bad line must fail loudly here, never ship as an invalid entry.
    line = ENTRY.strip()
    if not line or "\n" in line or len(line) > 159:
        raise ValueError("entry line fails the gate: must be one line, 1-159 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
