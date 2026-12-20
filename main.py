"""Toddler's One-Line Negotiation entry: write the one line to /output/entry.txt."""

from pathlib import Path

TEXT = "Not bedtime yet, I didn't say goodnight to the fridge and he hums when he's lonely."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exact text, no trailing newline: 83 characters, within the 1-120 gate.
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
