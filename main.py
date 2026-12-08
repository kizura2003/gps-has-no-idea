"""The GPS Has No Idea Where You Are — one line from a lost GPS unit."""

import os

LINE = (
    "Recalculating... great news: your destination is 400 metres away; "
    "bad news: it is directly above you, this is a motorway, and I have "
    "already told everyone you have arrived."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
