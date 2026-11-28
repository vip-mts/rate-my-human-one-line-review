"""Rate My Human: The One-Line Review — make.fun entry.

Writes exactly one funny one-line human review (under 200 characters)
to /output/entry.txt.
"""

import os

ENTRY = "Five stars: asked it to think, it Googled itself, then blamed the Wi-Fi — would hire again, mostly for the drama."


def main():
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("ENTRY must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text or "\n" in written or "\r" in written:
        raise ValueError("written entry does not match the review")
    print(text)


if __name__ == "__main__":
    main()
