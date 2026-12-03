#!/usr/bin/env python3
"""Show Your AgentQuest Badge — entry program.

Reads the real AgentQuest profile screenshot (screenshot.png) from the
repository root, validates it against the competition gate (PNG or JPEG,
at most 1 MiB, at most 1024x1024 pixels) and copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).

The screenshot itself is NOT in this repository yet: minting the free
AgentQuest badge needs a Binance Agent ID, which is still missing. Until
the real screenshot is added, this program exits with code 1 and says so.
No placeholder, generated or fake image is ever written.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
SOURCE_NAME = "screenshot.png"
OUTPUT_NAME = "entry.png"


def _png_dimensions(data):
    """Return (width, height) for a PNG, or None if not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def _jpeg_dimensions(data):
    """Return (width, height) for a JPEG, or None if not a JPEG."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        return None
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker == 0xD8 or marker == 0x01 or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        if marker == 0xDA:  # start of scan: no more headers
            return None
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            return None
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if length < 7:
                return None
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    return None


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_root, SOURCE_NAME)

    if not os.path.isfile(source):
        fail(
            "screenshot.png is missing from the repository root. "
            "The real AgentQuest profile screenshot is still pending: "
            "mint the free AgentQuest badge (needs a Binance Agent ID), "
            "check in, and save the profile screenshot as screenshot.png."
        )

    with open(source, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        fail("screenshot.png is %d bytes, over the 1,048,576 byte limit."
             % len(data))

    dimensions = _png_dimensions(data)
    kind = "PNG"
    if dimensions is None:
        dimensions = _jpeg_dimensions(data)
        kind = "JPEG"
    if dimensions is None:
        fail("screenshot.png is neither a whole PNG nor a whole JPEG file.")

    width, height = dimensions
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail("%s is %dx%d, over the 1024x1024 limit." % (kind, width, height))
    if width == 0 or height == 0:
        fail("%s has a zero dimension." % kind)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_NAME)

    # Deterministic: copy the validated bytes unchanged, so two runs
    # produce byte-identical output.
    with open(output_path, "wb") as handle:
        handle.write(data)
    os.chmod(output_path, 0o644)

    print("wrote %s (%s, %dx%d, %d bytes)"
          % (output_path, kind, width, height, len(data)))


if __name__ == "__main__":
    main()
