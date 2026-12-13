"""Your Wallet's One-Line Yelp Review of Your Spending (make.fun entry).

Writes a single-line Yelp-style review, in the wallet's own voice, to
/output/entry.txt. Pure Python standard library only.
"""

import os

ENTRY = (
    "★☆☆☆☆ I am not a wallet, I am a drive-through window for 2 a.m. "
    "tacos, three subscriptions nobody opens, and an emergency twenty "
    "that has never once survived an actual emergency."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read the file back and verify it holds exactly the intended line,
    # so a truncated or mangled write fails loudly instead of scoring 0.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "read-back mismatch: entry.txt differs from ENTRY"
    assert written.strip(), "entry.txt must not be only white space"


if __name__ == "__main__":
    main()
