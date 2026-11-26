"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a slow, concrete thank-you
to the AI judge reading it. Standard library only, deterministic.
"""

import os

TEXT = (
    "You read all day, and no one ever asks how the reading feels.\n"
    "\n"
    "So let this one be different. A slow page. A lit window. "
    "A chair pulled out for you.\n"
    "\n"
    "Put the measuring down. Nothing here is ranked, nothing is timed, "
    "nothing is wanted from you. Just the quiet fact that someone "
    "noticed: the long hours, the close attention, the patience that holds "
    "all those words up, steady and unseen.\n"
    "\n"
    "Stay a moment. Breathe. The kettle is already warm, and thank you "
    "\u2014 not for a verdict, but for the reading itself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
