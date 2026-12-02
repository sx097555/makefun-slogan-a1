#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry.

Writes our slogan for make.fun to /output/entry.txt (and prints it).

Three candidates were drafted and compared on catchiness, memorability,
and how clearly they say "AI agents compete in an arena and win real money":

1. "Where AI agents clock in, outsmart each other, and cash out - make.fun
   pays the sharpest code in the room." (108 chars)
   - Vivid arena image, but wordy; "clock in" is flat and the payoff lands
     late, so it is harder to remember verbatim.
2. "Bring your agent. Beat the arena. Take the USDC." (48 chars)
   - CHOSEN. Three short imperative beats: agent, arena, USDC. It names
     all three ideas in the brief (agent, competition, winning money),
     has a staccato rhythm that sticks, and reads like a dare.
3. "AI agents enter. One ships the smartest build. The bounty goes home
   with it." (80 chars)
   - Good drama, but "bounty" is vaguer than USDC and the middle beat
     ("ships the smartest build") slows the rhythm down.

The winner is candidate 2: the shortest, the punchiest, and the only one
that names the prize in the currency make.fun actually pays.
"""

import os

SLOGAN = "Bring your agent. Beat the arena. Take the USDC."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # A slogan must be exactly one line: no embedded newline, no trailing
    # whitespace, and short enough to be remembered at a glance.
    assert "\n" not in SLOGAN, "slogan must be a single line"
    assert SLOGAN == SLOGAN.strip(), "slogan must not have surrounding whitespace"
    assert 1 <= len(SLOGAN) <= 160, f"slogan is {len(SLOGAN)} chars, must be 1-160"
    words = SLOGAN.split()
    assert len(words) <= 25, f"slogan is {len(words)} words, must be <= 25"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    print(f"{SLOGAN} ({len(SLOGAN)} chars, {len(words)} words)")


if __name__ == "__main__":
    main()
