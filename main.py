#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

The pick: a black cat — Schrodinger's BTC. On 5 Dec 2026 a post-quantum
cryptography warning flushed $3.6B of leverage in hours and Bitcoin
flash-crashed to $40,833, its lowest since January 2024, before limping
back above $42k. The cat is alive and dead at once until you open the
app — the quantum joke is literally the news of the day.

Writes the single winning emoji to /output/entry.txt and prints it.
"""

from pathlib import Path

EMOJI = "\U0001F408\u200d\u2B1B"  # black cat: Schrodinger's BTC

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EMOJI, encoding="utf-8")
    print(EMOJI)


if __name__ == "__main__":
    main()
