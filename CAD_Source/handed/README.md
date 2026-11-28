# Rebuild the handed revision

This workflow preserves the left STEP masters from commit `e193ccae378b060bff491f21ee7a838d25a39f59` and builds a matching right arm. **The current geometry has unresolved mounting fit issues.** Rebuilding exports the supplied design; it does not repair it. See [the current review](../../Checks/Handed_revision_review.md).

## Inputs and coordinate conventions

- `inputs.json` records the left STEP paths, SHA-256 digests, assembly translations and joint metadata. The seven uploaded part revisions keep their original file bytes.
- `reference_components.brep.zip` retains purchased hardware and other reference components from the published November 24 assembly. Its role and source commit are recorded in `inputs.json`.
- `motor_transforms.json` and `servo_handedness.py` specify proper rigid rotations for the actual right-side motors. A reflected supplier motor is not substituted for real hardware.
- [Left_arm/STEP/](../../Left_arm/STEP/) contains the authoritative printable left parts. Some files use standalone part coordinates and others retain arm-root coordinates; the recorded translation places each correctly. Do not recenter these masters without updating the transform.
- Shared torso and foot inputs remain in [Parts/Printable_STEP/](../../Parts/Printable_STEP/).

Right printed solids are exact reflections across arm-root `y=0`. The right assembly uses the opposite shoulder mounting rotation and the joint-angle relation `[-q1, +q2, -q3, +q4, -q5, +q6, -q7]`. This gives sagittal symmetry while retaining the existing joint-line convention. The trigger follows its own recorded pivot and axis.

## Commands

Run from the repository root with Python providing CadQuery 2.7, NumPy and SciPy. The FreeCAD commands below use the Debian interpreter and FreeCAD modules; adjust the interpreter/library path for another installation. Rendering requires Blender.

```bash
python CAD_Source/handed/build.py
/usr/bin/python3 CAD_Source/handed/export_meshes.py
/usr/bin/python3 CAD_Source/handed/poseable.py
python CAD_Source/handed/grip_views.py
/usr/bin/python3 CAD_Source/handed/validate_files.py
python CAD_Source/handed/check_symmetry.py
python CAD_Source/handed/check_fit.py
python CAD_Source/handed/render.py
```

`build.py` checks source hashes, creates right STEP files and both sides’ initial STL meshes, assembles the components, and checks STEP readback. `export_meshes.py` finalizes closed meshes where the initial tessellation needs another pass. `grip_views.py` exports released and squeezed grip models into each side’s `Assemblies/` folder. Generated intermediates go in the ignored `out/` directory. Source STEP files are not remeshed or repaired in place.

The outputs are [Left_arm/](../../Left_arm/), [Right_arm/](../../Right_arm/), [Assemblies/](../../Assemblies/) and [Images/](../../Images/). STL files are centered and placed on the print bed; STEP files retain their recorded CAD coordinates. The overall station keeps its existing shared torso, foot and mast.

## Interpretation of checks

File validity, mirror correspondence and joint placement checks establish the properties explicitly recorded in the current report. They do not establish physical printed strength, cable clearance, screw compatibility or calibrated teleoperation. The model currently reports elbow interference and J3 gaps. A successful exporter or a symmetric render does not override those findings.

The November 24 collision certificates and earlier procedural build scripts apply to their recorded geometry. They do not certify the November 28 left masters or the new right-side parts. Do not use the historical generator chain as a substitute for this workflow.
