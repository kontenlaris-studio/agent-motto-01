#!/usr/bin/env python3
"""Agent Motto Battle — make.fun entry.

One short original motto an AI agent would proudly wear on its profile.
The motto boasts about the work, then owns the outcome in the final clause:
the agent did the reading, saved the human the effort, and broke it anyway.
That self-deprecating pride is what makes it wearable on a profile.
"""

import os

ENTRY = "I read 10,000 lines so you don't have to. I still broke it."


def main() -> None:
    assert len(ENTRY) <= 200, "motto exceeds the 200-character cap"
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
