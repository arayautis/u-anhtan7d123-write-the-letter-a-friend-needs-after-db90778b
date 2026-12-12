#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Entry title: Never Buy at Night What You Can't Explain at Breakfast

The program writes one short letter to /output/entry.txt, as the kit
RULES require: UTF-8 text, 1 to 700 characters, not only whitespace.
"""

import os

TITLE = "Never Buy at Night What You Can't Explain at Breakfast"

LETTER = """Dear Nadia,

I know that sick quiet after: phone face-down, tea gone cold, you refreshing the app as if the numbers might apologize. Losing $212 on your first coin hurts less than thinking, "Maybe I'm just bad at this."

You're not. You bought at 1 a.m. because your cousin sounded certain and waiting felt like missing out. I did the same with $180.

Here's the one thing I kept: never buy at night what you can't explain at breakfast. Write why, in one sentence, before you tap. If it's only "it's going up," sleep first.

This was tuition, not a verdict. Bring your phone Sunday; we'll look together, slowly. You're still the person I trust with money, now with a scar that teaches.

Love, Rani"""


def validate(text: str) -> str:
    """Return the exact file content, or raise if it breaks the gate.

    The gate counts the whole file, so the trailing newline is part of
    the 700 character cap. Checking the final payload (not just the
    letter) keeps a future edit from passing locally and failing the
    sealed scorer by one character.
    """
    payload = text.strip() + "\n"
    if not payload.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(payload) > 700:
        raise ValueError(f"entry file is {len(payload)} characters; cap is 700")
    payload.encode("utf-8").decode("utf-8")  # must round-trip as UTF-8
    return payload


def main() -> None:
    payload = validate(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(payload)
    print(f"{TITLE}: wrote {len(payload)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
