#!/usr/bin/env python3
"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt next to this script (falling back to a single line on
stdin when entry.txt is absent, e.g. at scoring time), validates it
(one line, 1-140 characters, not only whitespace, no control
characters, UTF-8), and copies it to the output directory (default
/output) with mode 0644. On invalid entry, exits 1 and writes no file.

Kèo rule: the entry is exactly one line, so surrounding whitespace
is normalised away before the length check — the sentence itself is
what is counted, not any stray spaces around it.

Validation order matters: the line count is checked first (a second
line is never silently dropped), then the stripped length, then the
whitespace-only and control-character guards. A failure at any step
exits 1 and writes nothing, so a bad entry can never leave a stale
entry.txt behind in the output directory.

Câu chốt là bản chuẩn Codex (file codex-ban-chuan/2026-12-10/
the-moons-review-of-earth-codex.txt), dùng nguyên văn, 84 ký tự.
"""

import os
import sys
from pathlib import Path

MIN_LEN = 1
MAX_LEN = 140


def _read_entry(here: Path) -> str:
    src = here / "entry.txt"
    if src.exists():
        return src.read_text(encoding="utf-8")
    data = sys.stdin.read()
    if not data:
        raise OSError("entry.txt not found and stdin is empty")
    return data


def main() -> int:
    here = Path(__file__).resolve().parent
    try:
        text = _read_entry(here)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry: {exc}", file=sys.stderr)
        return 1

    lines = text.splitlines()
    if len(lines) != 1:
        print(f"error: entry must be exactly one line, got {len(lines)}",
              file=sys.stderr)
        return 1
    # Normalise surrounding whitespace before measuring: the kèo counts
    # the sentence, so a stray leading/trailing space must not change
    # the length check or leak into the output file.
    line = lines[0].strip()
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        print(f"error: entry must be 1-140 characters, got {len(line)}",
              file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print("error: entry must not contain control characters",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(line + "\n", encoding="utf-8")
        os.chmod(out_path, 0o644)
        if out_path.read_bytes() != (line + "\n").encode("utf-8"):
            print("error: verification of written entry failed",
                  file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"error: cannot write output: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
