"""One Line: The Funniest Excuse for Being Late to Work — a toddler ransom.

Setup, ransom, toy-oven reveal: one line, 122 characters, easy to say
out loud to a manager.
"""

LINE = (
    "Sorry I'm late — my neighbor's toddler hid my car keys, then charged "
    "me one juice box to reveal they were in his toy oven."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
