#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry program.

Writes exactly one sentence to /output/entry.txt.
The sentence is embedded here; nothing is read from the network,
the environment, or any file outside this repository.
"""

import os

SENTENCE = (
    "Scatter golden pangrattato, breadcrumbs fried crisp in garlic oil, "
    "over the steaming noodles so each silky slurp ends in a buttery crackle."
)


def main() -> None:
    # Gate self-check: the scorer accepts 1-180 UTF-8 characters, not
    # whitespace-only, as a single sentence.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars, outside 1-180"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
