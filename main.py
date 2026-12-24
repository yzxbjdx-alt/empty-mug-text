"""Empty mug 3 p.m. text entry."""

import os

ENTRY = (
    "Marta, it's 3 and I'm empty. You've typed 'per my last email' "
    "9 times since; refill me before I send the 4 p.m. one to your boss."
)


def validate(entry):
    """Gate check: one line, at most 160 chars, addressed to Marta."""
    if "\n" in entry or len(entry) > 160:
        raise ValueError(f"entry must be one line of <=160 chars, got {len(entry)}")
    if not entry.startswith("Marta,"):
        raise ValueError("entry must name its recipient")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
