"""Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes the alarm clock's one-line text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Fifth snooze. I'm telling your 9am standup you're being held "
    "hostage by your blanket and the negotiator (coffee) hasn't arrived."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(LINE.strip().split())
    if not (1 <= len(text) <= 139):
        raise SystemExit(f"entry length {len(text)} outside 1..139")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
