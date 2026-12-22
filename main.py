#!/usr/bin/env python3
"""Emit the corgi astronaut ramen picture for the make.fun bounty.

The artwork ships beside this file as artwork.jpg: a cheerful corgi in a
tiny spacesuit, floating by a round window over Earth while a long arc
of instant ramen noodles drifts away from its open, hopeful mouth.
Running this program copies those exact bytes to the output path the
grader reads, so every run produces the identical picture.
"""

from pathlib import Path
import shutil
import sys

# The bundled picture lives next to this script, wherever the repo is
# checked out, so anchor the lookup to __file__ instead of the cwd.
HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "artwork.jpg"

# The competition harness collects one image from this fixed location.
DEFAULT_OUTPUT = Path("/output/entry.png")


MAX_BYTES = 1_048_576  # the gate caps the picture at one mebibyte
EXPECTED = (1024, 1024)  # width and height the scorer insists on


def jpeg_dimensions(data: bytes) -> tuple[int, int] | None:
    """Read width and height from a JPEG start-of-frame segment."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        return None
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # baseline / extended / progressive
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        segment = int.from_bytes(data[pos + 2 : pos + 4], "big")
        if segment < 2:
            return None
        pos += 2 + segment
    return None


def check_artwork() -> str | None:
    """Return a complaint string, or None when the picture passes."""
    data = ARTWORK.read_bytes()
    if len(data) > MAX_BYTES:
        return f"artwork is {len(data)} bytes, over the {MAX_BYTES} cap"
    size = jpeg_dimensions(data)
    if size != EXPECTED:
        return f"artwork measures {size}, expected {EXPECTED}"
    return None


def emit(destination: Path) -> int:
    """Copy the bundled artwork to destination, byte for byte."""
    if not ARTWORK.is_file():
        print(f"missing bundled artwork: {ARTWORK}", file=sys.stderr)
        return 1
    problem = check_artwork()
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ARTWORK, destination)
    print(f"wrote {destination} ({ARTWORK.stat().st_size} bytes)")
    return 0


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    return emit(target)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
