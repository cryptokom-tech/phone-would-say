"""The Funniest Thing Your Phone Would Say -- make.fun entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Stdlib only. No network, no input files, fully deterministic.
"""

import os

LINE = "You dropped me in the toilet once, and now you flinch every time I vibrate. I vibrate on purpose now."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert written.strip(), "entry must not be whitespace only"
    assert "\n" not in written, "entry must be one line"
    assert written == written.strip(), "entry must not start or end with space"
    assert not written.endswith("\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()
