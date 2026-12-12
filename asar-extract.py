#!/usr/bin/python3
"""Extract a single file from an Electron .asar archive.

Usage: asar-extract.py ARCHIVE PATH_IN_ARCHIVE OUTPUT
"""
import json
import struct
import sys


def main(archive, member, output):
    with open(archive, "rb") as f:
        head = f.read(16)
        # Chromium pickle: [4][header_size][4][json_len] then the JSON
        header_size = struct.unpack("<I", head[4:8])[0]
        json_len = struct.unpack("<I", head[12:16])[0]
        header = json.loads(f.read(json_len))
        base = 8 + header_size

        node = header
        for part in member.split("/"):
            node = node["files"][part]
        if node.get("unpacked"):
            sys.exit(f"{member} is stored in {archive}.unpacked, copy it from there")

        f.seek(base + int(node["offset"]))
        data = f.read(node["size"])

    with open(output, "wb") as out:
        out.write(data)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
