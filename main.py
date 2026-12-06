#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.
"""

LINE = (
    "I opened 47 tabs to fix one typo because tab 1 blamed tab 2, "
    "tab 2 blamed tab 3, and by tab 47 the typo had hired a lawyer "
    "and was countersuing for defamation."
)


def main() -> None:
    import os

    # The grader reads /output/entry.txt; honour MAKEFUN_OUTPUT_DIR when
    # set so the same program can be pointed at a local directory too.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
