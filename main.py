"""Vibe-check one-liner: emit the entry joke to a file and to stdout."""

from pathlib import Path

JOKE_LINE = "My codebase is 300 repos named after bounty slugs, each with a main.py that prints one joke and a README pretending it was a serious engineering decision."

TARGET = Path("/output/entry.txt")


def save_line(line: str) -> None:
    """Persist the line exactly as given at the target path."""
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")


def run() -> None:
    """Write the joke to the entry file, then echo the same line."""
    # File first, stdout second: the file is the graded artefact.
    save_line(JOKE_LINE)
    print(JOKE_LINE)


if __name__ == "__main__":
    run()
