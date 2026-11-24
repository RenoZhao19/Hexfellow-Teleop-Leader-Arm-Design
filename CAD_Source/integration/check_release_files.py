"""Read-only verification of the published meshes and poseable FreeCAD file.

Run with the FreeCAD Python interpreter after compose.py. The checked files
are in the repository's Parts/ and Assemblies/, not newly regenerated copies.
"""
import json
import sys
from pathlib import Path

sys.path.append('/usr/lib/freecad/lib')
import FreeCAD as A
import Part
import Mesh

ROOT = Path(__file__).resolve().parents[2]
V = A.Vector
MASTERS = ('L3_Upper_bone', 'L4_Elbow_fork', 'L4_Elbow_service_cheek', 'L5_Forearm_bone')
for name in MASTERS:
    solid = Part.read(str(ROOT/'Parts/Printable_STEP'/f'{name}.step'))
    mesh = Mesh.Mesh(str(ROOT/'Parts/Printable_STL'/f'{name}.stl'))
    assert solid.isValid() and len(solid.Solids) == 1, name
    assert mesh.isSolid() and not mesh.hasNonManifolds() and mesh.countComponents() == 1, name
    relative_error = abs(abs(mesh.Volume)-solid.Volume)/solid.Volume
    assert relative_error < .006, (name, relative_error)
    print(f'{name}: valid solid; closed single-component STL; volume error {relative_error:.6%}', flush=True)

scene = json.loads((Path(__file__).parent/'scene.json').read_text())
doc = A.openDocument(str(ROOT/'Assemblies/Poseable_leader.FCStd'))
doc.recompute()

def point(obj):
    return obj.getGlobalPlacement().multiply(obj.Placement.inverse()).multVec(obj.Shape.Vertexes[0].Point)

by_name = {}
maximum_error = 0.
for index, row in enumerate(scene['parts']):
    side, group = row['side'], row['group']
    parent = doc.getObject('Torso' if side == 'Frame' else side if group == 0 else f'{side}J{group}')
    # Unique occurrence labels must retain hardware dimensions on both sides.
    # Stable object IDs and parent membership independently identify the part.
    obj = doc.getObject(f'Body{index:03d}')
    assert obj and obj in parent.Group and obj.TypeId == 'Part::Feature', row['name']
    assert obj.Label == row['name'], (row['name'], obj.Label)
    original = Part.read(row['path']).Vertexes[0].Point
    matrix = row['matrix']
    expect = V(*[sum(matrix[i][j]*original[j] for j in range(3))+matrix[i][3] for i in range(3)])
    error = (point(obj)-expect).Length
    assert error < .0001, (row['name'], error)
    maximum_error = max(maximum_error, error)
    by_name[side, row['local_name']] = obj

for side in scene['arms']:
    for number in range(1, 9):
        node = doc.getObject(f'{side}J{number}')
        objects = [o for o in node.Group if o.TypeId == 'Part::Feature']
        assert objects, (side, number)
        before = [point(o) for o in objects]
        angle = node.JointAngle.Value
        fixed_elbow = point(by_name[side, 'M4_XC330_T288T_case'])
        node.JointAngle = angle+6
        doc.recompute()
        assert max((point(o)-p).Length for o, p in zip(objects, before)) > .01, (side, number)
        if number == 4:
            assert (point(by_name[side, 'M4_XC330_T288T_case'])-fixed_elbow).Length < 1e-6
        node.JointAngle = angle
        doc.recompute()
print(f'Poseable file: {len(scene["parts"])} matching placements; maximum point error {maximum_error:.9g} mm; all 16 joint/trigger nodes moved; J4 cases remained fixed.', flush=True)
A.closeDocument(doc.Name)  # Never save the temporarily posed document.
