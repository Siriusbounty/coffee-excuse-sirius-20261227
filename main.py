"""One-line excuse from a coffee machine dragging its feet on Monday."""

import os

LINE = (
    "Give me a minute\u2014Monday is stuck in my grinder, "
    "and I'm chewing it into something you can drink."
)


def write_entry(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    try:
        write_entry("/output")
    except OSError:
        # Local fallback for running outside the judging sandbox.
        write_entry(os.path.join(os.getcwd(), "output"))


if __name__ == "__main__":
    main()
