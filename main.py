"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line: a single predicted lowest SOL price in USD for the
next 24 hours, followed by a few words on why.
"""

import os
from pathlib import Path

# One exact call, no range, no hedge: SOL breaks its $58.63 low after
# an 18% slide in a week, so the next 24 hours bottom at $57.80.
PREDICTION = (
    "$57.80 — SOL's lowest in the next 24 hours, after its 18% weekly "
    "slide breaks the $58.63 low."
)


MIN_LENGTH = 1
MAX_LENGTH = 180


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: UTF-8 text of 1-180 characters, one line.

    Returns the stripped text, or raises ValueError when it is empty,
    whitespace-only, more than one line, outside the gate, or missing
    the single exact price the judge needs to check the call.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or whitespace only")
    if len(cleaned) > MAX_LENGTH or len(cleaned) < MIN_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(cleaned)}"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if "$57.80" not in cleaned:
        raise ValueError("entry must name one exact predicted price")
    return cleaned


def write_entry(text: str, output_path: Path) -> None:
    """Write the entry as UTF-8 bytes, no final newline, then verify the
    round trip reads back byte-identical."""
    cleaned = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(cleaned.encode("utf-8"))
    if output_path.read_text(encoding="utf-8") != cleaned:
        raise ValueError("round-trip verification failed")


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    write_entry(PREDICTION, output_path)
    print(f"{PREDICTION} (characters: {len(PREDICTION)})")


if __name__ == "__main__":
    main()
