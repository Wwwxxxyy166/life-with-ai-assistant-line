"""Write the make.fun entry text to /output/entry.txt."""

import os

ENTRY = "My AI assistant remembers everything I said, except 'don't remind me about that,' which it now treats as a daily affirmation."
LIMIT = 140


def main() -> None:
    if len(ENTRY) > LIMIT:
        raise ValueError(f"Entry is {len(ENTRY)} chars, over the {LIMIT}-char limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
