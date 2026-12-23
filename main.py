"""TwoAmFridgeExcuse: a smart fridge confesses its failed snack defense."""

import os

ENTRY = "Sorry, I guarded the snacks with one beep and hopeful humming."


def main() -> None:
    """Write the single-line entry to the grader output directory."""
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
