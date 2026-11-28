# Open and inspect the leader

Download the repository with **Code → Download ZIP** on GitHub and extract it. All CAD dimensions are millimeters. STEP assemblies contain a fixed pose; the native FreeCAD assembly exposes each joint angle.

**The current handed revision has unresolved mounting fit issues and is not ready to print.** Read [the current review](Checks/Handed_revision_review.md) before fabrication. The uploaded left parts are preserved, and the right printed geometry is mirrored from them. No automatic correction of the reported gaps or overlaps has been applied.

| To inspect | File or folder |
| --- | --- |
| Complete symmetric station | [Bimanual_leader.step](Assemblies/Bimanual_leader.step) |
| Left shoulder, arm and hand | [Left_leader.step](Left_arm/Assemblies/Left_leader.step) |
| Right shoulder, arm and hand | [Right_leader.step](Right_arm/Assemblies/Right_leader.step) |
| Both arms with editable joint angles | [Poseable_leader.FCStd](Assemblies/Poseable_leader.FCStd) |
| Left grip travel endpoints | [Released](Left_arm/Assemblies/Grip_released.step) · [Squeezed](Left_arm/Assemblies/Grip_squeezed.step) |
| Right grip travel endpoints | [Released](Right_arm/Assemblies/Grip_released.step) · [Squeezed](Right_arm/Assemblies/Grip_squeezed.step) |
| Left part solids and meshes | [Left STEP](Left_arm/STEP/) · [Left STL](Left_arm/STL/) |
| Right part solids and meshes | [Right STEP](Right_arm/STEP/) · [Right STL](Right_arm/STL/) |
| Shared torso, foot and metal pieces | [Shared STEP](Parts/Printable_STEP/) · [Shared STL](Parts/Printable_STL/) · [Metal STEP](Parts/Metal/) |
| Quantities and current findings | [Part quantities](Design/CAD_parts_and_quantities.csv) · [Handed revision review](Checks/Handed_revision_review.md) |

## Inspect and move the assembly

**Fusion.** Upload the complete STEP through the Data Panel, then open it and expand the component tree. Hide the fixed shoulder drum or section through it to inspect the motor, factory horn and mounting hardware.

**FreeCAD.** Open the FCStd, expand **Left arm and trigger** or **Right arm and trigger**, and select a joint. In the **Data** tab edit **JointAngle** in degrees. The file can display intersecting positions; moving a joint successfully in CAD is not a collision check.

| Overview pose | J1 | J2 | J3 | J4 | J5 | J6 | J7 | Trigger |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Left | 90° | 100° | 90° | 90° | 0° | 0° | 0° | 0° |
| Right | −90° | 100° | −90° | 90° | 0° | 0° | 0° | 0° |

For a symmetric pose, use right angles `[-q1, +q2, -q3, +q4, -q5, +q6, -q7]` relative to the left. This is a CAD convention; actual encoder directions and zeros must be calibrated separately. The real servo bodies are rotated into their right-hand positions, not geometrically reflected.

The tabletop defines zero height. +X points toward the workspace, +Y toward the left arm and +Z upward. The shoulder mounting faces remain 130 mm apart. [Joint conventions](Checks/Hexfellow_geometry.md)

## Before fabrication

Resolve the two 0.7 mm elbow horn/idler interferences, the 1.8 mm J3 case gap and the 1.3 mm J3 horn gap documented in the current review. Recheck screw lengths where the uploaded parts changed the screw-seat thickness. Measurements of the physical motors can establish whether their installed hardware matches the reference CAD. The previous release’s fit and motion reports do not qualify these new interfaces.

The unchanged torso connection uses short M4 heat-set inserts. Attach the empty drum to the torso first, then install the motor and rotating plate. The [shoulder assembly guide](Design/Shoulder_assembly.md) gives this sequence; an opening through the torso’s inner face is not needed.

After the mounting issues are resolved, use the matching side folders and [quantity table](Design/CAD_parts_and_quantities.csv), then the [hardware guide](Design/Hardware_buying_guide.md), [arm guide](Design/Arm_interfaces.md), and [grip guide](Design/FACTR_grip.md). Physical print fit, fastener retention, cable sweep and stiffness need a supported bench check. Use separate voltage rails as specified in the wiring guide and verify motor IDs, joint zeros and encoder signs before coupling to Hexfellow.

[Current CAD rebuild instructions](CAD_Source/handed/README.md)
