# Hexfellow teleoperation leader

I’m working toward reproducing FACTR 2 on the Hexfellow MAVER X4 and exploring manipulation tasks with it. This repository contains the mechanical design for a two-handed leader. The current build is for hand-supported joint-angle teleoperation; force feedback is not required. Each arm has seven joints and a finger trigger for the follower’s GP80 gripper. The arm geometry and shoulder spacing follow the Hexfellow model at 65% scale.

| Current XC330 elbow assembly | Current elbow close-up |
| --- | --- |
| ![Nominal CAD of the assembled XC330 elbow revision with the reinforced L5](Images/XC330_bimanual_review.png) | ![Nominal CAD close-up of the L3 cradle, XC330 elbow and L4 fork](Images/XC330_elbow_review.png) |

The following four screenshots show the earlier elbow revision and remain as overall layout references. Use the current assembled STEP and previews above for the changed L3/L4/L5 parts.

| Front three-quarter view | Front view |
| --- | --- |
| ![Both arms extended, with the orange finger triggers and shoulder drums visible](Images/Leader_three_quarter.png) | ![Front of the torso, with both arms hanging beside the mast](Images/Leader_front.png) |

| Side view | Rear three-quarter view |
| --- | --- |
| ![Side profile showing the shoulder drum, bent elbow and trigger grip](Images/Leader_side.png) | ![View from behind the mast showing the torso mount and both arms reaching forward](Images/Leader_rear.png) |

![FACTR-style finger trigger at 0 degrees released and 30 degrees squeezed](Grip_travel.png)

## Build the external-drum version

1. **Inspect the assembly.** Open the full STEP in Fusion or FreeCAD. The torso carries a fixed external drum on each side. An XM430 sits in the drum and turns a faceplate on its factory horn. The next shoulder motor bolts into a removable curved saddle on that plate. [Full bimanual STEP](Assemblies/Bimanual_leader.step) · [Poseable FreeCAD model](Assemblies/Poseable_leader.FCStd)
2. **Order and fabricate the parts.** One station uses 4 XM430-W210-T, 2 XC330-T288-T and 10 XL330-M288-T motors, 26 printed pieces from 16 files, one drilled square aluminum mast and four metal crush sleeves. The buying guide gives installed quantities, screw lengths, head clearances and motor-kit contents. The quantity table identifies the handed palm and trigger prints. [Hardware buying guide](Design/Hardware_buying_guide.md) · [Print and metal quantities](Design/CAD_parts_and_quantities.csv) · [Print files](Parts/Printable_STL/) · [Metal drawings in STEP](Parts/Metal/)
3. **Assemble the stand and one shoulder.** Drill the mast from its bottom datum. Install the case, cable, factory horn and captive faceplate nuts in the illustrated order while the driver still has access. Check the rotating faceplate by hand before loading it with an arm. [Illustrated shoulder and mast assembly](Design/Shoulder_assembly.md) · [Frame and mounting dimensions](Design/Frame_and_shoulder.md)
4. **Fit the arm and grip.** Assemble J2 through J7, then fasten the J8 motor inside the palm. The J8 case takes four 2 × 10 mm plastic tapping screws per hand. Its trigger takes four 2 × 6 mm screws. Support the arm for the first motion check. [Arm installation and screw locations](Design/Arm_interfaces.md) · [Grip assembly and trigger travel](Design/FACTR_grip.md)

**Earlier 3 mm upper-fork update.** The current L2 upper fork already has a **3.00 mm** small-servo pad (formerly 4.20 mm). Keep it if you printed that revision; only replace L2 if yours is the older 4.20 mm version. Its four rear screws are 2 × 10 mm plastic tapping screws. The L4 elbow fork, L5 forearm and L6 wrist saddle use the same revised pad. The existing L2 service cheek still fits. [Updated upper-fork STL](Parts/Printable_STL/L2_Upper_fork.stl) · [STEP for measuring](Parts/Printable_STEP/L2_Upper_fork.step) · [Assembly and hardware](Design/Arm_interfaces.md)

**XC330 elbow revision.** Reprint only L3 upper bone, L4 elbow fork, L4 service cheek and the selected reinforced L5 forearm if you already have the other current parts. The L3 horn foot uses 2 × 8 TAP screws; the L4 horn/idler faces and reinforced L5 horn use 2 × 6 TAP screws. A compact right-angle driver is needed at L3 and one hidden J5 case screw. The 2 × 10 plastic case screws still require an exact thread-compatible source and a sample fit. [Joint-by-joint assembly](Design/Arm_interfaces.md) · [Hardware details](Design/Hardware_buying_guide.md)

## Repository folders

| Folder | What’s inside |
| --- | --- |
| [Assemblies/](Assemblies/) | The complete two-arm station, individual arm assemblies, and released and squeezed grip models in STEP format. Open the FreeCAD assembly to move the joints. |
| [Parts/](Parts/) | Individual parts to print or machine. Use the [quantity table](Design/CAD_parts_and_quantities.csv) to see how many of each you need. |
| [Parts/Printable_STL/](Parts/Printable_STL/) | Meshes to open in your slicer, including the torso, shoulder drums, arm links and handed grips. |
| [Parts/Printable_STEP/](Parts/Printable_STEP/) | Solid CAD versions of the printable parts for measuring fits or modifying geometry. |
| [Parts/Metal/](Parts/Metal/) | STEP models for the drilled aluminum mast and the crush sleeves that sit inside it at each crossbolt. |
| [Design/](Design/) | Illustrated assembly instructions, the hardware buying guide, part quantities, mounting dimensions and design references. |
| [Design/Licenses/](Design/Licenses/) | The upstream Apache 2.0 license for the FACTR grip design. |
| [Images/](Images/) | Current XC330 CAD previews, earlier reference screenshots and close-up diagrams for installing the mast sleeves, shoulder, pitch fork and grip. |
| [Checks/](Checks/) | CAD verification reports and measurement data for joint alignment, collisions, screw clearance, estimated gravity loads and exported files. |
| [CAD_Source/](CAD_Source/) | The editable geometry generators and [instructions for rebuilding the CAD](CAD_Source/README.txt). |
| [CAD_Source/arm/](CAD_Source/arm/) | Scripts that build the arm links, forks and wrist, position the servo models and model the exposed fasteners. |
| [CAD_Source/arm/vendor/](CAD_Source/arm/vendor/) | Download links, filenames and checksums for the two ROBOTIS motor STEP files needed to rebuild the model. |
| [CAD_Source/frame/](CAD_Source/frame/) | The frame and shoulder portion of the CAD build. Its generators are in the source folder below. |
| [CAD_Source/frame/source/](CAD_Source/frame/source/) | Scripts that generate the torso, foot, mast, fixed drum, rotating faceplate and saddle, and check shoulder fastener access. |
| [CAD_Source/grip/](CAD_Source/grip/) | Original FACTR handle and trigger STEP files, plus scripts that adapt them for each hand and check screw fit. |
| [CAD_Source/integration/](CAD_Source/integration/) | Scripts that place the joints, assemble both arms, and export the manufacturing files, grip poses and poseable FreeCAD model. |

## What the CAD checks establish

The November 24 release check passed saved STEP/STL/FreeCAD verification and the continuous center-reaching path check for 4,089 included part pairs. The 1,419-pose regression and local joint checks are documented below. This is a **CAD-checked prototype**: compatible long tapping screws, printed fit, cable routing and powered commissioning still need physical qualification. [Validation report](Checks/XC330_revision_review.md)

The model preserves the follower’s seven shaft lines per arm after scaling. The shoulder mounting faces are 130 mm apart. The shoulder-to-elbow and elbow-to-wrist spans are 192.075 mm and 171.925 mm. [Hexfellow geometry](Checks/Hexfellow_geometry.md) · [Export readback](Checks/Export_readback.txt)

At J1 the rotating faceplate clears the fixed drum rim by **1.50 mm** in the unloaded model. The XM430 output supports the arm through the horn. On the first assembled shoulder, check how much that gap closes under the weight of the arm and a hand on the grip. [Shoulder measurements and tool access](Checks/Shoulder_interfaces.md)

The XC330 elbow revision changes L3, the two L4 fork pieces, and the reinforced L5 forearm. Current checks cover the revised solids; older XM430-elbow motion reports are clearly archived for comparison. Read the [XC330 revision review](Checks/XC330_revision_review.md) and its limits before using a motion path. Physical fit, cable sweep, finger clearance and printed stiffness still need a supported bench check. [Tested motions and collisions](Checks/Collision_and_workspace.md) · [Gravity and actuator estimates](Checks/Gravity_and_actuators.md)

Each side uses **XM430 at J1/J2, XC330-T288-T at J4, and XL330-M288-T at J3/J5/J6/J7/J8**. The XC330 elbow has a fixed case cradle and a moving fork supported at its horn and rear idler. The preferred reinforced L5 is retained. The XC330 accepts **6.5–12.0 V**; use a regulated 11.1 V XM430/XC330 rail and a separate 5 V XL330 rail. The hand-supported leader reads joint angles with torque disabled. Powered teleoperation and encoder calibration remain physical commissioning tasks; this CAD does not implement the follower’s compliant controller.

[Opening and posing the model](START_HERE.md) · [Editable CAD and rebuild instructions](CAD_Source/README.txt) · [FACTR, Hexfellow and ROBOTIS references](Design/Sources.md)

If you already printed parts for the earlier bearing-cartridge shoulder, use its matching assembly, mast and hardware instructions. [Earlier bearing-cartridge revision](https://github.com/RenoZhao19/Hexfellow-Teleop-Leader-Arm-Design/tree/6f87a52b8fcfbeb0d12691ee3ce5d856a338f359)
