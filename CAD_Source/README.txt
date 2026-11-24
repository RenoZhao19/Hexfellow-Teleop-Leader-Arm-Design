Rebuild the external-drum Hexfellow leader

The published STEP, STL and FreeCAD files open directly. The scripts in this
directory rebuild their geometry from the two original ROBOTIS actuator
assemblies and the supplied FACTR handle and trigger. The input named XC330.step is
the ROBOTIS XL330/XC330 casing and horn drawing.
The current layout uses XM430 at J1/J2, XC330-T288-T at J4 and XL330-M288-T
at J3/J5/J6/J7/J8. The vendor filenames, download pages and SHA-256 digests
are in arm/vendor/Required_input_files.txt.

The four approved STEP files in Parts/Printable_STEP are authoritative for
L3_Upper_bone, L4_Elbow_fork, L4_Elbow_service_cheek and L5_Forearm_bone.
arm/design_arm.py invokes arm/apply_xc330_elbow.py after the baseline build
and imports these masters without changing their surfaces. Keep their original
arm-root coordinates: do not recenter the STEP masters. The STL exports are
separately centered and placed on the print bed. Changing a legacy procedural
L3/L4/L5 function alone will not change the final geometry while this override
is active. The override also replaces the J4 vendor geometry and affected
fastener groups; the shaft lines and assembly joint mapping remain unchanged.
The FACTR license and attribution are in the repository's Design directory.

Run these commands from CAD_Source. "python" below has CadQuery 2.7, NumPy
and SciPy. "/usr/bin/python3" is the Debian interpreter for FreeCAD's Part,
Mesh and MeshPart modules. On another system use the interpreter and library
path for your OpenCascade/FreeCAD installation. All CAD dimensions are mm.

  python arm/design_arm.py
  /usr/bin/python3 grip/build.py
  /usr/bin/python3 frame/source/frame.py
  python frame/source/rotating_shoulder.py
  python integration/compose.py

frame.py makes the torso, foot, drilled mast, spacer sleeves and pin hardware,
then invokes fixed_shoulder.py to make the external drum and partition the
actual X430 model into its fixed case and rotating horn. rotating_shoulder.py
makes the faceplate, J2 saddle and their screws and nuts. Each generator writes
its own intermediate solids and manifest. compose.py places each occurrence
in the same coordinate frame as the released bimanual STEP. The release pose
uses the default joint angles in compose.py. If experimenting with a local
integration/posture.json, remove it to reproduce the released pose.

  /usr/bin/python3 frame/source/check_shoulder_fasteners.py
  /usr/bin/python3 grip/check_grip_fasteners.py
  /usr/bin/python3 integration/export_parts.py
  /usr/bin/python3 arm/check_case_pads.py dist/Hexfellow_External_Drum_Leader/Parts/Printable_STEP
  python integration/verify_revision.py
  python integration/check_center_path.py
  python integration/check_elbow_scene.py
  python integration/export_assemblies.py
  /usr/bin/python3 integration/poseable.py
  python integration/grip_views.py

The export directory is dist/Hexfellow_External_Drum_Leader. export_parts.py checks the
printable meshes and writes the part inventory. export_assemblies.py verifies
names, solid counts, volumes and placements after STEP reimport. poseable.py
reopens the generated native assembly and exercises J1, J2, J4 and J8 on both
arms. Open Assemblies/Poseable_leader.FCStd and edit the JointAngle property
of a joint to inspect movement. Each side STEP contains that arm's components
at assembly coordinates. See Checks in the repository for the scope of the
geometry checks, and the installation and purchasing guides for hardware.

verify_revision.py checks the four master STEP identities, all 14 physical horn
shaft lines, the J4 case/horn/idler grouping, and unchanged component hashes.
It requires the composed scene and the repository Checks directory.

To validate the saved repository outputs after rebuilding/composing their source:

  python integration/verify_revision.py
  python integration/check_center_path.py
  python integration/check_elbow_scene.py
  python integration/check_saved_steps.py
  /usr/bin/python3 integration/check_release_files.py
  /usr/bin/python3 arm/check_case_pads.py ../Parts/Printable_STEP

These checks read the saved STEP/STL/FCStd outputs without replacing them. The
poseable-file check exercises all 16 joint/trigger nodes and confirms each J4
case remains fixed when its fork turns. Physical thread, cable and load tests
remain outside CAD validation.

check_center_path.py certifies the recorded center-reaching interpolation with
conservative boundary boxes and angular displacement bounds, then checks exact
initial solid intersections. check_elbow_scene.py covers the actual J4 groups
with a composite interval / prior exact-input proof. Both pin geometry inputs
and write their current certificates under Checks/XC330_collision. These are
nominal CAD checks; they do not commission hardware or certify arbitrary motion.
