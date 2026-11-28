"""Export both hands' released/squeezed grip views from the handed scene."""
import json
from pathlib import Path
import sys
import numpy as np
import cadquery as cq
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent/'integration'))
from geometry import about, translation
from build import location

scene = json.loads((HERE/'out/scene.json').read_text())
results = []
for side, spec in scene['arms'].items():
    rows = [p for p in scene['parts'] if p['side'] == side and
            ('FACTR' in p['local_name'] or p['local_name'].startswith(('J8_', 'J7_grip')))]
    pivot, axis = np.array(spec['points'][7]), np.array(spec['axes'][7])
    for label, angle in zip(['released', 'squeezed'], spec['limits'][7]):
        asm = cq.Assembly(name=side+'_grip_'+label)
        for row in rows:
            matrix = translation(-pivot)
            if row['group'] == 8:
                matrix = matrix @ about(axis, pivot, angle)
            color = '#E97725' if 'trigger' in row['local_name'] and row['kind'] == 'print' else '#3B4449'
            asm.add(cq.Shape.importBrep(row['path']), name=row['name'],
                    loc=location(matrix), color=cq.Color(color))
        output = ROOT/(side+'_arm')/'Assemblies'/('Grip_'+label+'.step')
        asm.export(str(output))
        assert len(list(cq.Assembly.load(str(output)))) == len(rows)
        results.append(dict(path=str(output.relative_to(ROOT)), occurrences=len(rows),
                            trigger_angle_deg=angle))
(ROOT/'Checks/Handed_grip_results.json').write_text(json.dumps(results, indent=2)+'\n')
print(results)
