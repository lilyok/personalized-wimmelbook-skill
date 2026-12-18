"""Check a private, ordered list of approved raster files locally."""

import argparse
import csv
import hashlib
import sys
from pathlib import Path

from PIL import Image


FIELDS = ["slot", "file", "width_px", "height_px", "status"]


def expected_slots(count, cover, opening, closing):
    slots = [str(i) for i in range(1, count + 1)]
    if opening:
        slots.insert(0, "opening")
    if closing:
        slots.append("closing")
    if cover == "separate":
        return ["front", *slots, "back"]
    if cover == "wrap":
        return ["wrap", *slots]
    return slots


def inspect_image(path, width, height):
    if not path.is_file():
        raise ValueError("file missing")
    with Image.open(path) as image:
        if image.format not in {"JPEG", "PNG"} or image.getexif().get(274, 1) != 1:
            raise ValueError("use an upright JPEG or PNG with orientation normalized")
        if getattr(image, "n_frames", 1) != 1:
            raise ValueError("use a single frame")
        if image.size != (width, height):
            raise ValueError(f"expected {width}x{height}, found {image.width}x{image.height}")
        if image.getexif().get(34853) is not None:
            raise ValueError("remove EXIF GPS data from the delivery copy")
        image.load()
    return hashlib.sha256(path.read_bytes()).digest()


def check(manifest, expected):
    base = manifest.resolve().parent
    with manifest.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("expected CSV header " + ",".join(FIELDS))
        rows = list(reader)

    errors = []
    slots = [row["slot"] for row in rows]
    if slots != expected:
        errors.append(f"Expected slots {expected}, found {slots}")
    seen = {}
    for line, row in enumerate(rows, start=2):
        prefix = f"Row {line} (slot {row['slot']})"
        if None in row or not all(row.values()):
            errors.append(f"{prefix} has missing or extra fields")
            continue
        if row["status"] != "approved":
            errors.append(f"{prefix} is not approved")
        try:
            relative = Path(row["file"])
            path = (base / relative).resolve()
            if relative.is_absolute() or base not in path.parents:
                raise ValueError("use a relative path inside the manifest folder")
            digest = inspect_image(path, int(row["width_px"]), int(row["height_px"]))
            if digest in seen:
                errors.append(f"{prefix} duplicates slot {seen[digest]}")
            else:
                seen[digest] = row["slot"]
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
            errors.append(f"{prefix} failed: {error}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--pages", type=int, required=True, help="Number of interior scenes")
    parser.add_argument("--cover", choices=["wrap", "separate", "none"], required=True)
    parser.add_argument("--opening", action="store_true", help="Expect a front endpaper")
    parser.add_argument("--closing", action="store_true", help="Expect a rear endpaper")
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be positive")
    slots = expected_slots(args.pages, args.cover, args.opening, args.closing)
    try:
        errors = check(args.manifest, slots)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print(f"Checked {len(slots)} files for {args.pages} scenes. Review crops and content visually.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
