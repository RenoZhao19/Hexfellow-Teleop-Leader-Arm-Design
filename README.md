# Hexfellow teleoperation leader

I’m working toward reproducing FACTR 2 on the Hexfellow MAVER X4 and exploring manipulation tasks with it. This is a two-handed, hand-supported leader for joint-angle teleoperation. Each arm has seven joints and a finger trigger for the GP80 gripper. The joint layout and shoulder spacing follow Hexfellow at 65% scale; leader force feedback is not required.

| Front view | Three-quarter view |
| --- | --- |
| ![Symmetric bimanual leader](Images/Bimanual_symmetric_front.png) | ![Bimanual leader overview](Images/Bimanual_symmetric_overview.png) |

## Design files

- [Complete bimanual STEP](Assemblies/Bimanual_leader.step) · [Poseable FreeCAD model](Assemblies/Poseable_leader.FCStd)
- [Left arm](Left_arm/) · [Right arm](Right_arm/) — each contains its own STEP parts, STL prints and assemblies.
- [Shared torso and foot](Parts/Printable_STEP/) · [Shared STL prints](Parts/Printable_STL/) · [Metal mast and sleeves](Parts/Metal/)

Open STEP files in Fusion or FreeCAD and STL files in your slicer. [Opening and editing the CAD](START_HERE.md)

## Hardware

| Joints | Servo | Both arms |
| --- | --- | ---: |
| J1–J2 | DYNAMIXEL XM430-W210-T | 4 |
| J3–J8, including the trigger | DYNAMIXEL XC330-T288-T | 12 |

The station also uses 26 printed pieces, a **40 × 40 × 2 mm aluminum tube cut to 453 mm**, four internal metal sleeves, and mounting hardware. Both motor types share a regulated **12 V supply**; keep its output within the XC330’s 12 V maximum.

[Hardware and screws](Design/Hardware_buying_guide.md) · [Part quantities](Design/CAD_parts_and_quantities.csv) · [Shoulder and stand assembly](Design/Shoulder_assembly.md) · [Arm assembly](Design/Arm_interfaces.md) · [Grip assembly](Design/FACTR_grip.md)

Known mounting-fit issues remain in the current CAD; see the short note in the [arm guide](Design/Arm_interfaces.md) before fabricating the affected parts.

## Set up the servos before assembly

**It is highly recommended to configure each servo in [DYNAMIXEL Wizard 2.0](https://emanual.robotis.com/docs/en/software/dynamixel/dynamixel_wizard2/) before mounting it on the build.** These are the settings used for this teleop:

| Setting | Left arm | Right arm |
| --- | --- | --- |
| IDs, in J1 → J8 order | **1–8** | **11–18** |
| Baud rate | **1 Mbps (1,000,000 bps)** | **1 Mbps (1,000,000 bps)** |
| Protocol | DYNAMIXEL Protocol 2.0 | DYNAMIXEL Protocol 2.0 |

Connect and configure one servo at a time so the default IDs do not conflict. Assign its ID and baud rate, verify that it reconnects at 1 Mbps, and label it with its joint and side. Then mount the servos and daisy-chain them with power off.

**Every servo on a chain and the teleop connection must use the same baud rate.** Scan the completed chains at 1 Mbps and confirm all 16 IDs. For this hand-supported, angle-only leader, read positions with torque disabled and calibrate each arm’s joint zeros and directions before enabling the follower.

## Printer Setting
I used P1S Bamboo Lab as my printer(PLA matte black), with Wall Loop = 5, Top shell Layer = 5, Bottom Shell Layer = 5, Sparse infill density = 35%, Sparse infill patter = Gyroid, used Tree support with threshold 30 degree.

## Repository folders

| Folder | Contents |
| --- | --- |
| [Left_arm/](Left_arm/), [Right_arm/](Right_arm/) | Side-specific parts, print files and assemblies |
| [Assemblies/](Assemblies/) | Complete station STEP and FreeCAD model |
| [Parts/](Parts/) | Shared torso, foot and metal parts |
| [Design/](Design/) | Assembly guides, hardware list, quantities and references |
| [Images/](Images/) | Current overviews and assembly illustrations |
| [CAD_Source/](CAD_Source/) | Optional scripts and inputs for rebuilding the current CAD |

[FACTR, Hexfellow and ROBOTIS references](Design/Sources.md)
