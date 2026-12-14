"""Emit the alarm-clock excuse from line.txt into the target output directory.

Reads ``line.txt`` relative to this module's location so the script works
deterministically regardless of the caller's working directory, and writes it
verbatim to ``entry.txt`` with world-readable (0o644) permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to <output_dir>/entry.txt with mode 0644."""
    # Resolve line.txt next to main.py instead of relying on the current working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the destination directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write line.txt bytes verbatim to entry.txt and mark it world-readable (0o644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
