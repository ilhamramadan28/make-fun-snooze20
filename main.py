"""Alarm clock, fifth snooze: one deadpan line under 140 chars.

The clock texts its owner. Concrete morning detail beats a generic
wake-up joke, so the line names the broken 5am-run promise and the
blanket that replaced it. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), mode 0644.
"""

import os

LINE = (
    "Snooze five. Your 5am-run shoes are by the door filing a "
    "missing-person report, and your blanket just won custody of you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 139, f"entry length {len(text)} outside 1..139"
    assert "\n" not in text
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
