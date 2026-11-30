"""Reject brand images that would block HACS catalog inclusion."""

import argparse
from pathlib import Path
import struct

PNG_HEADER = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
IMAGE_NAMES = {
    f"{theme}{kind}{density}.png"
    for theme in ("", "dark_")
    for kind in ("icon", "logo")
    for density in ("", "@2x")
}


def validate_brand(directory: Path) -> list[str]:
    """Check the required icon, allowed filenames, dimensions, and copies."""
    errors: list[str] = []
    images: dict[str, bytes] = {}
    if not (directory / "icon.png").is_file():
        errors.append("brand/icon.png is required")
    for path in sorted(directory.iterdir()) if directory.is_dir() else ():
        if path.name not in IMAGE_NAMES or not path.is_file() or path.is_symlink():
            errors.append(f"Unsupported brand asset: {path.name}")
            continue
        data = path.read_bytes()
        if len(data) < 33 or not data.startswith(PNG_HEADER):
            errors.append(f"{path.name} has no valid PNG header")
            continue
        width, height = struct.unpack_from(">II", data, len(PNG_HEADER))
        scale = 2 if "@2x" in path.name else 1
        if "icon" in path.name and (width, height) != (256 * scale, 256 * scale):
            errors.append(
                f"{path.name} is {width}x{height}; expected {256 * scale}x{256 * scale}"
            )
        if "logo" in path.name and not 128 * scale <= min(width, height) <= 256 * scale:
            errors.append(
                f"{path.name} shortest side must be {128 * scale}–{256 * scale} px"
            )
        images[path.name] = data
    for name, data in images.items():
        if "logo" in name and data == images.get(name.replace("logo", "icon")):
            errors.append(f"{name} duplicates its icon; remove the redundant logo")
    return errors


def main() -> None:
    """Validate one or more packaged integration brand directories."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directories", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for directory in args.directories:
        errors = validate_brand(directory)
        for error in errors:
            print(f"{directory}: {error}")
        failed |= bool(errors)
    if failed:
        parser.exit(1)


if __name__ == "__main__":
    main()
