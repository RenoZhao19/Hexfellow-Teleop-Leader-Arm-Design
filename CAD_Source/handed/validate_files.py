"""Read-only check of saved handed manufacturing files and FreeCAD articulation.

This verifies files and transforms, not mechanical fitness. Run check_fit.py
separately; the current source revision has known motor-interface failures.
"""
import hashlib
import json
import sys
from pathlib import Path
sys.path.append('/usr/lib/freecad/lib')
import FreeCAD as A
import Part
import Mesh

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V = A.Vector
inputs = json.loads((HERE/'inputs.json').read_text())
manufacturing = json.loads((HERE/'manufacturing.json').read_text())
scene = json.loads((HERE/'out/scene.json').read_text())
results = {'source_commit': inputs['source_commit'], 'masters': [], 'meshes': []}
for row in inputs['parts']:
    if row['kind'] != 'print':
        continue
    p = ROOT/row['source_step']
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    assert sha == row['sha256'], p
    results['masters'].append({'path': row['source_step'], 'sha256': sha, 'unchanged': True})
for row in manufacturing:
    shape = Part.read(str(ROOT/row['step']))
    mesh = Mesh.Mesh(str(ROOT/row['stl']))
    assert shape.isValid() and len(shape.Solids) == 1, row['step']
    assert mesh.isSolid() and not mesh.hasNonManifolds() and mesh.countComponents() == 1, row['stl']
    error = abs(abs(mesh.Volume)-shape.Volume)/shape.Volume
    assert error < .006, (row['stl'], error)
    results['meshes'].append({'path': row['stl'], 'closed': True,
                              'single_component': True, 'volume_relative_error': error})
doc = A.openDocument(str(ROOT/'Assemblies/Poseable_leader.FCStd'))
doc.recompute()


def point(obj):
    return obj.getGlobalPlacement().multiply(obj.Placement.inverse()).multVec(obj.Shape.Vertexes[0].Point)


max_error = 0.
by_name = {}
for index, row in enumerate(scene['parts']):
    side, group = row['side'], row['group']
    parent = doc.getObject('Torso' if side == 'Frame' else side if group == 0 else f'{side}J{group}')
    obj = doc.getObject(f'Body{index:03d}')
    assert obj and obj in parent.Group and obj.Label == row['name'], row['name']
    p = Part.read(row['path']).Vertexes[0].Point
    m = row['matrix']
    expect = V(*[sum(m[i][j]*p[j] for j in range(3))+m[i][3] for i in range(3)])
    error = (point(obj)-expect).Length
    assert error < .0001, (row['name'], error)
    max_error = max(error, max_error)
    by_name[side, row['local_name']] = obj
motions = []
for side in scene['arms']:
    for j in range(1, 9):
        node = doc.getObject(f'{side}J{j}')
        objects = [o for o in node.Group if o.TypeId == 'Part::Feature']
        before = [point(o) for o in objects]
        angle = node.JointAngle.Value
        elbow_case = point(by_name[side, 'M4_XC330_T288T_case'])
        node.JointAngle = angle+6
        doc.recompute()
        motion = max((point(o)-p).Length for o, p in zip(objects, before))
        assert motion > .01, (side, j)
        if j == 4:
            assert (point(by_name[side, 'M4_XC330_T288T_case'])-elbow_case).Length < 1e-6
        motions.append({'side': side, 'joint': j, 'test_delta_deg': 6, 'max_displacement_mm': motion})
        node.JointAngle = angle
        doc.recompute()
A.closeDocument(doc.Name)
results.update(status='FILE_AND_ARTICULATION_CHECKS_PASS',
               mechanical_fit='See Handed_fit_results.json; not certified by this test.',
               component_occurrences=len(scene['parts']), max_placement_error_mm=max_error,
               joint_tests=motions)
(ROOT/'Checks/Handed_file_results.json').write_text(json.dumps(results, indent=2)+'\n')
print(len(results['masters']), 'source STEP files unchanged;', len(results['meshes']),
      'valid printable meshes;', len(motions), 'joint/trigger motions;',
      'maximum placement error', max_error, 'mm.')
