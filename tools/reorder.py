"""Inspect a recorded pose by name. No hardware, SDK or ROS imports."""
import json
import math
import sys


def by_name(names, values, desired):
    """Change index order only. Radians, direction and zero point must already agree."""
    if any(len(x) != 16 for x in (names, desired, values)):
        raise ValueError("expected 16 active joint names and 16 scalar angles")
    if any(not isinstance(n, str) or not n.strip() for n in [*names, *desired]):
        raise ValueError("missing joint name")
    if len(set(names)) != 16 or set(names) != set(desired):
        raise ValueError("order contains duplicate, missing or unknown names")
    if not all(type(v) in (int, float) and math.isfinite(v) for v in values):
        raise ValueError("angles must be finite numbers")
    mapping = dict(zip(names, values))
    return [mapping[n] for n in desired]


def reference_vectors(points, pairs):
    """Compute directed vectors for an already chosen list of keypoint pairs.

    This illustrates the input to a vector optimizer, not the optimizer itself.
    """
    if not all(len(p) == 3 and all(math.isfinite(x) for x in p) for p in points):
        raise ValueError("expected finite XYZ points")
    out = []
    for a, b in pairs:
        if any(type(i) is not int or not 0 <= i < len(points) for i in (a, b)):
            raise ValueError("unknown keypoint")
        out.append([y - x for x, y in zip(points[a], points[b])])
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as src:
        args = json.load(src)
    print(json.dumps(by_name(args["names"], args["radians"], args["desired"])))
