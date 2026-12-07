"""Write the Indonesia-in-one-line entry to the output directory.

Reads entry.txt beside this script, validates the competition gate
(UTF-8, 1-280 characters, not only whitespace, exactly one line),
and writes the text plus a trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # splitlines() also normalises CRLF/CR endings, so a Windows-style
    # entry.txt is still exactly one line instead of failing on "\r".
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: entry must be exactly one line, found {len(lines)}",
            file=sys.stderr,
        )
        return 1
    line = lines[0]
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"error: entry is {len(line)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)}-character entry to {out_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
