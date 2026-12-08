#!/usr/bin/env python3
"""AI Shorts formula: caption highlight reserved for numbers, money, times.

The scarce highlight trains viewers to scan for the payoff figures.
"""
import os

ENTRY = (
    "0-2s FRAME alarm06:00 wallet\u2191 LINE:'My AI farmed testnet while I slept\u2014how much?' "
    "LOOP amount hidden.CAPTION word-by-word center bold; highlight ONLY numbers/$/times."
    "BEATS 2-12s 02:00/03:30/05:00 acts;12s re-hook 'one broke';end balance+tomorrow?"
    "TOOLS CapCut/TTS 9:16 30s daily."
)

def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
