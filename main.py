"""make.fun entry: AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single judged line to <output>/entry.txt.
Pure Python standard library only. Deterministic: no randomness,
no clock, no network, no environment-dependent output.
"""

import os
import sys

LINE = "Humans earn more by 2027 — every dollar an agent makes is booked to a human's account, and the agent's only cut is the electricity bill."

MAX_CHARS = 280


def problems(line):
    """Return a list of problems with `line`; empty list means valid."""
    found = []
    if not line or not line.strip():
        found.append("line is empty or whitespace only")
    if len(line) > MAX_CHARS:
        found.append("line exceeds %d characters (%d)" % (MAX_CHARS, len(line)))
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        found.append("line is not valid UTF-8")
    return found


def check():
    """Print stats for LINE and report CHECK OK / CHECK FAILED."""
    print("chars: %d" % len(LINE))
    print("words: %d" % len(LINE.split()))
    errs = problems(LINE)
    if errs:
        for err in errs:
            print("ERROR: %s" % err, file=sys.stderr)
        print("CHECK FAILED")
        return 1
    print("CHECK OK")
    return 0


def main(argv):
    if "--check" in argv:
        return check()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    errors = problems(LINE)
    if errors:
        for err in errors:
            print("ERROR: %s" % err, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(LINE)
    print("chars: %d" % len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
