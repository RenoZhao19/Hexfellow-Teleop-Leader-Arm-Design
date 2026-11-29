# Open and edit the CAD

Download the repository with **Code → Download ZIP** and extract it, or clone it with Git. All dimensions are in millimeters.

| Task | Where to start |
| --- | --- |
| View the full station | [Bimanual_leader.step](Assemblies/Bimanual_leader.step) |
| View one arm | [Left](Left_arm/Assemblies/Left_leader.step) · [Right](Right_arm/Assemblies/Right_leader.step) |
| Edit a part in Fusion or FreeCAD | [Left STEP](Left_arm/STEP/) · [Right STEP](Right_arm/STEP/) |
| Open prints in a slicer | [Left STL](Left_arm/STL/) · [Right STL](Right_arm/STL/) · [Shared STL](Parts/Printable_STL/) |
| Move the joints in FreeCAD | [Poseable_leader.FCStd](Assemblies/Poseable_leader.FCStd) |
| Buy hardware and assemble | [Hardware](Design/Hardware_buying_guide.md) · [Stand/shoulders](Design/Shoulder_assembly.md) · [Arms](Design/Arm_interfaces.md) |

In Fusion, upload a STEP through the Data Panel and open it. In FreeCAD, open the FCStd, expand the left or right arm, select a joint and edit **JointAngle** in the Data tab. STEP assemblies are fixed poses; the FCStd contains the movable joint hierarchy.

Use the matching side’s files. The right printed parts mirror the left; actual servo models are rotated into their mounting positions. CAD joint angles are not calibrated motor encoder values.

For edits, save the STEP, export its updated STL, then update the assembly and the other side where applicable. The optional [CAD source workflow](CAD_Source/handed/README.md) records the part placements used to regenerate these outputs.

Before mounting the motors, follow the [DYNAMIXEL Wizard setup and ID map](README.md#set-up-the-servos-before-assembly). Check the arm guide’s current fit note before fabricating affected parts.
