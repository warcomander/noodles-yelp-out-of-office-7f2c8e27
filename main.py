"""One-line Yelp review from a packet of instant noodles.

The packet narrates in first person: Sara goes offline on Slack,
eats all 510 calories over FINAL_v9 in the fridge light, then sends
'per my last message' — the noodles are her out-of-office reply.
Two stars: offline in name, answering messages in practice.
"""

import os

ENTRY = (
    "★★☆☆☆ At 2:18 a.m. Sara set Slack to 'offline,' ate all 510 "
    "calories of me over FINAL_v9 in the fridge light, and sent "
    "'per my last message' at 2:24 — I'm not dinner, I'm her "
    "out-of-office reply."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 199 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
