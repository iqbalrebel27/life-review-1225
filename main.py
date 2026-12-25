"""The Hallway Bucket — a one-line review of my own life in 2026."""

import os

TEXT = (
    "One star: in January he promised to fix the leaking roof, "
    "and now the hallway bucket has its own chair, name, and visiting hours."
)


def main() -> None:
    assert TEXT.strip() == TEXT and TEXT, "entry must be non-empty, unpadded"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be exactly one line"
    assert len(TEXT) <= 160, "entry must be at most 160 characters"
    print(TEXT)
    locations = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        locations.append(os.path.join(output_dir, "entry.txt"))
    # Fallback locations, each attempted independently.
    locations.extend(["/output/entry.txt", "output/entry.txt", "./entry.txt"])
    for path in locations:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
