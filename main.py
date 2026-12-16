# 2 A.M. Bank Text: One Liner entry.
# Writes the single judged line to entry.txt in the output directory.
import os

LINE = (
    "Transaction approved: $199.99 haunted doll, 2:14 A.M. "
    "Balance $12.08. Now there are three of us awake."
)


def check_gate(text):
    # Bounty gate: UTF-8 text of 1 to 179 characters, not only
    # whitespace, delivered as a single line.
    if not 1 <= len(text) <= 179:
        raise ValueError("entry must be 1-179 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")


def main():
    check_gate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
