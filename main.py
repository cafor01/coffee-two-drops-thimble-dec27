"""Write the passive-aggressive coffee note to /output/entry.txt."""

from pathlib import Path
import sys

NOTE_LINE = (
    "Two drops left, so we passed a thimble around like communion. "
    "Next time, brew a pot or leave a confession."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")


def check_contract(note: str) -> str:
    """Reject anything that is not one non-blank line of 1..180 characters."""
    assert isinstance(note, str) and note.strip(), "note must be non-whitespace text"
    assert 1 <= len(note) <= 180, f"note length must be 1..180, got {len(note)}"
    assert len(note.splitlines()) == 1, "note must be a single line"
    return note


def write_entry(output_path: Path) -> None:
    """Check the contract first, then write the exact UTF-8 note."""
    note = check_contract(NOTE_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(note, encoding="utf-8", newline="")


def main(argv: list[str]) -> None:
    output_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path)


if __name__ == "__main__":
    main(sys.argv)
