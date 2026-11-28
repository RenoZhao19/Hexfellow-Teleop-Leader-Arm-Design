"""Check the handed revision against its actual purchased motor geometry.

Run after build.py with CadQuery 2.7 and NumPy. This is a static interface
check in the canonical assembly and released pose, not a full motion or load
certification. Source solids are only read. Exit 2 means measured fit issues
remain; exit 1 means the checker itself failed. The JSON includes the measured
results even when fit fails, so a failed fit is never reported as a passed build.
"""
import argparse
import hashlib
import json
from pathlib import Path

import cadquery as cq
import numpy as np
from OCP.gp import gp_Trsf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OVERLAP_LIMIT_MM3 = 0.01
GAP_LIMIT_MM = 0.05
# Each entry is a printed body and the real neighbouring purchased body.
# Horn/idler pairs belonging to the same joint group need only one Boolean:
# their released poses apply the same rigid placement to both bodies.
PAIRS = [
    ('L2_Upper_fork', 'M2_XM430_case'),
    ('L2_Upper_fork', 'M2_XM430_idler'),
    ('L2_Upper_fork', 'M3_XC330_case'),
    ('L2_Upper_service_cheek', 'M2_XM430_case'),
    ('L2_Upper_service_cheek', 'M2_XM430_drive_horn'),
    ('L3_Upper_bone', 'M3_XC330_horn'),
    ('L3_Upper_bone', 'M4_XC330_T288T_case'),
    ('L4_Elbow_fork', 'M4_XC330_T288T_case'),
    ('L4_Elbow_fork', 'M4_XC330_T288T_horn'),
    ('L4_Elbow_fork', 'M5_XC330_case'),
    ('L4_Elbow_service_cheek', 'M4_XC330_T288T_case'),
    ('L4_Elbow_service_cheek', 'M4_XC330_T288T_idler'),
    ('L5_Forearm_bone', 'M5_XC330_horn'),
    ('L5_Forearm_bone', 'M6_XC330_case'),
    ('L6_Wrist_saddle', 'M6_XC330_case'),
    ('L6_Wrist_saddle', 'M6_XC330_horn'),
    ('L6_Wrist_saddle', 'M7_XC330_case'),
]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def location(matrix):
    m = np.asarray(matrix, dtype=float)
    if not (np.allclose(m[:3, :3].T @ m[:3, :3], np.eye(3), atol=1e-9)
            and np.isclose(np.linalg.det(m[:3, :3]), 1., atol=1e-9)):
        raise ValueError('Scene occurrence placement must be a proper rigid transform')
    t = gp_Trsf()
    t.SetValues(*m[:3, :].ravel())
    return cq.Location(t)


def planar_datum(shape, axis, target, minimum_area, window=3.):
    """Select a real planar mating face near a documented nominal datum.

    The target selects the interface; its actual coordinate comes from the
    saved B-rep. No clearance or overlap outcome is supplied to this function.
    """
    axis = np.asarray(axis, dtype=float)
    candidates = []
    for face in shape.Faces():
        if face.geomType() != 'PLANE' or face.Area() < minimum_area:
            continue
        normal = np.asarray(face.normalAt().toTuple())
        if abs(abs(normal @ axis) - 1.) > 1e-7:
            continue
        position = float(np.asarray(face.Center().toTuple()) @ axis)
        if abs(position - target) <= window:
            candidates.append((abs(position - target), -face.Area(), position))
    if not candidates:
        raise ValueError(('Required mating face not found', axis.tolist(), target))
    return sorted(candidates)[0][2]


def run(scene_path, output):
    scene = json.loads(scene_path.read_text())
    rows = {(p['side'], p['local_name']): p for p in scene['parts']}
    shapes, source_digests = {}, {}
    needed = {name for pair in PAIRS for name in pair}
    for side in ('Left', 'Right'):
        for name in sorted(needed):
            row = rows[(side, name)]
            path = Path(row['path'])
            if not path.is_absolute():
                path = scene_path.parent / path
            shape = cq.Shape.importBrep(str(path))
            if not shape.isValid() or not shape.Solids():
                raise ValueError(('Invalid source body', side, name))
            shapes[(side, name)] = shape
            source_digests[side + '_' + name] = sha256(path)
            location(row['matrix'])
    report = {
        'status': 'RUNNING',
        'source_commit': scene.get('source_commit'),
        'scene_sha256': sha256(scene_path),
        'body_sha256': source_digests,
        'scope': 'Exact static interface Booleans at canonical and released poses; selected mating-plane gaps.',
        'limits': ['No continuous joint sweep, cable routing, screw thread/depth, printed stiffness or physical fit qualification.',
                   'A zero overlap does not establish screw engagement or correct mating contact.',
                   'Existing supplier geometry and unchanged user STEP masters are the inputs; no geometry is repaired.'],
        'thresholds': {'overlap_mm3': OVERLAP_LIMIT_MM3, 'unfilled_mating_gap_mm': GAP_LIMIT_MM},
        'motor_placement_checks': [], 'intersections': [], 'mating_planes': [], 'issues': [],
    }
    transforms = json.loads((HERE / 'motor_transforms.json').read_text())
    for name in sorted(n for n in needed if n.startswith('M')):
        matrix = np.asarray(transforms[name]['matrix'], float)
        loc = location(matrix)
        left, right = shapes[('Left', name)], shapes[('Right', name)]
        expected_center = matrix[:3, :3] @ np.asarray(left.Center().toTuple()) + matrix[:3, 3]
        center_error = float(np.linalg.norm(np.asarray(right.Center().toTuple()) - expected_center))
        volume_error = abs(right.Volume() - left.Volume())
        if center_error > 1e-4 or volume_error > 1e-3:
            raise ValueError(('Purchased motor not at prescribed rigid placement', name, center_error, volume_error))
        for side in ('Left', 'Right'):
            expected_method = 'source' if side == 'Left' else 'proper rigid motor rotation'
            if rows[(side, name)].get('handed_method') != expected_method:
                raise ValueError(('Unexpected motor construction method', side, name))
        report['motor_placement_checks'].append({
            'motor': name, 'right_from_left_matrix': matrix.tolist(),
            'rotation_determinant': float(np.linalg.det(matrix[:3, :3])),
            'centroid_error_mm': center_error, 'volume_error_mm3': volume_error,
            'source_side': 'Left unchanged vendor reference',
            'right_method': 'Proper rigid rotation; no reflected purchased solid',
        })
    for side in ('Left', 'Right'):
        for print_name, motor_name in PAIRS:
            a, b = shapes[(side, print_name)], shapes[(side, motor_name)]
            ra, rb = rows[(side, print_name)], rows[(side, motor_name)]
            canonical = max(0., float(a.intersect(b).Volume()))
            same_transform = np.allclose(ra['matrix'], rb['matrix'], atol=1e-10)
            if same_transform:
                released, method = canonical, 'Rigid-invariant result: both bodies use the same occurrence matrix'
            else:
                aa, bb = a.moved(location(ra['matrix'])), b.moved(location(rb['matrix']))
                released = max(0., float(aa.intersect(bb).Volume()))
                method = 'Exact Boolean on the released scene placements'
            row = {'side': side, 'print': print_name, 'motor': motor_name,
                   'canonical_overlap_mm3': canonical, 'released_overlap_mm3': released,
                   'released_method': method,
                   'passes_overlap_limit': max(canonical, released) <= OVERLAP_LIMIT_MM3}
            report['intersections'].append(row)
            if not row['passes_overlap_limit']:
                report['issues'].append({'type': 'SOLID_INTERFERENCE', **row})
            print(side, print_name, motor_name, 'overlap mm3', canonical, released, flush=True)
        z = [0., 0., 1.]
        pad = planar_datum(shapes[(side, 'L2_Upper_fork')], z, 166., 600.)
        case = planar_datum(shapes[(side, 'M3_XC330_case')], z, 166., 300.)
        foot = planar_datum(shapes[(side, 'L3_Upper_bone')], z, 192., 500.)
        horn = planar_datum(shapes[(side, 'M3_XC330_horn')], z, 192., 130.)
        for interface, p1, p2 in [('L2 pad to J3 case', pad, case), ('J3 horn to L3 foot', horn, foot)]:
            row = {'side': side, 'interface': interface, 'axis': z,
                   'first_face_mm': p1, 'second_face_mm': p2,
                   'signed_gap_mm': p2 - p1, 'fills_modeled': False}
            report['mating_planes'].append(row)
            if abs(row['signed_gap_mm']) > GAP_LIMIT_MM:
                report['issues'].append({'type': 'UNFILLED_MATING_GAP', **row})
        # Express each side in its handed lateral coordinate, so signs are
        # directly comparable without physically reflecting the real motor.
        y = [0., 1. if side == 'Left' else -1., 0.]
        for print_name, motor_name, nominal, min_area in [
                ('L4_Elbow_fork', 'M4_XC330_T288T_horn', 13., 130.),
                ('L4_Elbow_service_cheek', 'M4_XC330_T288T_idler', -16., 100.)]:
            p = planar_datum(shapes[(side, print_name)], y, nominal, 300.)
            m = planar_datum(shapes[(side, motor_name)], y, nominal, min_area)
            report['mating_planes'].append({'side': side, 'interface': print_name + ' to ' + motor_name,
                                            'axis': y, 'print_face_mm': p, 'motor_face_mm': m,
                                            'face_offset_mm': p - m})
    report['status'] = 'FIT_ISSUES_REMAIN' if report['issues'] else 'NOMINAL_STATIC_FIT_CHECKS_PASS'
    report['counts'] = {'purchased_motor_placements': len(report['motor_placement_checks']),
                        'interface_pairs': len(report['intersections']),
                        'issues': len(report['issues'])}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + '\n')
    print(report['status'], output, flush=True)
    return 2 if report['issues'] else 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scene', type=Path, default=HERE / 'out' / 'scene.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'Checks' / 'Handed_fit_results.json')
    args = parser.parse_args()
    raise SystemExit(run(args.scene, args.output))
