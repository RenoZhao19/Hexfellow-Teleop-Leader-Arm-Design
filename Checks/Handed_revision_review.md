# Handed revision review — November 28, 2026

**Status: the requested mirrored CAD and folder update is complete; mechanical fit has unresolved failures. Do not treat this revision as ready to print or assemble.**

The authoritative input is Reno's commit [`e193cca`](https://github.com/RenoZhao19/Hexfellow-Teleop-Leader-Arm-Design/commit/e193ccae378b060bff491f21ee7a838d25a39f59). All seven uploaded STEP files are preserved byte for byte. The five other left printable STEP files and the two shared torso/foot STEP files also retain their prior bytes. No torso repair, spacer or interference relief has been added.

## Delivered files

- [Left arm](../Left_arm/): 12 STEP prints, 12 STL meshes, arm assembly and two grip endpoint views.
- [Right arm](../Right_arm/): corresponding handed prints, meshes and assemblies.
- [Bimanual STEP](../Assemblies/Bimanual_leader.step) and [poseable FreeCAD station](../Assemblies/Poseable_leader.FCStd).
- [Front overview](../Images/Bimanual_symmetric_front.png) and [three-quarter overview](../Images/Bimanual_symmetric_overview.png), rendered from those CAD shapes and placements.
- Shared torso, foot and metal parts remain in [Parts/](../Parts/). Their manufacturing files were not modified. Broader repository cleanup is deferred.

The right prints are exact reflections of the left across the local arm-root `y=0` plane. Motor case, horn and idler reference geometry is positioned by proper rotations, not reflected into nonexistent hardware. The right joint-angle convention for symmetric poses is `[-q1, +q2, -q3, +q4, -q5, +q6, -q7]`; real encoder signs and zeros still require calibration.

## Checks completed

| Check | Result and scope |
| --- | --- |
| Authoritative inputs | SHA-256 comparison confirms all 12 left printable masters and both shared printed masters unchanged. |
| Printable files | All 24 side-specific STEP files contain one valid solid; all 24 STLs are closed, manifold and one component. Maximum mesh/solid volume difference is 0.406%. |
| Assembly STEP readback | 101 named occurrences in the station and 45 in each arm; solid counts and volumes preserved within the stated export tolerances. Maximum centroid drift is 0.001372 mm. This is an occurrence/export check, not a manufacturing qualification of vendor reference solids. |
| Saved FreeCAD assembly | All 101 placements match the recorded transforms to below 0.0001 mm; all 16 joint/trigger nodes move. The J4 cases stay fixed when their forks rotate. This articulation check does not imply collision-free motion. |
| Mirrored geometry | All 12 serialized print pairs match reflection; maximum sampled-edge error is 3.95e-11 mm. All 18 motor components use proper rotations. Home plus 64 configurations satisfy the ideal sagittal transform identity. [Results](Handed_symmetry_results.json). |
| Local motor interfaces | 34 neighboring pairs checked using actual saved component B-reps in the canonical and released configurations; the failures below remain. |

Machine-readable evidence: [files](Handed_file_results.json), [assembly exports](Handed_step_results.json), [grip exports](Handed_grip_results.json), and [interface measurements](Handed_fit_results.json). Reproduction commands are in [CAD_Source/handed](../CAD_Source/handed/README.md). `check_fit.py` deliberately exits with code **2** while these fit failures remain.

## Fit findings — present on both arms

| Interface | Measured finding | Consequence |
| --- | --- | --- |
| L4 main fork / J4 driven horn | Mating face is 0.7 mm inside the modeled horn; solid overlap ≈106.12 mm³. | Nominal assembly penetrates the horn. |
| L4 service cheek / J4 rear idler | Mating face is 0.7 mm inside the modeled idler; overlap ≈96.36 mm³. | The complete cheek span is 1.4 mm too narrow for this supplier stack. Moving the entire fork cannot clear both sides. |
| L2 mounting pad / J3 case | 1.8 mm unfilled gap. | The existing motor location does not seat on the revised pad. |
| J3 horn / L3 foot | 1.3 mm unfilled gap. | The existing horn location does not seat against the revised foot. |

The L3/J4 case retains its previous 0.3 mm shim space. No other solid interference was found in the **tested neighboring pairs**. That statement does not cover the whole workspace, cables, screws or moving clearance over every joint angle. Previous November 24 continuous-motion certificates apply to their original geometry and do not transfer to these modified files.

The revised case screw lands also differ from the old hardware guide: L3/J4 and L4/J5 are about **2.3 mm**, and L5/J6 and L6/J7 about **2.4 mm**. The earlier 3 mm stack calculations and screw projections must be reviewed before using those purchase callouts. Generic M2 machine screws are not substitutes for the specified plastic-tapping thread.

No correction was applied. Possible next steps are to compare the actual motor/horn/idler dimensions with the supplier model, then restore the two 0.7 mm mating clearances if the model matches. The J3 gaps need an explicit spacer or placement decision with screw engagement checked. These are proposals, not fabricated parts or approved changes.

## Torso mounting concern — no change needed

The torso connection intentionally uses blind insert pockets, rather than holes through the inner wall. Actual saved geometry has **four Ø5.6 × 7.4 mm-deep pockets per shoulder**, on a Ø70 mm bolt circle. Each accepts the specified short **RX-M4Sx4.0 M4 heat-set insert**. The drum has matching Ø4.4 through-holes through its 8.5 mm floor.

Install the inserts from the outward torso faces, then fasten each **empty drum** with four **M4×14 button-head screws** through its open arm-side mouth. Install the J1 motor, faceplate and saddle afterward. No inner nut or backside screwdriver is required. Exact CAD checks found no drum intersection along the four screw-shank, head-insertion and straight-driver envelopes. Follow the existing [shoulder assembly sequence](../Design/Shoulder_assembly.md).

Physical insert retention, print tolerances, screw thread/depth, cable routing, stiffness and powered follower commissioning have not been tested by these CAD checks.
