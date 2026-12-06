"""Measure cutting geometry in a single layer of DXF modelspace."""
import argparse
from collections import Counter
from math import atan, dist, fsum, hypot, pi, radians
from pathlib import Path

import ezdxf


def polyline_length(entity):
    vertices = list(entity.get_points("xyb"))
    ends = vertices[1:] + (vertices[:1] if entity.closed else [])
    segments = []
    for (x, y, bulge), (end_x, end_y, _) in zip(vertices, ends):
        chord = hypot(end_x - x, end_y - y)
        if bulge:
            b = abs(bulge)
            chord *= (1 + b * b) * (atan(b) / b)
        segments.append(chord)
    return fsum(segments)


def entity_length(entity):
    kind = entity.dxftype()
    data = entity.dxf
    if kind == "LINE":
        return dist(data.start, data.end)
    if kind == "CIRCLE":
        return 2 * pi * data.radius
    if kind == "ARC":
        sweep = (data.end_angle - data.start_angle) % 360
        return data.radius * radians(sweep)
    if kind == "LWPOLYLINE":
        return polyline_length(entity)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--layer", required=True, help="Modelspace layer to measure")
    args = parser.parse_args()
    try:
        doc = ezdxf.readfile(args.drawing)
    except (OSError, ezdxf.DXFError) as error:
        parser.exit(1, f"Could not read drawing: {error}\n")
    lengths = []
    skipped = Counter()
    for entity in doc.modelspace():
        if entity.dxf.layer.casefold() != args.layer.casefold():
            continue
        length = entity_length(entity)
        if length is None:
            skipped[entity.dxftype()] += 1
        else:
            lengths.append(length)
    if skipped:
        details = ", ".join(f"{key} ({count})" for key, count in sorted(skipped.items()))
        parser.exit(1, f"Unsupported geometry on selected layer: {details}. No total produced.\n")
    if not lengths:
        parser.exit(1, "No geometry found on selected layer.\n")
    unit = ezdxf.units.unit_name(doc.units) if doc.units else "drawing units"
    print(f"{args.layer}: {len(lengths)} entities, {fsum(lengths):.3f} {unit}")


if __name__ == "__main__":
    main()
