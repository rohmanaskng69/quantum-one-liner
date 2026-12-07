#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one original quantum-themed one-liner to /output/entry.txt
and prints it to stdout. Deterministic: the same line, every run.
The line is 103 characters, inside the gate's 1-280 character limit.
"""

import os

# The line. Spoken by a quantum computer, in its own voice:
# indecision reframed as hyper-decisiveness — it has already decided
# everything; observation is the only thing still pending.
LINE = "I'm not indecisive \u2014 I'm in superposition. I have decided everything, I just haven't been observed yet."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
