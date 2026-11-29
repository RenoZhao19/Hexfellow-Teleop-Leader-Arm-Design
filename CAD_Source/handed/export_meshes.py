"""Finalize watertight STL exports without changing the STEP masters."""
import json
import sys
from pathlib import Path
sys.path.append('/usr/lib/freecad/lib')
import FreeCAD as A
import Part
import Mesh
import MeshPart

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for row in json.loads((HERE/'out/manufacturing.json').read_text()):
    path = ROOT/row['stl']
    mesh = Mesh.Mesh(str(path))
    shape = Part.read(str(ROOT/row['step']))

    def acceptable(mesh):
        return (mesh.isSolid() and not mesh.hasNonManifolds() and
                mesh.countComponents() == 1 and
                abs(abs(mesh.Volume)-shape.Volume) < shape.Volume*.006)

    if acceptable(mesh):
        continue
    box = shape.BoundBox
    shape.translate(A.Vector(-box.Center.x, -box.Center.y, -box.ZMin))
    for chord, angle in [(.06, .17), (.04, .13), (.10, .22), (.12, .21)]:
        mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=chord,
                                      AngularDeflection=angle, Relative=False)
        mesh.removeDuplicatedPoints()
        mesh.removeDuplicatedFacets()
        mesh.fixDegenerations()
        mesh.harmonizeNormals()
        if acceptable(mesh):
            mesh.write(str(path))
            print('Closed mesh:', row['stl'], flush=True)
            break
    else:
        raise ValueError(('Mesh did not close', row['stl']))
