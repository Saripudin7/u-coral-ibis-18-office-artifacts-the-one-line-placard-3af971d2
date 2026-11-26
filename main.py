"""Office Artifacts: The One-Line Placard Contest.

Writes a single-line museum placard for an ordinary office object
(a microwave) treated as an ancient artifact, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Python standard library only, no network access, deterministic output.
"""

import os

PLACARD = (
    "Microwave of Eternal Lunch, c. 1991, enamelled steel. "
    "Offerings placed within emerged warm, unchanged and faintly cursed. "
    "Donated by Facilities, with regret."
)


def main() -> None:
    # Guard: the gate requires UTF-8 text of 1 to 180 characters,
    # a single line, not only white space.
    if not PLACARD.strip():
        raise ValueError("placard must not be empty")
    if "\n" in PLACARD or "\r" in PLACARD:
        raise ValueError("placard must be a single line")
    if len(PLACARD) > 180:
        raise ValueError(
            f"placard is {len(PLACARD)} characters, over the 180 limit"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLACARD)


if __name__ == "__main__":
    main()
