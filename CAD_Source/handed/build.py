"""Rebuild the handed assembly from Reno's unchanged left STEP masters.

Run with CadQuery 2.7, NumPy and SciPy. No geometry repair or design change is
performed. Manufacturing fit findings are deliberately not corrected here.
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import cadquery as cq
import numpy as np
from OCP.gp import gp_Trsf
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / 'out'
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE.parent / 'integration'))
from geometry import fk
from export_assemblies import build as export_assembly


def location(matrix):
    m = np.asarray(matrix, dtype=float)
    assert np.allclose(m[:3, :3].T @ m[:3, :3], np.eye(3))
    assert np.isclose(np.linalg.det(m[:3, :3]), 1)
    t = gp_Trsf()
    t.SetValues(*m[:3, :].ravel())
    return cq.Location(t)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_shape(s, name):
    assert s.isValid() and s.Solids(), name
    p = OUT / (name + '.brep')
    s.exportBrep(str(p))
    return str(p)


def export_mesh(s, target):
    b = s.BoundingBox()
    bed = s.translate((-b.center.x, -b.center.y, -b.zmin))
    bed.exportStl(str(target), tolerance=.045, angularTolerance=.12)


def adaptive_properties(shape):
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape.wrapped, props, 1e-8, True, False)
    center = props.CentreOfMass()
    return props.Mass(), np.array([center.X(), center.Y(), center.Z()])


def verify_assembly(rows, target):
    """Check saved occurrences; use adaptive integration for curved lofts.

    OCC's default non-adaptive quadrature gives a 10.65 mm3 discrepancy for
    the reflected shoulder saddle although adaptive integration agrees to
    5e-8 mm3. This does not relax the geometry/placement tolerances.
    """
    expected = {r['name']: r for r in rows}
    loaded = list(cq.Assembly.load(str(target)))
    assert len(loaded) == len(rows)
    maximum = 0.
    seen = set()
    adaptive = []
    for item, path, loc, color in loaded:
        name = path.split('/')[-1]
        assert name not in seen and name in expected, name
        seen.add(name)
        row = expected[name]
        original = cq.Shape.importBrep(row['path'])
        assert len(item.Solids()) == len(original.Solids()), name
        before_vol, after_vol = original.Volume(), item.Volume()
        before_center = np.asarray(original.Center().toTuple())
        after_center = np.asarray(item.moved(loc).Center().toTuple())
        if abs(before_vol-after_vol) >= max(.2, abs(before_vol)*1e-4):
            before_vol, before_center = adaptive_properties(original)
            after_vol, after_center = adaptive_properties(item.moved(loc))
            adaptive.append(name)
        assert abs(before_vol-after_vol) < max(.2, abs(before_vol)*1e-4), name
        matrix = np.asarray(row['matrix'])
        wanted = matrix[:3, :3] @ before_center + matrix[:3, 3]
        error = float(np.linalg.norm(wanted-after_center))
        assert error < .02, (name, error)
        maximum = max(maximum, error)
    result = dict(path=str(target.relative_to(ROOT)), occurrences=len(rows),
                  max_centroid_drift_mm=maximum, adaptive_integration=adaptive)
    print('STEP readback', result, flush=True)
    return result


def main():
    data = json.loads((HERE / 'inputs.json').read_text())
    motors = json.loads((HERE / 'motor_transforms.json').read_text())
    references = {}
    with zipfile.ZipFile(HERE / 'reference_components.brep.zip') as archive:
        for item in archive.namelist():
            assert Path(item).name == item and item.endswith('.brep')
            dest = OUT / ('reference_' + item)
            dest.write_bytes(archive.read(item))
            references[Path(item).stem] = cq.Shape.importBrep(str(dest))
    left_spec = data['arms']['Left']
    right_spec = json.loads(json.dumps(left_spec))
    reflection = np.diag([1., -1., 1.])
    right_spec['points'] = (np.asarray(left_spec['points']) @ reflection).tolist()
    # Use the same shaft-axis convention as the existing follower registration.
    # Reflection changes rotation sign at J1/J3/J5/J7, not J2/J4/J6/J8.
    signs = np.array([-1., 1., -1., 1., -1., 1., -1., 1.])
    right_spec['angles'] = (np.asarray(left_spec['angles']) * signs).tolist()
    right_spec['limits'] = [([lo, hi] if sign > 0 else [-hi, -lo])
                            for (lo, hi), sign in zip(left_spec['limits'], signs)]
    specs = {'Left': left_spec, 'Right': right_spec}
    transforms = {side: fk(side, spec['angles'], np.asarray(spec['points']),
                           np.asarray(spec['axes'])) for side, spec in specs.items()}
    scene = {'parts': [], 'arms': specs, 'status': 'FIT_ISSUES_REMAIN',
             'source_commit': data['source_commit']}
    manufacturing = []
    for row in data['parts']:
        local = row['name']
        if row['kind'] == 'print':
            source = ROOT / row['source_step']
            assert digest(source) == row['sha256'], ('Left/source master changed', source)
            raw = cq.importers.importStep(str(source)).val()
            assert raw.isValid() and len(raw.Solids()) == 1, source
            original = raw.translate(tuple(row['translation']))
        else:
            original = references[local]
        sides = ['Frame'] if row['side'] == 'Frame' else ['Left', 'Right']
        for side in sides:
            name = local if side == 'Frame' else side + '_' + local.removeprefix('Left_')
            part_id = name if side != 'Frame' else local
            if side != 'Right':
                shape = original
                method = 'source'
            elif local in motors:
                shape = original.moved(location(motors[local]['matrix']))
                method = 'proper rigid motor rotation'
            else:
                shape = original.mirror('XZ')
                method = 'exact geometric reflection'
            record = dict(name=name, local_name=local.removeprefix('Left_'),
                          side=side, group=row['group'], kind=row['kind'],
                          part_id=part_id, handed_method=method,
                          path=write_shape(shape, name),
                          matrix=(np.eye(4) if side == 'Frame' else
                                  transforms[side][row['group']]).tolist())
            if local.startswith('J1_'):
                record['external_shoulder'] = True
            if row['kind'] == 'print' and side != 'Frame':
                filename = row['file'].replace('Left_', side + '_')
                step = ROOT / (side + '_arm') / 'STEP' / filename
                stl = ROOT / (side + '_arm') / 'STL' / (Path(filename).stem + '.stl')
                if side == 'Right':
                    raw_right = raw.mirror('XZ')
                    assert raw_right.isValid() and len(raw_right.Solids()) == 1, name
                    cq.exporters.export(raw_right, str(step))
                else:
                    assert step == source
                export_mesh(raw if side == 'Left' else raw_right, stl)
                record['source_step'] = str(step.relative_to(ROOT))
                record['source_translation'] = (np.asarray(row['translation']) *
                                                 ([1, -1, 1] if side == 'Right' else [1, 1, 1])).tolist()
                manufacturing.append(dict(side=side, part=Path(filename).stem,
                                          step=str(step.relative_to(ROOT)),
                                          stl=str(stl.relative_to(ROOT)),
                                          sha256=digest(step), volume_mm3=shape.Volume(),
                                          quantity=1))
            scene['parts'].append(record)
            print(name, method, flush=True)
    (OUT / 'scene.json').write_text(json.dumps(scene, indent=2) + '\n')
    (HERE / 'manufacturing.json').write_text(json.dumps(manufacturing, indent=2) + '\n')
    outputs = [(ROOT/'Assemblies/Bimanual_leader.step', scene['parts'])]
    for side in specs:
        outputs.append((ROOT/(side+'_arm')/'Assemblies'/(side+'_leader.step'),
                        [p for p in scene['parts'] if p['side'] == side]))
    readback = []
    for path, rows in outputs:
        export_assembly(rows, path, path.stem)
        readback.append(verify_assembly(rows, path))
    (ROOT/'Checks/Handed_step_results.json').write_text(json.dumps(readback, indent=2)+'\n')
    print('Built exact handed print geometry; fit findings are NOT repaired.', flush=True)


if __name__ == '__main__':
    main()
