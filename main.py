"""Write the washing-machine entry line to entry.txt.

Deterministic, stdlib only, no input, no network.
Entry line is 160 characters.
"""

import os

ENTRY = "Every missing sock is accounted for in my ledger: one per load, non-refundable. You signed the terms when you pressed start. I don't lose socks. I invoice them."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
