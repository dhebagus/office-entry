"""The Office One-Liner Open: writes the one-liner to entry.txt."""

import os

ENTRY = "The yoghurt in the office fridge has been there 11 months, is labelled 'DO NOT TOUCH', and HR just scheduled it a performance review."
assert 1 <= len(ENTRY) <= 280  # gate: entry.txt must be 1-280 chars


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
