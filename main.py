"""Comb v3 (Akun 1) -- Make Fun one-liner.

Bounty: Sell a Comb to a Bald Man in One Line. A single sales line
selling something absurd to the person who needs it least. Judge
(pairwise, glm-5.3-flash) weighs: a real sales pitch first, then
conviction (thing named, price/reason/nudge), comic timing with
the laugh in the last few words, originality (an unexpected
product-person pair, NOT the comb and the bald man retold), and
economy of words.

Final line (122 chars, gate 1-199): an umbrella sold to a
goldfish. Price and promise up front ($3.99, dry in any storm),
a named buyer with proof (Nemo, 2, bought three last week),
punch in the last clause, played dead straight: he has never once
gotten wet. No em-dash.
"""

import os

PITCH = "This $3.99 umbrella keeps you dry in any storm."
PROOF = "Nemo, 2, a goldfish, bought three last week."
PUNCH = "He has never once gotten wet."


def build_entry():
    """Join pitch, proof and punch into the exact final line."""
    line = PITCH + " " + PROOF + " " + PUNCH
    assert 1 <= len(line) <= 199, "gate: entry must be 1-199 chars"
    assert "\n" not in line, "gate: entry must be a single line"
    return line


def write_entry(path, text):
    """Write directly (no temp file, no rename) and set mode 0644."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    assert text.endswith("He has never once gotten wet."), "punch must stay last"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), build_entry())


if __name__ == "__main__":
    main()
