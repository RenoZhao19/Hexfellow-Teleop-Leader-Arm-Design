# Hexfellow teleoperation leader

I’m working toward reproducing FACTR 2 on the Hexfellow MAVER X4 and exploring manipulation tasks with it. This repository contains a two-handed leader for hand-supported joint-angle teleoperation. Each arm has seven joints and a finger trigger for the follower’s GP80 gripper. The joint layout and shoulder spacing follow the Hexfellow model at 65% scale; leader force feedback is not required.

**Current revision: CAD review with unresolved fit issues — not ready to print.** This revision preserves Reno’s November 28 left-arm STEP files and creates matching right-side prints. At the modeled mounting positions, the two L4 mating faces overlap the elbow horn and rear idler by 0.7 mm each; the J3 case and horn interfaces have 1.8 mm and 1.3 mm gaps. Changed screw-seat thicknesses also require a fresh screw-length check. These findings have not been repaired. [Current measurements and limits](Checks/Handed_revision_review.md)

| Symmetric front overview | Three-quarter overview |
| --- | --- |
| ![Current handed CAD assembly, front view; unresolved mounting fit issues remain](Images/Bimanual_symmetric_front.png) | ![Current handed CAD assembly, three-quarter view; unresolved mounting fit issues remain](Images/Bimanual_symmetric_overview.png) |

These pictures are rendered from the CAD. The right printed parts are reflected from the left design. Actual servo models use proper rotations, preserving their physical horn, idler and case geometry. A symmetric picture does not establish mechanical fit.

## Inspect the current design

- [Complete bimanual STEP](Assemblies/Bimanual_leader.step) · [Poseable FreeCAD model](Assemblies/Poseable_leader.FCStd)
- [Left arm assembly](Left_arm/Assemblies/Left_leader.step) · [Left STEP parts](Left_arm/STEP/) · [Left STL parts](Left_arm/STL/)
- [Right arm assembly](Right_arm/Assemblies/Right_leader.step) · [Right STEP parts](Right_arm/STEP/) · [Right STL parts](Right_arm/STL/)
- [Shared torso and foot STEP](Parts/Printable_STEP/) · [Shared STL](Parts/Printable_STL/) · [Metal mast and sleeves](Parts/Metal/)

The left STEP masters retain the uploaded geometry and file contents. Use each side’s own folder: the right parts are no longer just a second copy of the left print files. The torso, foot and mast remain shared station components.

Each arm uses **XM430-W210-T at J1/J2, XC330-T288-T at J4/J3/J5/J6/J7/J8**. A complete station uses 4 XM430, 12 XC330 motors, 26 printed pieces, one drilled aluminum mast and four crush sleeves. Read the current fit report before fabricating the changed arm parts or ordering their screws.

## Repository folders

| Folder | What’s inside |
| --- | --- |
| [Left_arm/](Left_arm/) | The authoritative left STEP parts, their STL meshes, and the assembled left shoulder, arm and hand. |
| [Right_arm/](Right_arm/) | Matching right STEP parts, STL meshes, and the assembled right shoulder, arm and hand. |
| [Assemblies/](Assemblies/) | The complete bimanual STEP and poseable FreeCAD station. |
| [Parts/Printable_STEP/](Parts/Printable_STEP/) | Shared printed torso and table foot as solid CAD. |
| [Parts/Printable_STL/](Parts/Printable_STL/) | Shared torso and foot meshes for the slicer. |
| [Parts/Metal/](Parts/Metal/) | STEP models for the drilled 40 × 40 × 2 mm aluminum mast and its internal crush sleeves. |
| [Design/](Design/) | Assembly instructions, hardware references, quantities and mounting dimensions. Changed arm interfaces still need the checks identified in the current review. |
| [Design/Licenses/](Design/Licenses/) | The upstream Apache 2.0 license for the FACTR grip. |
| [Images/](Images/) | Current CAD overviews, installation diagrams and retained screenshots of earlier revisions. |
| [Checks/](Checks/) | Measurement and verification reports. Start with [Handed_revision_review.md](Checks/Handed_revision_review.md); earlier reports apply to their named revisions. |
| [CAD_Source/handed/](CAD_Source/handed/) | The current assembly, mirroring, export, validation and rendering workflow, with pinned reference hardware geometry. |
| [CAD_Source/arm/](CAD_Source/arm/) | Earlier arm generators and ROBOTIS input references, retained for design history. |
| [CAD_Source/frame/source/](CAD_Source/frame/source/) | Earlier generators for the shared frame and shoulder components. |
| [CAD_Source/grip/](CAD_Source/grip/) | Original FACTR grip geometry and earlier adaptation scripts. |
| [CAD_Source/integration/](CAD_Source/integration/) | Original joint conventions and export helpers, plus checks for earlier releases. |

## Assembly references and validation limits

The [shoulder assembly guide](Design/Shoulder_assembly.md) explains the unchanged stand and torso connection. Each empty shoulder drum bolts into **blind M4 heat-set inserts on the torso’s outward face** before the motor and rotating faceplate are installed. No inner through-hole or inner nut is required.

The [hardware guide](Design/Hardware_buying_guide.md), [arm installation guide](Design/Arm_interfaces.md), and [quantity table](Design/CAD_parts_and_quantities.csv) identify the components. The previous screw-length recommendations for changed arm interfaces must be rechecked against the new lands, gaps and elbow interference; they are not newly qualified purchasing instructions.

The November 24 collision and export checks describe the previous geometry. They do **not** validate the November 28 masters or the newly mirrored right parts. The [current review](Checks/Handed_revision_review.md) states what was checked and the failures that remain. Physical printed fit, screw compatibility, cable routing, stiffness, joint zeros, encoder signs and powered follower commissioning still need verification.

Use a regulated **12 V rail for both XM430/XC330**(You can technically make the same build with XL330 at J4/J3/J5/J6/J7/J8 but then you must use different power rail for them), following the [wiring guide](Design/Hardware_buying_guide.md#power-and-ttl-wiring). For this angle-only leader, keep torque disabled and support the arms. This mechanical CAD does not implement Hexfellow’s compliant controller.

[Opening and posing the model](START_HERE.md) · [Current rebuild instructions](CAD_Source/handed/README.md) · [Design references](Design/Sources.md) · [Earlier grip travel illustration](Grip_travel.png)
