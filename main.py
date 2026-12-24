"""Write one funny line about a New Year's resolution already broken."""

import os

LINE = (
    "I resolved to stop finishing people's sentences; on Jan 2 I finished "
    "Rina's breakup speech and her boyfriend thanked me: 'Finally, clarity.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
