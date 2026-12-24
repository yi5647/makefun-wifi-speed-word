"""One Word for Your Wi-Fi Speed — make.fun entry.

Writes one word for the Wi-Fi speed plus a note of at most
eight words (whole entry at most 180 characters) to
/output/entry.txt. "Glacial" sets the speed; a buffering wheel
lapping the download twice makes the slowness visible.
Revised: "lapped ... twice" is funnier than "beat" because
even the symbol of waiting is now faster than the connection.
Checked after running it: one word plus an eight-word note,
57 characters in all, inside the 180 cap.
"""
import os

ENTRY = "Glacial. A buffering wheel just lapped my download twice."


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
