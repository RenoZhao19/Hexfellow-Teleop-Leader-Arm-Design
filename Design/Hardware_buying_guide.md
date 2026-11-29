# Hardware buying guide

Quantities cover **both arms**. Use the matching [left](../Left_arm/) and [right](../Right_arm/) parts, plus the shared torso and foot. The build contains **26 printed pieces**, one aluminum mast and four internal sleeves. [Part quantities](CAD_parts_and_quantities.csv) · [Assembly instructions](Arm_interfaces.md)

## Motors and electronics

| Item | Quantity | Location |
| --- | ---: | --- |
| [DYNAMIXEL XM430-W210-T](https://emanual.robotis.com/docs/en/dxl/x/xm430-w210/) | 4 | J1 and J2 on each arm |
| [DYNAMIXEL XC330-T288-T](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/) | 12 | J3 through J8 on each arm |
| HN12-N101 driven horn, factory center screw and thrust washer | 4 sets | XM430 outputs; inventory the motor boxes first |
| HN12-I101 rear idler, bearing and DC12 cap | 2 sets | J2 rear support |
| [FPX330-H101 4pcs Set](https://robotis.us/products/fpx330-h101-4pcs-set) | 1 kit; use 2 idlers/caps | J4 rear support; use the matching retaining screws |
| XC330 stock horns and factory center retainers | 12 sets | Keep these with their motors |
| U2D2 or compatible TTL interface, USB cable and power distribution | 1 system | Teleoperation communications |
| Regulated 12 V supply | 1 system | Shared XM430/XC330 power; size for the actual load |
| X-series three-pin TTL leads | 14 inter-motor leads, plus controller lead(s) | Seven spans per arm; choose lengths with joint movement in mind |

**Configure the servos in DYNAMIXEL Wizard 2.0 before mounting them.** This build uses left-arm IDs **1–8**, right-arm IDs **11–18**, and **1 Mbps** on every servo and the teleop connection. See the [README setup steps](../README.md).

## Stand and shoulder hardware

Dimensions are in mm. Screw lengths are measured **under the head**; Ø means diameter. Head style matters where a recess or moving part limits clearance.

| Item | Quantity | Location / notes |
| --- | ---: | --- |
| 6061 square aluminum tube, **40 × 40 × 2 wall, 453 long** | 1 | Mast; drill using the [stand instructions](Shoulder_assembly.md#prepare-the-stand) |
| Aluminum sleeve, **Ø10 outside × Ø6.6 bore × 36 long** | 4 | Inside the mast at each crossbolt; fit to its actual inside width |
| M6 × 1.0 × **75** hex-head bolt, 10 mm across flats | 1 | Lower mast crossbolt |
| M6 × 1.0 × **65** hex-head bolt, 10 mm across flats | 3 | Other mast crossbolts |
| M6 × 1.0 bench bolts, length to suit table | 4 | Foot to table; M6 × 45 is the example for a 25 mm bench |
| M6 hex nut, 10 mm across flats × 5 high | 8 | Four mast bolts and four bench bolts |
| Flat washer, **Ø6.4 × Ø12 × 1.6** | 16 | Both sides of the M6 bolts |
| M4 × 0.7 × **14**, unflanged button socket head, ≤Ø7.6 × 2.2 | 8 | Empty shoulder drums to torso, four per side |
| Short M4 heat-set insert, **ruthex RX-M4Sx4.0**, Ø6.3 × 4 long | 8 | Blind torso pockets; install before mounting the drums |
| M2.5 × 0.45 × **7**, socket cap head, ≤Ø4.5 × 2.5 | 8 | J1 XM430 cases to drums |
| M2 × 0.4 × **6**, socket cap head, ≤Ø3.8 × 2 | 8 | J1 faceplates to driven horns |
| M3 × 0.5 × **10**, socket cap head, ≤Ø5.5 × 3 | 6 | J2 saddles to J1 faceplates |
| Plain M3 DIN 934 nut, 5.5 mm across flats × 2.4 high | 6 | Captive pockets behind the faceplates |
| M2.5 × 0.45 × **7**, pan head, ≤Ø5.1 × 2.3 | 8 | J2 XM430 cases to saddles |
| M2 × 0.4 × **6**, low socket head, ≤Ø4.2 × 1.5 | 16 | J2 fork horn and idler faces; four per face |
| M3 × 0.5 × **16**, unflanged button socket head, ≤Ø5.7 × 1.75 | 8 | J2 and J4 detachable cheek laps |
| M3 locking nut, 5.5 mm across flats × ≤4 high | 8 | Cheek lap bolts |
| Flat washer, **Ø3.2 × Ø7 × 0.5** | 16 | Both sides of the cheek lap bolts |

For a different table thickness, add the printed foot thickness below the bolt recess, table/backer thickness, both washers, nut and thread protrusion to select the bench bolt length. Check full nut engagement before tightening.

## XC330 fasteners

**Check the revised mounting stacks before ordering these screws in bulk.** The lengths below are the previous design callouts, not newly qualified replacements. The revised case screw lands include 2.3–2.4 mm sections; the J3 gaps and J4 horn/idler interference also need resolution. Use factory-compatible **plastic tapping screws**, not ordinary M2 machine screws. The exact compatible 2×10 and 2×7 supply still needs confirmation with ROBOTIS or a matching sample.

| Previous callout | Quantity | Location |
| --- | ---: | --- |
| **2 × 10 TAP**, head ≤Ø4.3 × 1.7 | 40 | J3–J7 case mounts, four per motor |
| **2 × 10 TAP**, head ≤Ø3.7 × 1.8 | 8 | J8 case mounts, four per hand |
| **2 × 8 TAP**, head ≤Ø4.3 × 1.7 | 8 | J3 horn to L3, four per arm |
| **2 × 7 TAP**, head ≤Ø4.3 × 1.7 | 8 | J6 horn to L6, four per arm |
| **2 × 6 TAP**, head ≤Ø4.3 × 1.7 | 24 | J4 horn/idler faces and J5 horn to L5 |
| **2 × 6 TAP**, head ≤Ø3.7 × 1.7 | 16 | J7 horn to palm and J8 horn to trigger |
| M2 shim, **Ø2.2 × Ø5 × 0.3** | 8 | Between J4 case and L3 cradle, one per case screw |

Keep each motor's factory horn center screw separate from its four perimeter screws. Retain the X330 rear-idler kit's matching screws and caps. Confirm actual screw projection and seating on one unpowered assembly before duplicating it. [XC330 drawings and assembly](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/#drawings)

## Power and TTL wiring

The XM430-W210-T and XC330-T288-T can share a regulated supply. This build uses **12 V**; the XC330's **12.0 V maximum must not be exceeded**, including supply overshoot. ROBOTIS recommends 11.1 V for the XC330; the models' common rated range is **10.0–12.0 V**. [XM430 ratings](https://emanual.robotis.com/docs/en/dxl/x/xm430-w210/) · [XC330 ratings](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/)

Daisy-chain the TTL servos with matching polarity, shared ground and the same baud rate. There is no separate low-voltage motor rail in this build. A [U2D2](https://emanual.robotis.com/docs/en/parts/interface/u2d2/) handles communications; provide external motor power. Keep torque disabled for this hand-supported, joint-angle leader and verify encoder direction/zero before enabling the follower.
