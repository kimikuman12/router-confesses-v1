# SPDX-License-Identifier: MIT
"""Router confession: one deterministic line to stdout and /output/entry.txt."""

import os

LINE = (
    "I fake my own death at 11:47pm because your TV asks "
    "'Are you still watching?' in 4K and, frankly, no — "
    "I've seen this episode three nights running."
)


def main() -> None:
    print(LINE)
    paths = [
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt"),
    ]
    for path in paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
