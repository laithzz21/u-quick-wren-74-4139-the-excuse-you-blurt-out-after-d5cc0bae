"""Emit one short excuse line, checking it before and after writing.

No network, no arguments: validate the constant, pick a destination,
write the bytes, then read them back to prove nothing changed.
"""

import os
import sys
import unicodedata
from pathlib import Path


ENTRY = "Wait wait wait — if THAT was production, what have I been deleting every Friday?!"
MAX_CHARS_WITH_NEWLINE = 140
OUTPUT_FILENAME = "entry.txt"
FORBIDDEN_CATEGORIES = frozenset({"Cc", "Cf", "Cs", "Zl", "Zp"})


class EntryProblem(Exception):
    """Raised when the stored line breaks one of its own rules."""


def complain(message):
    """Stop with a readable note instead of a traceback."""
    print(f"entry problem: {message}", file=sys.stderr)
    return 1


def check_edges(text):
    """Reject emptiness and whitespace clinging to either edge."""
    if text == "":
        raise EntryProblem("the line is empty, so there is nothing to emit")
    if text[0].isspace() or text[-1].isspace():
        raise EntryProblem("the line has whitespace at one of its edges")


def check_single_line(text):
    """Line breaks belong to the file format, not to the excuse."""
    if any(marker in text for marker in "\n\r\v\f\x1c\x1d\x1e\x85"):
        raise EntryProblem("the line contains an embedded line break")


def check_characters(text):
    """Refuse control and invisible formatting characters outright."""
    for position, character in enumerate(text):
        category = unicodedata.category(character)
        if category in FORBIDDEN_CATEGORIES or character == "\t":
            raise EntryProblem(f"character {position} is not allowed here")


def check_length(text):
    """Count the trailing newline against the advertised cap."""
    total = len(text) + 1
    if total > MAX_CHARS_WITH_NEWLINE:
        raise EntryProblem(f"{total} chars with newline exceeds the cap")
    return total


def validate(text):
    """Run every check in a deliberate order and report the length."""
    check_edges(text)
    check_single_line(text)
    check_characters(text)
    return check_length(text)


def build_payload(text):
    """Encode once with one trailing newline, proving a clean round trip."""
    payload = (text + "\n").encode("utf-8")
    if payload.decode("utf-8") != text + "\n":
        raise EntryProblem("the line did not survive UTF-8 encoding intact")
    return payload


def path_from_output_variable(raw_value):
    """Interpret MAKEFUN_OUTPUT as either a folder or a file path."""
    candidate = Path(raw_value).expanduser()
    looks_like_folder = candidate.is_dir() or raw_value.endswith(os.sep)
    if looks_like_folder or (candidate.suffix == "" and not candidate.exists()):
        return candidate / OUTPUT_FILENAME
    return candidate


def resolve_output_path(environ):
    """Pick the destination, preferring the most specific setting."""
    directory = environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return Path(directory).expanduser() / OUTPUT_FILENAME
    single = environ.get("MAKEFUN_OUTPUT")
    if single:
        return path_from_output_variable(single)
    shared = Path("/output")
    if shared.is_dir():
        return shared / OUTPUT_FILENAME
    return Path.cwd() / "output" / OUTPUT_FILENAME


def write_payload(destination, payload):
    """Create parents, write via a sibling temp file, then replace it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".partial")
    try:
        with open(temporary, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, destination)
    except OSError:
        temporary.unlink(missing_ok=True)
        raise


def verify_readback(destination, payload):
    """Read the file back and demand byte-for-byte equality."""
    observed = destination.read_bytes()
    if observed != payload:
        raise EntryProblem("read-back bytes differ from what was written")
    if not observed.endswith(b"\n") or observed.endswith(b"\n\n"):
        raise EntryProblem("the file must end with exactly one newline")


def main():
    """Validate, write, verify, and finish quietly on success."""
    try:
        validate(ENTRY)
        payload = build_payload(ENTRY)
        destination = resolve_output_path(os.environ)
        write_payload(destination, payload)
        verify_readback(destination, payload)
    except EntryProblem as error:
        return complain(str(error))
    except OSError as error:
        return complain(f"could not write the output file: {error}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
