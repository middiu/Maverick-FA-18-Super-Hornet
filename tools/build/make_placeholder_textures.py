"""Write small original placeholder textures for the Phase 01 blockout."""

from __future__ import annotations

import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def write_dds(path: Path, width: int, height: int, rgba: tuple[int, int, int, int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Uncompressed BGRA DDS. DCS accepts this for a flat placeholder.
    header = bytearray(128)
    header[0:4] = b"DDS "
    struct.pack_into("<I", header, 4, 124)
    struct.pack_into("<I", header, 8, 0x1 | 0x2 | 0x4 | 0x1000)
    struct.pack_into("<I", header, 12, height)
    struct.pack_into("<I", header, 16, width)
    struct.pack_into("<I", header, 20, width * 4)
    struct.pack_into("<I", header, 76, 32)
    struct.pack_into("<I", header, 80, 0x41)
    struct.pack_into("<I", header, 88, 32)
    struct.pack_into("<I", header, 92, 0x00FF0000)
    struct.pack_into("<I", header, 96, 0x0000FF00)
    struct.pack_into("<I", header, 100, 0x000000FF)
    struct.pack_into("<I", header, 104, 0xFF000000)
    struct.pack_into("<I", header, 108, 0x1000)
    pixel = bytes((rgba[2], rgba[1], rgba[0], rgba[3]))
    path.write_bytes(bytes(header) + pixel * (width * height))


def main() -> None:
    grey = (92, 98, 104, 255)
    rough = (180, 40, 20, 255)
    cockpit = (36, 40, 44, 255)
    write_dds(ROOT / "mod" / "FA-18E" / "Textures" / "FA18E_grey.dds", 64, 64, grey)
    write_dds(ROOT / "mod" / "FA-18E" / "Textures" / "FA18E_grey_RoughMet.dds", 64, 64, rough)
    write_dds(ROOT / "mod" / "FA-18E" / "Cockpit" / "Textures" / "FA18E_cockpit.dds", 64, 64, cockpit)
    print("Wrote placeholder DDS textures.")


if __name__ == "__main__":
    main()
