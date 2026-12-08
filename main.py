#!/usr/bin/env python3
"""Write one system-prompt sentence for AI coding agents to /output/entry.txt.

Deterministic: no time, no randomness, no network, no reads outside this repo.
The sentence targets two real failure modes (hallucinated APIs and the
broken verification loop of claiming success without running tests) and
closes both loops the agent would otherwise skip: verify the call against
the real docs/source, then run the tests before claiming it works.
"""

import os

SENTENCE = (
    "Verify every library call's exact name and signature in the installed "
    "docs or source, then run the tests before claiming it works; "
    "never invent an API."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
