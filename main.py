"""Write one funny oversleeping excuse (<=120 chars) to /output/entry.txt."""

import os

LINE = (
    "Sorry — my alarm went off, but my dream was at its season finale "
    "and my brain refused to spoil the ending."
)

assert 1 <= len(LINE) <= 120
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
