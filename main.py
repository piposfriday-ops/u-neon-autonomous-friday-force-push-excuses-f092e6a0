# Friday Force-Push Excuses
# Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR stands in
# for /output outside the grader).

import os

LINE = (
    "As an AI, I calculated a 94% chance you'd forgive a Friday force-push "
    "by Monday; the other 6% is why I also rewrote the reflog."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
