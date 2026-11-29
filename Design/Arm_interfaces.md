# Assemble the arms and grips

Each arm uses **XM430-W210-T at J1/J2** and **XC330-T288-T at J3–J8**. Open the matching [left](../Left_arm/Assemblies/Left_leader.step) or [right](../Right_arm/Assemblies/Right_leader.step) assembly for part orientation. The right printed parts are handed, so use their own files.

**Set up each servo in DYNAMIXEL Wizard 2.0 before assembly:** left IDs 1–8, right IDs 11–18, and 1 Mbps throughout. Connect one unconfigured servo at a time to avoid duplicate IDs. [Setup steps](../README.md) · [Hardware and screw list](Hardware_buying_guide.md)

The current CAD still has **0.7 mm overlap at each J4 horn/idler mating face** and **1.8 mm / 1.3 mm gaps at the J3 case / horn interfaces**. Resolve these against the actual hardware before fastening those joints. The cleanup has not changed the CAD or approved replacement screw lengths.

## Screw locations per arm

The XC330 tapping-screw lengths below remain reference callouts pending the mounting-stack check described in the hardware guide. Keep factory center retainers with their horns.

| Joint | Case attachment | Moving attachment | Fasteners per arm |
| --- | --- | --- | --- |
| J1 | XM430 to drum; drum to torso | Faceplate to horn; saddle to faceplate | 4 M4×14; 4 M2.5×7 socket caps; 4 M2×6 socket caps; 3 M3×10 and plain M3 nuts |
| J2 | XM430 to saddle | L2 fork/cheek to horn and rear idler | 4 M2.5×7 pan heads; 4 low-head M2×6 per rotating face; 2 M3×16 lap bolts |
| J3 | XC330 rear case to L2 | L3 to stock horn | 4 reference 2×10 TAP at case; 4 reference 2×8 TAP at horn |
| J4 | XC330 to L3 cradle | L4 fork/cheek to horn and rear idler | 4 reference 2×10 TAP + four 0.3 mm case shims; 4 reference 2×6 TAP per rotating face; 2 M3×16 lap bolts |
| J5 | XC330 rear case to L4 | L5 to horn | 4 reference 2×10 TAP at case; 4 reference 2×6 TAP at horn |
| J6 | XC330 rear case to L5 | L6 to horn | 4 reference 2×10 TAP at case; 4 reference 2×7 TAP at horn |
| J7 | XC330 rear case to L6 | Palm to horn | 4 reference 2×10 TAP at case; 4 reference 2×6 TAP at horn |
| J8 | XC330 rear case to palm | Trigger to horn | 4 reference 2×10 TAP at case; 4 reference 2×6 TAP at horn |

## Shoulder and J2 fork

Follow the [stand and shoulder guide](Shoulder_assembly.md) first. The empty drum bolts into the torso's blind M4 heat-set inserts before the J1 motor and faceplate are installed.

1. Fasten the J2 motor case to its loose saddle with four M2.5×7 pan-head screws.
2. Install the HN12-N101 driven horn, factory center screw and thrust washer, then the HN12-I101 rear idler, bearing and cap. Follow the [ROBOTIS assembly instructions](https://emanual.robotis.com/docs/en/dxl/x/xm430-w210/#how-to-assemble).
3. Separate the L2 service cheek and seat the two halves around the motor. Use four low-head M2×6 screws on each rotating face.
4. Join the cheek lap with two M3×16 button-head bolts. Put the heads toward the motor and locking nuts outward, with a 0.5 mm M3 washer under each head and nut. Support the arm while checking free movement.

## J3 and the elbow

1. Mount J3's bare rear case to L2, without an optional rear idler. Resolve the modeled mounting gaps and check the selected screws before tightening.
2. Attach L3 to the J3 horn **before inserting J4 into the L3 cradle**. Use a compact right-angle driver where the bone blocks a straight approach.
3. Fit the XC330 elbow with its stock driven horn and an **FPX330-H101 rear idler**, cap and matching retainer. The larger X430 idler is not interchangeable.
4. Place one 0.3 mm shim between the J4 case and L3 at each of the four case screws. Connect the cables while the fork is open.
5. Fit the L4 fork and service cheek to the horn and rear idler only after resolving their mating-face interference. Close the lap with two M3×16 bolts, four 0.5 mm M3 washers and two locking nuts. The fixed L3 cradle stays with the case while L4 rotates.
6. Install J5 on L4 before adding L5. A low-profile right-angle driver is needed for the hidden case screw.

## Forearm, wrist and hand

1. Attach the reinforced L5 to J5's horn while the elbow is accessible. A long, slender screwdriver helps reach the horn screws.
2. Mount J6's rear case to L5, then attach L6 to its horn. Keep the orientation shown in that side's assembly.
3. Mount J7's rear case to L6 and attach the handed palm to its horn.
4. Mount J8 inside the palm and attach the handed trigger. Fit the cables before closing access around the motors. [Grip instructions](FACTR_grip.md)

## Wiring and first movement

Use the common regulated 12 V supply and TTL wiring described in the [hardware guide](Hardware_buying_guide.md#power-and-ttl-wiring). All servos and the teleop interface must use **1 Mbps**.

With power disconnected, support the hand and move each joint gently, checking screw heads, cable loops and neighboring parts. During powered setup, keep the follower disabled and the leader's torque off. Confirm each ID, encoder zero, direction and trigger endpoints before enabling teleoperation. This leader is hand-supported; it is not required to hold its pose or provide force feedback.
