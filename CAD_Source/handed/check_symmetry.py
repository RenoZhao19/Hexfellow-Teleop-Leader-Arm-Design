"""Read-only handed STEP, rigid motor placement and kinematic symmetry checks.

This is a geometry/serialization test, not a collision or mechanical-fit test.
Run with CadQuery, NumPy and SciPy after build.py. The separate check_fit.py
report records known motor-interface problems in the unchanged user masters.
"""
import hashlib
import json
from pathlib import Path

import cadquery as cq
import numpy as np
from scipy.spatial import cKDTree
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.gp import gp_Trsf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REFLECT = np.diag([1., -1., 1., 1.])
SIGNS = np.array([-1., 1., -1., 1., -1., 1., -1., 1.])
POINT_TOLERANCE_MM = 1e-5
VOLUME_ABSOLUTE_TOLERANCE_MM3 = .2
VOLUME_RELATIVE_TOLERANCE = 1e-5


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def vertices(shape):
    return np.asarray([v.Center().toTuple() for v in shape.Vertices()])


def edge_samples(shape):
    return np.asarray([edge.positionAt(t).toTuple() for edge in shape.Edges()
                       for t in (.25, .5, .75)])


def point_set_error(a, b):
    """Bidirectional nearest-neighbor distance, independent of STEP vertex order."""
    assert len(a) and len(b)
    return float(max(cKDTree(a).query(b)[0].max(), cKDTree(b).query(a)[0].max()))


def adaptive_volume(shape):
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape.wrapped, props, 1e-8, True, False)
    return float(props.Mass())


def volume_check(a, b):
    va, vb = float(a.Volume()), float(b.Volume())
    raw_error = abs(va-vb)
    adaptive = raw_error > max(1e-4, abs(va)*1e-8)
    if adaptive:
        va, vb = adaptive_volume(a), adaptive_volume(b)
    error = abs(va-vb)
    # Tight enough to detect exported geometry changes while accommodating STEP
    # decimal precision and adaptive numerical integration of curved lofts.
    assert error < max(VOLUME_ABSOLUTE_TOLERANCE_MM3,
                       abs(va)*VOLUME_RELATIVE_TOLERANCE), (va, vb, error)
    return dict(left_mm3=va, right_mm3=vb, difference_mm3=error,
                default_quadrature_difference_mm3=raw_error,
                adaptive_integration=adaptive)


def proper_location(matrix):
    matrix = np.asarray(matrix, float)
    rotation = matrix[:3, :3]
    assert np.allclose(matrix[3], [0., 0., 0., 1.], atol=1e-12)
    assert np.allclose(rotation.T @ rotation, np.eye(3), atol=1e-12)
    assert abs(np.linalg.det(rotation)-1.) < 1e-12
    transform = gp_Trsf()
    transform.SetValues(*matrix[:3, :].ravel())
    return cq.Location(transform)


def joint_rotation(point, axis, angle):
    """Independent Rodrigues implementation, separate from the CAD builder."""
    axis = np.asarray(axis, float)
    axis /= np.linalg.norm(axis)
    x, y, z = axis
    cross = np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])
    theta = np.deg2rad(angle)
    rotation = np.eye(3) + np.sin(theta)*cross + (1-np.cos(theta))*(cross @ cross)
    matrix = np.eye(4)
    matrix[:3, :3] = rotation
    point = np.asarray(point, float)
    matrix[:3, 3] = point-rotation @ point
    return matrix


def transforms(side, spec, angles):
    sign = 1 if side == 'Left' else -1
    mount = joint_rotation([0., 0., 0.], [1., 0., 0.], -sign*90)
    mount[:3, 3] = [0., sign*65., 560.]
    result = [mount]
    for point, axis, angle in zip(spec['points'], spec['axes'], angles):
        result.append(result[-1] @ joint_rotation(point, axis, angle))
    return result


def main():
    inputs = json.loads((HERE/'inputs.json').read_text())
    manufacturing = json.loads((HERE/'manufacturing.json').read_text())
    scene = json.loads((HERE/'out/scene.json').read_text())
    motors = json.loads((HERE/'motor_transforms.json').read_text())
    rows = {(row['side'], row['local_name']): row for row in scene['parts']}
    result = dict(source_commit=inputs['source_commit'],
                  scope='Handed STEP reflection, rigid purchased-motor placement and ideal kinematics only.',
                  mechanical_fit='NOT certified. Read Handed_fit_results.json for known L4 interference and J3 interface gaps.',
                  point_tolerance_mm=POINT_TOLERANCE_MM,
                  volume_absolute_tolerance_mm3=VOLUME_ABSOLUTE_TOLERANCE_MM3,
                  volume_relative_tolerance=VOLUME_RELATIVE_TOLERANCE,
                  printed_pairs=[], motors=[])
    by_path = {row['step']: row for row in manufacturing}
    left_parts = [r for r in manufacturing if r['side'] == 'Left']
    assert len(manufacturing) == 24 and len(left_parts) == 12
    for left in left_parts:
        left_path = Path(left['step'])
        right_path = Path('Right_arm')/'STEP'/left_path.name.replace('Left_', 'Right_')
        right = by_path[str(right_path)]
        a = cq.importers.importStep(str(ROOT/left_path)).val()
        b = cq.importers.importStep(str(ROOT/right_path)).val()
        for label, shape in [(str(left_path), a), (str(right_path), b)]:
            assert shape.isValid() and len(shape.Solids()) == 1, label
        assert len(a.Faces()) == len(b.Faces()), left_path
        assert len(a.Edges()) == len(b.Edges()), left_path
        error = point_set_error(vertices(a)*[1., -1., 1.], vertices(b))
        assert error < POINT_TOLERANCE_MM, (left_path, error)
        edge_error = point_set_error(edge_samples(a)*[1., -1., 1.], edge_samples(b))
        assert edge_error < POINT_TOLERANCE_MM, (left_path, edge_error)
        assert digest(ROOT/left_path) == left['sha256']
        assert digest(ROOT/right_path) == right['sha256']
        volume = volume_check(a, b)
        result['printed_pairs'].append(dict(left=str(left_path), right=str(right_path),
            left_sha256=left['sha256'], right_sha256=right['sha256'],
            both_valid_single_solid=True, matching_face_edge_counts=True,
            maximum_reflected_vertex_error_mm=error,
            edge_samples_per_edge=3, maximum_reflected_edge_sample_error_mm=edge_error,
            volume=volume))
        print('Reflected print pair:', left_path.name, 'vertex error', error, flush=True)

    for name, mapping in motors.items():
        left = rows['Left', name]
        right = rows['Right', name]
        original = cq.Shape.importBrep(left['path'])
        expected = original.moved(proper_location(mapping['matrix']))
        actual = cq.Shape.importBrep(right['path'])
        assert actual.isValid() and len(actual.Solids()) == len(original.Solids()), name
        error = point_set_error(vertices(expected), vertices(actual))
        assert error < POINT_TOLERANCE_MM, (name, error)
        assert right['handed_method'] == 'proper rigid motor rotation', name
        result['motors'].append(dict(name=name, joint=mapping['joint'],
            rotation_determinant=float(np.linalg.det(np.asarray(mapping['matrix'])[:3, :3])),
            preserved_solid_count=len(actual.Solids()),
            maximum_rigid_placement_vertex_error_mm=error,
            volume=volume_check(expected, actual)))
    assert len(result['motors']) == 18

    left_spec, right_spec = scene['arms']['Left'], scene['arms']['Right']
    home = np.asarray(left_spec['angles'], float)
    assert np.allclose(np.asarray(right_spec['angles']), home*SIGNS)
    limits = np.asarray(left_spec['limits'], float)
    rng = np.random.default_rng(20261128)
    cases = np.vstack([home, rng.uniform(limits[:, 0], limits[:, 1], size=(64, 8))])
    maximum_rotation, maximum_translation, maximum_saved = 0., 0., 0.
    for index, angles in enumerate(cases):
        ls = transforms('Left', left_spec, angles)
        rs = transforms('Right', right_spec, angles*SIGNS)
        for group, (lmat, rmat) in enumerate(zip(ls, rs)):
            # Right canonical print = F * left canonical print.
            # Therefore M_right * F must equal S_world * M_left.
            difference = rmat @ REFLECT - REFLECT @ lmat
            maximum_rotation = max(maximum_rotation, float(np.abs(difference[:3, :3]).max()))
            maximum_translation = max(maximum_translation, float(np.abs(difference[:3, 3]).max()))
            assert np.max(np.abs(difference)) < 1e-9, (index, group, difference)
        if index == 0:
            for row in scene['parts']:
                if row['side'] == 'Frame':
                    continue
                expected = (ls if row['side'] == 'Left' else rs)[row['group']]
                error = float(np.abs(np.asarray(row['matrix'])-expected).max())
                assert error < 1e-9, row['name']
                maximum_saved = max(maximum_saved, error)
    result['kinematics'] = dict(configurations=65, groups_per_arm=9,
        includes_home=True, random_seed=20261128, right_angle_signs=SIGNS.tolist(),
        maximum_rotation_matrix_error=maximum_rotation,
        maximum_translation_error_mm=maximum_translation,
        maximum_saved_home_transform_error=maximum_saved,
        caveat='Configurations test the ideal transform identity; they are not collision-free motion samples.')
    result['status'] = 'SYMMETRY_AND_RIGID_PLACEMENT_CHECKS_PASS'
    target = ROOT/'Checks/Handed_symmetry_results.json'
    target.write_text(json.dumps(result, indent=2)+'\n')
    print('Passed: 24 STEP prints, 18 proper motor placements, 65 configurations.', flush=True)


if __name__ == '__main__':
    main()
