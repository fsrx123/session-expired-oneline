"""Entry for make.fun bounty: Your Session Has Expired.

Writes the one-line entry to entry.txt in the output directory.
The output file contains only the entry text, with no trailing newline.
"""

import os

ENTRY = "Your session has expired. Please log in again \u2014 yes, again, like the last three times, while the form you spent twenty minutes on quietly deletes itself behind this message."


def main():
    # The output directory comes from MAKEFUN_OUTPUT_DIR, defaulting to "output".
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
