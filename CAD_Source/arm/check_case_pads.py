"""Check X330 rear screw-seat thickness and case clearance in printable STEPs.

The screw lands must be 3 mm thick. Reinforcement behind or between these
lands may be thicker; this check does not assert a uniformly 3 mm whole plate.
"""
import argparse
from itertools import combinations
from math import dist, isclose
from pathlib import Path
import sys

sys.path.append('/usr/lib/freecad/lib')
import FreeCAD as App
import Part

# Axis normal to each motor's rear case in its printable STEP coordinates.
PAD_AXES = {'L2_Upper_fork': 2, 'L4_Elbow_fork': 2,
            'L5_Forearm_bone': 1, 'L6_Wrist_saddle': 0}


def check_pad(path, normal):
    shape = Part.read(str(path))
    bores = []
    plane = [i for i in range(3) if i != normal]
    for face in shape.Faces:
        surface = face.Surface
        if not isinstance(surface, Part.Cylinder) or abs(surface.Axis[normal]) < 0.99999:
            continue
        if isclose(surface.Radius, 1.15, abs_tol=1e-5):
            bounds = face.BoundBox
            depth = (bounds.XLength, bounds.YLength, bounds.ZLength)[normal]
            bores.append((surface.Center, depth, bounds.Center[normal]))
    if len(bores) != 4 or any(abs(depth - 3.0) > 1e-5 for _, depth, _ in bores):
        raise ValueError(f'{path.name}: expected four Ø2.30 bores through 3.00 mm of print')

    centers = [[point[i] for i in plane] for point, _, _ in bores]
    spacing = sorted(round(dist(a, b), 4) for a, b in combinations(centers, 2))
    if spacing != [16., 16., 30., 30., 34., 34.]:
        raise ValueError(f'{path.name}: the XL330 rear screw pattern is not 16 × 30 mm')

    # The supplier case body is 20 x 34 x 23 mm, with its rear screw pattern
    # centered in that footprint. A previous probe 3 mm OUTWARD from each
    # screw sampled x=+/-11 mm: outside the 20 mm case, in L5's added ribs.
    # An inward probe is also inappropriate: it may measure a rear support
    # between the screw seats. Verify the actual under-head lands instead.
    widths = [max(row[j] for row in centers) - min(row[j] for row in centers) for j in range(2)]
    short_index = widths.index(min(widths))
    short_axis = plane[short_index]
    long_axis = plane[1 - short_index]
    mids = [mid for _, _, mid in bores]
    if max(mids) - min(mids) > 1e-5:
        raise ValueError(f'{path.name}: rear screw seats are not coplanar')
    axis = [0., 0., 0.]
    axis[normal] = 1.
    for point, _, mid in bores:
        # This complete annulus lies outside the 1.15 mm bore, inside the
        # screw head seat, and at least 0.25 mm inside the case footprint.
        def annulus(start_normal, length):
            start = list(point)
            start[normal] = start_normal
            origin, direction = App.Vector(*start), App.Vector(*axis)
            return Part.makeCylinder(1.75, length, origin, direction).cut(
                Part.makeCylinder(1.25, length, origin, direction))

        expected = annulus(mid - 1.5, 3.0)
        actual = shape.common(annulus(mid - 3.0, 6.0))
        if expected.cut(actual).Volume > 1e-5 or actual.cut(expected).Volume > 1e-5:
            raise ValueError(f'{path.name}: under-head annular screw land is not exactly 3.00 mm')

    # The contact surface is the positive-normal end of each bore in all
    # four export frames. Exclude the entire conservative supplier case
    # body envelope forward of it, not just four samples on that plane.
    lower = [sum(point[i] for point, _, _ in bores) / 4 for i in range(3)]
    lower[normal] = sum(mids) / 4 + 1.5
    lower[short_axis] -= 10.
    lower[long_axis] -= 17.
    size = [0., 0., 0.]
    size[normal], size[short_axis], size[long_axis] = 23., 20., 34.
    case_envelope = Part.makeBox(*size, App.Vector(*lower))
    overlap = shape.common(case_envelope).Volume
    if overlap > 1e-5:
        raise ValueError(f'{path.name}: print encroaches {overlap:.6f} mm³ into the case envelope')
    print(f'{path.name}: four 3.00 mm annular screw lands, 16 × 30 mm pattern, '
          'zero case-envelope overlap; rear reinforcement may be thicker')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('step_directory', type=Path, help='Directory of individual printable STEP files')
    step_directory = parser.parse_args().step_directory
    for name, axis in PAD_AXES.items():
        check_pad(step_directory / (name + '.step'), axis)
