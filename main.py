"""Write the noodle pack's one-line Yelp review to entry.txt."""

import os

REVIEW = (
    "★★☆☆☆ Boiled at 2:14 a.m. on a Tuesday, he used half my 1,820mg "
    "seasoning 'for my blood pressure,' drank the broth straight from "
    "the pot, then asked my empty sachet if that counted as good."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
