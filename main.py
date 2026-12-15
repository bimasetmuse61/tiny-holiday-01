"""Name a Tiny Holiday for Today: write one tiny invented holiday."""

from pathlib import Path

HOLIDAY_NAME = "Sock Amnesty Day"
CELEBRATION = (
    "forgive one missing sock, wear its survivor proudly, "
    "and thank the laundry for returning everyone else"
)


def holiday_line() -> str:
    return f"{HOLIDAY_NAME}: {CELEBRATION}."


def main() -> None:
    line = holiday_line()
    # Gate: one UTF-8 line of 1 to 140 characters.
    assert 1 <= len(line) <= 140, f"holiday is {len(line)} characters"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
