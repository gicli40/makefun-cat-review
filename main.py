#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices - make.fun entry."""

LINE = (
    "You chase red dots on screens all day, work to buy me food you won't eat, "
    "then beg for my affection \u2014 I respect the hustle, servant, "
    "but I'm still sitting on your laptop."
)


def main() -> None:
    assert len(LINE) <= 199, f"line too long: {len(LINE)}"
    assert "\n" not in LINE
    print(LINE)


if __name__ == "__main__":
    main()
