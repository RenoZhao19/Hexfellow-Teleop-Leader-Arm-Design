# XC330 elbow and reinforced L5 integration review

Release validation: November 24, 2026. Base repository revision: `fb770ca945e4ff2e4382fda366335a68adc9a375`.

The review assembly combines the three supplied elbow STEP files with the earlier **L5_Forearm_Reinforced_Candidate** selected by Reno. It retains the external-drum torso and all existing joint axes. This is a nominal CAD-validated prototype, not a physically commissioned teleoperation system. This is the published XC330 elbow revision.

## Exact scope

| Component | Authoritative revision | Change |
|---|---|---|
| L3 upper bone | Uploaded `L3_Upper_bone_XC330_T288_Dual_Cradle.step` | Dual-sided case cradle for the smaller elbow servo |
| L4 elbow fork | Uploaded `L4_Elbow_fork_current.step` | XC330 horn interface; flat lap without the rejected long access groove |
| L4 service cheek | Uploaded `L4_Elbow_service_current.step` | Matching removable rear-idler support |
| L5 forearm bone | Earlier `L5_Forearm_Reinforced_Candidate.step` | Preferred reinforced ribs; original mounting interfaces retained |

These four STEP masters are copied byte-for-byte. Their matching STL files are regenerated as closed, connected meshes. **All other 26 manufacturing files are byte-for-byte unchanged**, including the existing 3 mm L2 pad, torso, shoulders, wrist, grips and metal parts. Left, right, full bimanual STEP and poseable FreeCAD assemblies are regenerated. The grip-only assemblies are unchanged.

Per arm: **2 XM430-W210-T (J1/J2), 1 XC330-T288-T (J4), 5 XL330-M288-T (J3/J5/J6/J7/J8)**. Two arms require 4 XM430, 2 XC330 and 10 XL330. Printed part counts remain 26 pieces from 16 designs.

## Evidence and limits

| Check | Result | What it establishes |
|---|---|---|
| Approved geometry identity | Four input STEP hashes retained; imported BREP topology/surfaces serialize identically | No unintended redraw or replacement of the selected geometry |
| Fresh source rebuild | 27 arm entries reproduced with identical manifests and BREP bytes | The source override rebuilds the assembled revision |
| Manufacturing exports | Four regenerated STLs are closed, manifold, single-component; volume differs from solid by <0.6% | Usable mesh topology; does not choose a print orientation or establish strength |
| Assembly export/readback | 101 station occurrences; 45 per arm; maximum centroid drift <0.00014 mm | Correct component names, solid counts, volumes and placements survive STEP export |
| Poseable assembly | Saved file reopened successfully; all 16 joints/triggers exercised; J4 cases remain fixed | CAD joint hierarchy moves the intended components |
| Actual shaft alignment | All 14 horn shaft lines coincide with the specified joint lines | The smaller J4 keeps the original elbow axis |
| Hexfellow kinematics | 256 independent poses per arm; maximum wrist error 0.00000147 mm | Ideal seven-axis geometry matches the referenced follower at 65% scale |
| Complete elbow-interface motion | J4 −60°…125°; all 24 group-3/group-4 pairs accounted for: 16 newly certified, 6 covered by exact-input certificates, 2 intended supplier bearing contacts | Local nominal motion clearance, including J5 case and fasteners; specified shims/hardware required |
| Whole-station regression | 395 original poses plus 1,024 additional poses; no formerly clear sampled pose becomes colliding | Existing invalid poses still collide; some overlaps are larger with reinforced L5. See [exact scope and witnesses](Collision_and_workspace.md) |
| Static gravity estimate | 394.52 g nominal moving mass per arm; J4 maximum observed gravity demand 0.2563 N·m | Model demand only; no sustained-holding, thermal or force-feedback rating |

**The specified center-reaching path now has a continuous whole-bimanual clearance certificate:** all 4,089 included part pairs passed, with zero unproven pairs. Local J3/J4/J5/J6 certificates remain applicable. This is a path-specific nominal geometric result; the full independent joint-limit box still contains the documented collisions. See the current collision report for exact coverage and assumptions.

See [export readback](Export_readback.txt), [measured shafts](Measured_CAD_shafts.csv), [unchanged-file hashes](Unchanged_component_hashes.json), [local elbow audit](XC330_elbow/LOCAL_ELBOW_AUDIT.md), [follower comparison](XC330_elbow/follower_kinematics.json) and [gravity estimates](Gravity_and_actuators.md). Historical XM430-elbow motion reports are separately labeled in `Baseline_XM430_elbow/`.

## Hardware conditions before building

1. **Qualify the long plastic-tapping screws.** The case pads require 2×10 mm TAP with the factory-compatible thread. The unchanged J6 horn's 2×7 callout also requires a matching sample. The lengths fit the modeled stack, but an approved replacement thread/product has not been established. Ordinary M2 machine screws are not validated substitutes. Check the actual screw and pilot on one unpowered servo before ordering a batch.
2. **Buy the rear idlers.** Each J4 needs an X330 rear idler/cap and matching retaining hardware; these are separate from the XC330 servo. One FPX330-H101 4PCS kit covers both elbows with spares. Preserve the factory driven-horn retainers.
3. **Match the assembly tools and fasteners.** L3/J3 and the hidden L4/J5 screw need compact right-angle access. The preferred L5 retains the narrow channels: a 4 mm shaft with at least 40 mm free reach was checked at J5. Use the specified 0.3 mm case shims and 0.5 mm lap washers. These are tool envelopes; a particular commercial driver still needs a physical trial.
4. **Separate the power rails.** XM430/XC330 share a regulated 11.1 V rail, with a 12.0 V maximum at the XC330. XL330 uses a separate regulated 5 V rail. Preserve common data/ground appropriately while isolating power at voltage transitions.
5. **Commission the actual station.** Support the arm, verify printed fit and cable slack, check IDs/model numbers/encoder direction/zero, then test angle mapping at low speed before normal follower operation. Hand-supported angle teleoperation does not require gravity holding or force reflection. No powered hardware, printed-load or controller test has been performed here.

The complete stack dimensions, quantities and sequence are in the [hardware buying guide](../Design/Hardware_buying_guide.md) and [arm assembly guide](../Design/Arm_interfaces.md).

## Publication recheck

On November 24 the saved package was recovered and all 76 update-file hashes were verified. All 101 composed BREP hashes matched the previous audit. The three saved assembly STEPs, four changed manufacturing meshes, four servo screw-seat interfaces and all 16 FreeCAD joint/trigger nodes were rechecked. The native assembly now uses unique left/right occurrence labels so FreeCAD cannot alter numerical screw dimensions while disambiguating duplicate names. This label correction changes no geometry.
