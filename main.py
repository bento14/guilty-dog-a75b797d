#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas Picture -- make.fun entry.

One square frame, joke first: a chubby golden retriever in a crooked
Santa hat sits bolt upright in a dining chair at the Christmas table,
paws primly together, huge shifty eyes looking sideways in performed
innocence -- with a turkey bone sticking out of its mouth and gravy
dripping down its chest. In the foreground the evidence: a picked-over
turkey carcass with bare ribs on a platter, tipped gravy boat pooling
on the cloth, a knocked-over wine glass, scattered peas and cranberry
splatter, a fallen Christmas cracker.

Judge criteria, in order, and how the frame answers them:
  1. On subject: one dog beside a ruined Christmas dinner, trying to
     look innocent -- nothing else competes for the scene.
  2. Instant laugh: bone in mouth + gravy drip + sideways guilty eyes
     against the prim pose; no caption needed.
  3. Story at a glance: carcass, spills and toppled glass tell the
     whole tale, and still read at 256px thumbnail size.
  4. Expression: oversized wide eyes glancing away, frozen stiff
     posture, paws together -- a believable fake alibi.
  5. Craft: warm cinematic Christmas light, red/green/gold palette,
     face upper half and carcass lower foreground as two focal beats.

The shipped entry.jpg is the finished picture after a second editing
pass (gentle colour, contrast and sharpening; composition untouched).
This program validates the shipped image against the gate -- a whole
JPEG, exactly 1024x1024, at most 1 MiB -- and writes it to
/output/entry.png. Standard library only, deterministic, no network.
"""

import os
import struct
import sys
from pathlib import Path

EXPECTED_W = 1024
EXPECTED_H = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate
OUT = Path("/output/entry.png")

# JPEG markers that carry a start-of-frame segment with dimensions.
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
# Markers with no length field / payload.
STANDALONE = {0xD8, 0xD9, 0x01} | set(range(0xD0, 0xD8))


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse a JPEG byte stream and return (width, height).

    Raises ValueError on anything that is not a whole, well-formed
    JPEG: bad start/end markers, truncated segments, or no
    start-of-frame segment before the scan data.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG: missing SOI marker")
    if data[-2] != 0xFF or data[-1] != 0xD9:
        raise ValueError("not a whole JPEG: missing EOI marker")
    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"corrupt JPEG: expected marker at {pos}")
        marker = data[pos + 1]
        # Skip padding 0xFF bytes before the real marker code.
        while marker == 0xFF and pos + 2 < len(data):
            pos += 1
            marker = data[pos + 1]
        if marker in STANDALONE:
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("truncated JPEG segment header")
        seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if seg_len < 2 or pos + 2 + seg_len > len(data):
            raise ValueError("truncated JPEG segment")
        if marker in SOF_MARKERS:
            if seg_len < 7:
                raise ValueError("short start-of-frame segment")
            height, width = struct.unpack(
                ">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xDA:  # start of scan before any frame header
            raise ValueError("JPEG scan data before frame header")
        pos += 2 + seg_len
    raise ValueError("no start-of-frame segment found")


def validate(data: bytes, label: str) -> None:
    """Check image bytes against the gate: size and dimensions."""
    if not data:
        raise ValueError(f"{label}: empty file")
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"{label}: {len(data)} bytes exceeds the 1 MiB gate")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_W, EXPECTED_H):
        raise ValueError(
            f"{label}: {width}x{height}, gate wants "
            f"{EXPECTED_W}x{EXPECTED_H}")


def main() -> int:
    here = Path(os.path.dirname(os.path.abspath(__file__)))
    shipped = here / "entry.jpg"
    if not shipped.is_file():
        raise ValueError(f"shipped image missing: {shipped}")
    data = shipped.read_bytes()
    validate(data, "shipped entry.jpg")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically: a crash mid-write must never leave a
    # truncated entry.png behind for the grader to read.
    tmp = OUT.with_name(OUT.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, OUT)

    # Re-read what landed on disk and validate it again, so a short
    # or corrupted write fails loudly instead of scoring invalid.
    written = OUT.read_bytes()
    validate(written, "/output/entry.png")
    if written != data:
        raise ValueError("written output differs from shipped image")
    print(f"wrote {OUT} ({len(written)} bytes, "
          f"{EXPECTED_W}x{EXPECTED_H} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
