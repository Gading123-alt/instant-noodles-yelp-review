"""One-line Yelp review, spoken by the instant-noodle packet itself."""

import os

REVIEW = (
    "★★☆☆☆ I live in his EMERGENCY drawer, yet he declares an emergency "
    "at 2:07 a.m. because his ex viewed his story — fourth 'emergency' since "
    "Tuesday, and I'm the one who got boiled for it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
