"""One Packet, One Genius Upgrade.

Writes one vivid sentence (at most 180 characters) to /output/entry.txt:
the single best real-world upgrade that turns a packet of instant
noodles into a restaurant-grade bowl.

The upgrade: emulsify the seasoning oil with a knob of cold butter and
a splash of the noodles' own starchy cooking water, so the sauce turns
glossy and clings to every steaming strand -- the same butter-and-starch
emulsion trick a chef uses to finish pasta, applied to instant noodles.
"""

import os

ENTRY = (
    "Toss the drained noodles with a knob of cold butter and a splash "
    "of their starchy water until the seasoning oil turns into a "
    "glossy, salty sauce clinging to every steaming strand."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180


def validate_entry(line: str) -> str:
    """Enforce the bounty contract: one non-empty line, at most
    MAX_CHARS characters. Raises ValueError (not assert, so the check
    cannot be silenced by running Python with -O). The entry text
    itself is never altered."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back: the file on disk must be byte-identical to the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != entry:
            raise ValueError("written entry does not match")


if __name__ == "__main__":
    main()
