"""Write the alarm clock's one-sentence excuse to the grader's output file."""

import os

EXCUSE = (
    "I went on strike because you slap me into snooze nine times, "
    "keep a phone alarm as my secret replacement, and somehow I'm still "
    "the only one in this bedroom expected to have a work ethic after "
    "your 2:47-in-the-morning doomscrolling."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
