#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices - make.fun entry.

Writes one line (170 characters) to /output/entry.txt, as the bounty
harness requires, and also prints it for local testing.
"""
import os

LINE = (
    "You chase red dots on screens all day, work to buy me food you won't eat, "
    "then beg for my affection \u2014 I respect the hustle, servant, "
    "but I'm still sitting on your laptop."
)


def main() -> None:
    assert len(LINE) <= 199, f"line too long: {len(LINE)}"
    assert "\n" not in LINE
    targets = {"/output/entry.txt"}
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.add(os.path.join(env_dir, "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
        except OSError:
            pass  # local run without write access: printing is enough
    print(LINE)


if __name__ == "__main__":
    main()
