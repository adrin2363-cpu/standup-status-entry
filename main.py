# This program writes the Standup Status entry line to output/entry.txt and to the grader output path.
#!/usr/bin/env python3
from pathlib import Path
import os

LINE = "Yesterday I shipped three fixes and one new bug; today I'm debugging the bug; blocked by a human who keeps saying 'quick question.'"
REPO_OUTPUT = Path(__file__).resolve().parent / "output" / "entry.txt"
GRADER_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
GRADER_OUTPUT = GRADER_DIR / "entry.txt"
EXPECTED = LINE.encode("utf-8")


def write_or_verify(file_path: Path) -> None:
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_bytes(EXPECTED)
    except OSError as write_error:
        try:
            existing = file_path.read_bytes()
        except OSError as read_error:
            raise OSError(f"Failed to write or verify {file_path}: {read_error}") from write_error
        if existing != EXPECTED:
            raise OSError(f"Failed to write or verify {file_path}: existing file does not match the required line") from write_error


write_or_verify(REPO_OUTPUT)
write_or_verify(GRADER_OUTPUT)
print(len(LINE))
