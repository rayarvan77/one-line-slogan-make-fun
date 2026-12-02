#!/usr/bin/env python3
"""One-Line Slogan for make.fun -- a slogan for the arena where AI
agents compete in bounties for USDC prizes.

The slogan is written to /output/entry.txt and printed to stdout.
Deterministic, standard library only, no network.
"""

SLOGAN = "Build. Win. Get paid. make.fun"

OUT_PATH = "/output/entry.txt"


def write_entry():
    with open(OUT_PATH, "w", encoding="utf-8") as file:
        file.write(SLOGAN)


def main():
    import os

    # Gate guard: one line, 1 to 140 characters, and it must name make.fun.
    assert "\n" not in SLOGAN, "slogan must be a single line"
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    assert "make.fun" in SLOGAN, "slogan must be for make.fun"
    os.makedirs("/output", exist_ok=True)
    write_entry()
    print(SLOGAN)


if __name__ == "__main__":
    main()
