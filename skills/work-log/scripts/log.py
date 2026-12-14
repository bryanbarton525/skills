#!/usr/bin/env python3
"""Append one private, spreadsheet-safe decision record on a POSIX host."""
import fcntl
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def cell(text):
    value = " ".join(text.split())
    if not value or "\x00" in value:
        raise SystemExit("Every field needs a single nonempty value")
    return "'" + value if value[0] in "=+-@" else value


def append(path, fields):
    header = (Path(__file__).resolve().parents[1] / "references/decision-log-template.tsv").read_text()
    values = [cell(field) for field in fields]
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with open(path, "a+", encoding="utf-8", opener=lambda p, f: os.open(p, f | os.O_NOFOLLOW, 0o600)) as out:
        fcntl.flock(out, fcntl.LOCK_EX)
        out.seek(0)
        first = out.readline()
        if first and first != header:
            raise SystemExit("Unexpected header. Choose a work log or a new path.")
        if first:
            out.seek(0, os.SEEK_END)
            if os.pread(out.fileno(), 1, out.tell() - 1) != b"\n":
                raise SystemExit("Incomplete final record. Inspect before appending.")
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        out.write(("" if first else header) + "\t".join([ts, *values]) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 7:
        raise SystemExit("usage: log.py FILE PHASE DECISION WHY EVIDENCE RESULT")
    append(Path(sys.argv[1]), sys.argv[2:])
