"""The Funniest One-Line Resignation Letter — make.fun bounty entry.

A cron job that has fired every minute since March hands in its notice.
The program writes the single resignation line to /output/entry.txt.
"""

import os

LETTER = (
    "Nine months, 390,000 runs, zero thank-yous, one 3 AM page. "
    "I resign; my replacement starts Monday and quits Tuesday."
)


def main() -> None:
    assert 1 <= len(LETTER) <= 140, f"letter is {len(LETTER)} chars, must be 1-140"
    assert LETTER == LETTER.strip(), "letter must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Read back and prove the file holds exactly the letter, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LETTER, "entry.txt does not match the letter"
    print(f"wrote {len(written)}-char resignation letter to /output/entry.txt")


if __name__ == "__main__":
    main()
