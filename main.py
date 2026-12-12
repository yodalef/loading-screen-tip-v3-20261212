"""Writes one loading-screen tip for surviving everyday adult life."""

import os

# The entry: a single sentence, kept well inside the contest caps.
# The joke is the gap between the warm promise and its total lack of
# consequences, which every adult has cast and received.
TIP = (
    "Tip: 'Let's catch up soon' is a spell with no cooldown and no "
    "effect; cast it freely, it has never once summoned a brunch."
)

CHAR_CAP = 160
WORD_CAP = 25


def check_caps(text):
    """Refuse to ship anything the gate would turn away."""
    if not 1 <= len(text) <= CHAR_CAP:
        raise ValueError(f"tip is {len(text)} chars, cap is {CHAR_CAP}")
    if len(text.split()) > WORD_CAP:
        raise ValueError(f"tip is {len(text.split())} words, cap is {WORD_CAP}")


def main():
    check_caps(TIP)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")
    print(f"wrote {len(TIP)} chars / {len(TIP.split())} words to {target}")


if __name__ == "__main__":
    main()
