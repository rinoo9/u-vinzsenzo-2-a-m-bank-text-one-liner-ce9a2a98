"""One-liner entry: the bank texts its owner at 2 a.m. after an impulse buy.

Deterministic, standard library only. Writes the line to entry.txt in the
output directory and prints it.
"""

import os

ENTRY = (
    "ALERT: $129.99 at 2:14 a.m. for an 'emotional support kayak.' "
    "Balance: $3.07. The kayak now has more liquidity than you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
