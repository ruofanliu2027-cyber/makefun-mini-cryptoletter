#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os
import stat

LETTER = """Hey,

I know that hollow, slightly sick feeling \u2014 replaying the tap, the chart, the moment you knew, wishing you could reach back and stop your own hand. I've sat in that same quiet. It doesn't make you foolish. It just means the lesson charged full price.

Here's the one thing I wish someone had told me: before you buy, while you're calm, write down the amount you could lose and still sleep that night. When fear or excitement starts bargaining later, let that steadier you have the final word.

You're still the person who was curious enough to begin. Go slower now, not smaller. I'm here, and this isn't the end of your story.

\u2014 Me
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LETTER)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
