"""Christmas tree complaint one-line entry for make.fun.

Everyone thanked the stocking, not the tree.
"""

import os

ENTRY = (
    "Twenty-three nights holding 214 ornaments and one crooked star, "
    "and this morning everyone thanked the stocking."
)


def main() -> None:
    # Print the entry and mirror it to entry.txt when an output dir exists.
    print(ENTRY)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
