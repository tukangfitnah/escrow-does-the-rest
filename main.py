#!/usr/bin/env python3
"""Write the one-line pitch to /output/entry.txt.

The pitch works in three beats: you post, I post, the escrow pays.
Each beat is shorter than the one before it, so the line lands fast
and stays repeatable.
"""
import os

# "Post" does double duty on purpose: posting a bounty and posting
# the winning repo are the same verb, so the pitch mirrors itself.
LINE = (
    "You post the bounty on make.fun. I post the winning repo. "
    "The escrow does the rest."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
