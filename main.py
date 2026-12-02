"""One-liner entry for make.fun: Where the GPS Finally Gives Up.

The program writes a single line -- the words a navigation device says
out loud at the moment it finally gives up on you -- to entry.txt.

The line is 96 characters, inside the competition's 1-200 limit.
The ellipsis and em dash are part of the line, so it is written as
UTF-8 exactly as it appears in ENTRY.
"""

import os

ENTRY = "Recalculating… recalculating… I've rerouted you fourteen times. The map ends here — ask the cow."
LIMIT = 200


def run() -> None:
    """Write ENTRY to entry.txt inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= LIMIT, (
        f"entry is {len(ENTRY)} characters, outside the 1-{LIMIT} limit"
    )
    assert ENTRY.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
