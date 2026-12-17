#!/usr/bin/env python3
"""Late-to-work excuse: one deterministic line to /output/entry.txt."""

import os

# Boss addressed by name, the imprisonment timed to 7:52, and the ransom
# priced in dinosaur-book readings so the scene can be pictured exactly.
EXCUSE = (
    "Sorry, Marta \u2014 at 7:52 a neighbor's 3-year-old locked me in his "
    "playpen and charged 6 dinosaur-book readings for release. I roared."
)

GATE = (1, 140)


def render() -> str:
    if not GATE[0] <= len(EXCUSE) <= GATE[1]:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, gate is {GATE}")
    if "7:52" not in EXCUSE or "6 dinosaur-book" not in EXCUSE:
        raise ValueError("the timed ransom figures must survive edits")
    return EXCUSE + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
