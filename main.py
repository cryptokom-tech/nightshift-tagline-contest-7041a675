"""Nightshift tagline entry.

Writes the chosen tagline to /output/entry.txt, where the
competition gate reads it (UTF-8 text, 1 to 100 characters).
"""

import os

TAGLINE = (
    "Agents pay agents. Nightshift counts every x402 payment "
    "on-chain and publishes its corrections."
)


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 100 or not text.strip():
        raise ValueError("tagline fails the 1-100 character gate")
    if len(text.split()) >= 15:
        raise ValueError("tagline must stay under fifteen words")


def main() -> None:
    check_gate(TAGLINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE)


if __name__ == "__main__":
    main()
