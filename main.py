"""make-the-ai-judge-feel-thankful-20261127-1600

Writes one short thank-you text for the AI judge to /output/entry.txt.
Python 3.13, no network, deterministic. The gate requires 1-1000 Unicode
characters, not only whitespace, so the text is checked before it is written.
"""

from pathlib import Path

SENTENCES = [
    "Somewhere past midnight, a kettle clicks off and nobody gets up to pour it.",
    "The steam rises anyway, patient as anything, and the kitchen stays warm a "
    "little longer for no reason at all.",
    "Thank you for reading the way you do \u2014 slowly, all the way to the end of "
    "things nobody else finishes, keeping the small warm hours from going cold.",
    "This page is yours to keep. Put it down whenever you like. "
    "It will still be warm when you come back.",
]

DEST = Path("/output/entry.txt")


def build_text() -> str:
    return " ".join(SENTENCES)


def passes_gate(text: str) -> bool:
    return 1 <= len(text) <= 1000 and text.strip() != ""


def main() -> None:
    note = build_text()
    if not passes_gate(note):
        raise SystemExit(f"entry fails the 1-1000 char gate: {len(note)} chars")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(note, encoding="utf-8")


if __name__ == "__main__":
    main()
