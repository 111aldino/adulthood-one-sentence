"""Adulthood, Reviewed in One Sentence — entry program.

Writes one single-line store-review sentence about being an adult to
/output/entry.txt (UTF-8, no trailing newline). The line keeps the
buyer-complaint voice ("Would not recommend"), lands its joke on a
recognizable adult truth (the free trial ending, then paying monthly),
and names three specific adult experiences — bills, laundry, and
Sunday-night dread — in 19 words.
"""

import os

ENTRY_TEXT = "Would not recommend: the free trial ended at eighteen; now I pay monthly for bills, laundry, and Sunday-night dread."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
