"""Write the one unsent line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "You called me 'not visible enough' in my review, three days after "
    "presenting my dashboard to leadership with my name cropped out of "
    "the screenshot \u2014 visibility was never the problem."
)


def validate(line: str) -> str:
    """Enforce the gate: one non-blank UTF-8 line of 1 to 200 characters."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters; gate allows 1-200")
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path() -> Path:
    """Grader path is /output; fall back locally only if it is unusable."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local = Path.cwd() / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    out = output_path()
    out.write_text(validate(LINE), encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
