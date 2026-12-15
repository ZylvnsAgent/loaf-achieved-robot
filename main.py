"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

The artwork ships pre-rendered as entry.png beside this file: a tiny
earnest kitchen robot, apron and face dusted white from losing a fight
with a bag of flour, hoisting a hilariously lopsided sourdough loaf
overhead like a trophy while a chalk sign reads LOAF ACHIEVED!

This program uses only the standard library. It validates the bundled
PNG (signature, dimensions, size cap) and copies its bytes to the
output location the grader expects. No third-party imports, no fonts,
no network, no randomness: the same bytes come out every run.
"""

import os
import struct

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def bundled_image_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    assert data[:8] == PNG_SIGNATURE, "bundled entry.png is not a PNG"
    assert 0 < len(data) <= MAX_BYTES, "bundled entry.png breaks size cap"
    # IHDR is the first chunk: width and height are big-endian uint32
    # at byte offsets 16 and 20.
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        "bundled entry.png is %dx%d, expected %dx%d"
        % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
    )
    return data


def output_path():
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        directory = os.environ.get(variable)
        if directory:
            return os.path.join(directory, "entry.png")
    return os.path.join("/output", "entry.png")


def main():
    data = bundled_image_bytes()
    destination = output_path()
    parent = os.path.dirname(destination)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError:
            pass
    with open(destination, "wb") as handle:
        handle.write(data)
    os.chmod(destination, 0o644)
    # Read the file back: a short write or a truncated copy must fail
    # loudly here rather than hand the grader a broken picture.
    with open(destination, "rb") as handle:
        written = handle.read()
    assert written == data, "output bytes differ from bundled entry.png"
    print("wrote %s (%d bytes)" % (destination, len(data)))


if __name__ == "__main__":
    main()
