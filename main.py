"""Last-$100 entry program.

Emits exactly one line about the final hundred dollars to entry.txt.
Destination order: $MAKEFUN_OUTPUT_DIR, then /output, then here.
The line is fixed text: no clock, no randomness, no input files.
"""

import os
from pathlib import Path


# The spend itself: a roof repair raced against the returning rains,
# framed as one settled promise to the person who sheltered everyone
# for decades before asking anything back.
LINE = (
    "Fix my mom's leaking roof before the rains come back \u2014 she "
    "sheltered everyone for decades; my last hundred settles one promise."
)


def target_paths():
    ordered = []
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if candidate and candidate not in ordered:
            ordered.append(candidate)
    return [Path(folder) / "entry.txt" for folder in ordered]


def try_write(text, paths):
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return True
        except OSError:
            continue
    return False


def main():
    line = " ".join(LINE.split())
    if not line or "\n" in line or len(line) > 280:
        raise SystemExit("entry line must be one line of 1 to 280 characters")
    if not try_write(line, target_paths()):
        Path("entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
