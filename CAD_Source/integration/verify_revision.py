"""Check revision identity, all 14 physical horn shaft lines, and motor grouping.

Run after compose.py. This checks CAD only, not a powered physical robot.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import cadquery as cq
import numpy as np
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder
from geometry import PIVOTS, SHAFTS
from release_paths import WORK

ROOT = WORK.parents[1]
scene = json.loads((WORK/'scene.json').read_text())
parts = scene['parts']
assert len(parts) == 101
checked_masters = set()
for side in ('Left', 'Right'):
    rows = {p['local_name']: p for p in parts if p['side'] == side}
    assert not any(n.startswith('M4_XM430') for n in rows)
    assert rows['M4_XC330_T288T_case']['group'] == 3
    for name in ('horn', 'idler'):
        assert rows['M4_XC330_T288T_'+name]['group'] == 4
    for p in rows.values():
        if not p.get('source_step') or p['source_step'] in checked_masters:
            continue
        master = ROOT / p['source_step']
        assert hashlib.sha256(master.read_bytes()).hexdigest() == p['source_sha256']
        original = cq.importers.importStep(str(master)).val().Solids()[0]
        included = cq.Shape.importBrep(p['path'])
        assert original.isValid() and included.isValid()
        assert len(original.Solids()) == len(included.Solids()) == 1
        # Deterministic BREP serialization proves the surfaces and topology are
        # identical. Coincident-surface Boolean subtraction is less reliable.
        serialized = io.BytesIO()
        original.exportBrep(serialized)
        stored = Path(p['path']).read_bytes().removeprefix(b'DBRep_DrawableShape\n')
        assert serialized.getvalue() == stored, p['source_step']
        checked_masters.add(p['source_step'])

records = []
for side in ('Left', 'Right'):
    for j in range(1, 8):
        candidates = [p for p in parts if p['side'] == side and p['group'] == j
                      and p['kind'] == 'purchase' and 'horn' in p['local_name'].lower()
                      and 'screw' not in p['local_name'].lower()]
        assert len(candidates) == 1, (side, j, candidates)
        p = candidates[0]
        matches = []
        for face in cq.Shape.importBrep(p['path']).Faces():
            surface = BRepAdaptor_Surface(face.wrapped)
            if surface.GetType() != GeomAbs_Cylinder:
                continue
            cylinder = surface.Cylinder()
            point = np.array(cylinder.Location().Coord())
            axis = np.array(cylinder.Axis().Direction().Coord())
            error = np.linalg.norm(np.cross(point-PIVOTS[j-1], SHAFTS[j-1]))
            angle = np.linalg.norm(np.cross(axis, SHAFTS[j-1]))
            if error < .002 and angle < 1e-5:
                matches.append((cylinder.Radius(), error, angle))
        assert matches, (side, j, p['local_name'])
        radius, error, angle = max(matches)
        assert radius >= 7.9
        records.append([side, j, p['local_name'], 2*radius, angle, error, len(matches)])

with (ROOT/'Checks/Measured_CAD_shafts.csv').open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['side', 'axis', 'component', 'largest matching cylindrical diameter mm',
                     'direction residual (sine of unsigned angle)',
                     'perpendicular shaft offset mm', 'matching cylindrical face count'])
    writer.writerows(records)
expected = json.loads((ROOT/'Checks/Unchanged_component_hashes.json').read_text())
for name, digest in expected.items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == digest, name
print(f'PASS: 101 instances; exact approved STEP surfaces; 14 shaft lines; {len(expected)} unchanged component files.')
