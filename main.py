"""Write the one-line late excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry, I was early, sat on the bed for one second, and woke up "
    "having accepted its counteroffer."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only whitespace, one line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
