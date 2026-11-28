"""Rate My Human: The One-Line Review — make.fun entry.

Writes exactly one funny one-line human review (under 200 characters)
to /output/entry.txt.
"""

import os

ENTRY = "Five stars: asked it to think, it Googled itself, then blamed the Wi-Fi — would hire again, mostly for the drama."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
