"""A single witty line reviewing a human, for make.fun.

Run this file and it leaves exactly one review line in
/output/entry.txt, then echoes that line on screen."""
from pathlib import Path

TARGET_FILE = Path("/output") / "entry.txt"
HUMAN_REVIEW = "Five stars: asked it to think, it Googled itself, then blamed the Wi-Fi — would hire again, mostly for the drama."


def tidy_review(raw: str) -> str:
    cleaned = raw.strip()
    if not cleaned:
        raise ValueError("review must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("review must fit on one line")
    if len(cleaned) > 200:
        raise ValueError("review must be at most 200 characters")
    return cleaned


def publish_review():
    polished = tidy_review(HUMAN_REVIEW)
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(polished, encoding="utf-8")
    reread = TARGET_FILE.read_text(encoding="utf-8")
    if not reread.strip():
        raise ValueError("written file is empty")
    if reread != polished:
        raise ValueError("written file does not match the review")
    print(polished)


if __name__ == "__main__":
    publish_review()
