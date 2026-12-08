"""Write a one-line prediction of Solana's lowest price in the next 24 hours."""

import os

ENTRY = (
    "$54.37 — SOL just lost $58.58 after a failed $62.03 reclaim, down 19% "
    "on the week; momentum sellers sweep toward Dec 5's $53.02 wick before "
    "any real bid steps in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
