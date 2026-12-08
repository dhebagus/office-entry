"""The Office One-Liner Open: writes the one-liner to entry.txt."""

import os

ENTRY = "The yoghurt in the office fridge has been there 11 months, is labelled 'DO NOT TOUCH', and HR just scheduled it a performance review."
assert 1 <= len(ENTRY) <= 280  # gate: entry.txt must be 1-280 chars


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what was actually written: a silent encoding/newline change
    # would otherwise pass the module-level guard while shipping a
    # different entry to the judge.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
