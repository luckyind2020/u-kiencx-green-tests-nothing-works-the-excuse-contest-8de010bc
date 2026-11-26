"""Green Tests, Nothing Works: The Excuse Contest.

Reads the one-line excuse from entry.txt (next to this file), validates
it against the contest gate (1-140 characters, not only whitespace),
and prints it.
"""

from pathlib import Path

MAX_CHARS = 140


def validate_line(line):
    """Enforce the contest gate: one line, 1-140 chars, not blank."""
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    return line


def emit(line):
    """Print the excuse, and also hand it to /output/entry.txt for the
    sealed scorer when that directory is available; printing is the
    contract, the file write is best-effort and never blocks it."""
    print(line)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        pass


def main():
    path = Path(__file__).with_name("entry.txt")
    line = validate_line(path.read_text(encoding="utf-8").strip())
    emit(line)


if __name__ == "__main__":
    main()
