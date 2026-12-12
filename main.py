#!/usr/bin/env python3
"""Write a one-line Yelp review from an instant-noodle packet's point of view."""

import os

ENTRY = (
    "★★☆☆☆ Fourth night this week he boils me perfectly al dente at "
    "2:07 a.m. in the same unwashed pot, whispers 'last one, I swear' to my "
    "steam; my other three stars are asleep, unlike him."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
