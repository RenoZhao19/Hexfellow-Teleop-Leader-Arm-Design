# Rebuild the CAD

These scripts use the [left STEP parts](../../Left_arm/STEP/) to build the
right arm and complete station. Printed parts are mirrored; real servo models
are rotated into their matching positions. Motors are XM430-W210-T at J1/J2
and XC330-T288-T at J3–J8.

Run from the repository root. Python needs CadQuery 2.7, NumPy and SciPy.
The FreeCAD commands below use its Debian Python installation; adjust those
paths for your machine. Rendering needs Blender 4.x.

```bash
python CAD_Source/handed/build.py
/usr/bin/python3 CAD_Source/handed/export_meshes.py
/usr/bin/python3 CAD_Source/handed/poseable.py
python CAD_Source/handed/grip_views.py
python CAD_Source/handed/render.py
```

Outputs go into `Left_arm/`, `Right_arm/`, `Assemblies/` and `Images/`.
Temporary geometry, manifests and export logs stay in the ignored `out/` folder.
The scripts retain basic file/export checks; they do not test physical fit.

`inputs.json` stores the source paths, placements and SHA-256 hashes.
After intentionally editing a left STEP, update its hash there and preserve
its coordinate system, or update its placement as well. Shared torso and foot
files remain in [Parts/](../../Parts/).

`reference_components.brep.zip` contains the purchased hardware geometry;
`motor_transforms.json` places it on the right side. `geometry.py` defines the
joint layout, and `servo_handedness.py` documents the motor transforms.
