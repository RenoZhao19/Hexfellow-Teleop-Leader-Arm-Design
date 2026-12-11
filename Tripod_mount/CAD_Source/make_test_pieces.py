"""Quick fit-test pieces cut from the final spider adapter (same geometry, few minutes to print)."""
import sys
from pathlib import Path
import numpy as np
from manifold3d import Manifold
import torso_tripod_adapter as A

out = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
out.mkdir(parents=True, exist_ok=True)
full = A.spider_adapter()                      # underside z = 0, lobe tops at z = SLOT_DEPTH
LOBE_TOP = A.SLOT_DEPTH
bore_r = A.HUB_R + A.HUB_CLEAR
knob_z = LOBE_TOP + A.KNOB_Z                   # knob axis height in this frame

# 1) Tripod gauge: 1.2 mm ceiling that rests on the lobe tops + 2 mm of slots below
#    (the ceiling ties the three corners together), corners trimmed to a circle.
CEIL, SLOTS = 1.2, 2.0
gauge = (full ^ Manifold.cylinder(CEIL+SLOTS, 31).translate([0, 0, LOBE_TOP-SLOTS])).translate(
    [0, 0, -(LOBE_TOP-SLOTS)])
# 2) Plug slice: a 2 mm ring of the plug (hollow there), to try in the torso socket.
z0 = LOBE_TOP + A.FLANGE_T + 8
plug_slice = (full ^ Manifold.cube([60, 60, 2], center=True).translate([0, 0, z0+1])).translate([0, 0, -z0])

for name, body in (('F05_test_tripod_gauge', gauge), ('F05_test_plug_slice', plug_slice)):
    mesh = A.to_trimesh(body)
    mesh.export(out/f'{name}.stl')
    print(f'{name}: pieces {len(body.decompose())}, watertight {mesh.is_watertight}, size {np.round(mesh.extents, 1)} mm, '
          f'volume {mesh.volume/1000:.1f} cm^3')
