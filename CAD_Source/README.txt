Current handed revision: use CAD_Source/handed

The November 28 revision uses Reno's uploaded left STEP masters unchanged.
Its matching right prints are reflected from those masters; actual motor
reference solids are positioned with proper rotations. The current files
have unresolved mounting gaps and interference. See
../Checks/Handed_revision_review.md before fabrication.

Run the current workflow from the repository root:

  python CAD_Source/handed/build.py
  /usr/bin/python3 CAD_Source/handed/export_meshes.py
  /usr/bin/python3 CAD_Source/handed/poseable.py
  python CAD_Source/handed/grip_views.py
  /usr/bin/python3 CAD_Source/handed/validate_files.py
  python CAD_Source/handed/check_symmetry.py
  python CAD_Source/handed/check_fit.py
  python CAD_Source/handed/render.py

See handed/README.md for inputs, dependencies, output folders and the limits
of these checks. A successful CAD export does not resolve fit findings.

The arm/, frame/, grip/ and integration/ directories retain the earlier
procedural generators, original reference sources and historical checks.
They are not the complete current rebuild workflow. Some integration
utilities are reused by handed/build.py, but running the legacy generators
or their old validation scripts alone does not reproduce or validate the
handed release. Their older source paths and assumptions are retained as
revision history rather than silently adapted to new geometry.
