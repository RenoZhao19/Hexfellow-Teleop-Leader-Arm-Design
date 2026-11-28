# Assemble the arms and grips

**November 28 handed revision:** the uploaded arm parts have unresolved elbow interference and J3 mounting gaps. Several screw-seat lands are now 2.3–2.4 mm rather than the 3 mm assumed by earlier callouts. Changed-interface screw lengths and engagement must be rechecked; the older 2 × 10 TAP projection claims below are not qualified for these new parts. The detailed callouts below are retained from the November 24 revision. No replacement purchase specification is approved by this update. See the [current measurements](../Checks/Handed_revision_review.md) before fabrication.

Each arm uses XM430-W210-T at J1/J2, **XC330-T288-T at J4**, and XL330-M288-T at J3/J5/J6/J7/J8. J2 and J4 both use a driven horn and a rear idler, but their motor sizes and fasteners are different. The new L3 cradle holds both sides of the **fixed J4 case**; the L4 fork and service cheek rotate with its horn and idler. Use the matching side STEP for motor orientation, cable outlets and neutral horn clocking. [Left arm](../Left_arm/Assemblies/Left_leader.step) · [Right arm](../Right_arm/Assemblies/Right_leader.step) · [Buying guide](Hardware_buying_guide.md)

The November 24 revision described below replaced only L3, the two L4 pieces and the preferred reinforced L5. The November 28 upload additionally changes L2 and L6; consult the current review for those interfaces. Dimensions below are nominal CAD measurements; qualify screw threads and the actual printed fit before duplicating both arms.

## Screw locations per arm

| Joint | Fixed case attachment | Moving attachment | Screws per arm |
|---|---|---|---|
| J1 · external shoulder | XM430 to fixed drum; drum to torso | Faceplate to HN12-N101; saddle to faceplate | 4 M4 × 14 to torso; 4 M2.5 × 7 socket caps to case; 4 M2 × 6 socket caps to horn; 3 M3 × 10 and captive M3 nuts. |
| J2 · shoulder pitch | XM430 to loose saddle | L2 fork and L2 service cheek to horn/idler | 4 M2.5 × 7 pan heads; 4 low-head M2 × 6 per rotating face; 2 M3 × 16 lap bolts. |
| J3 · upper-arm roll | XL330 rear case to L2 | New L3 foot to stock horn | 4 plastic taps 2 × 10 at case; **4 factory 2 × 8 TAP** at horn. |
| J4 · elbow pitch | XC330 case to both sides of L3 cradle | L4 fork and service cheek to X330 horn/idler | **4 plastic taps 2 × 10 and 4 case shims, 0.3 mm thick**; **4 factory 2 × 6 TAP per rotating face**; 2 M3 × 16 lap bolts. |
| J5 · forearm roll | XL330 rear case to L4 | Preferred reinforced L5 to horn | 4 plastic taps 2 × 10 at case; **4 factory 2 × 6 TAP** at horn. |
| J6 · wrist pitch | XL330 rear case to L5 | Unchanged L6 saddle to horn | 4 plastic taps 2 × 10 at case; 4 plastic taps 2 × 7 at horn. |
| J7 · wrist roll | XL330 rear case to L6 | Handed palm to horn | 4 plastic taps 2 × 10 at case; 4 factory 2 × 6 TAP at horn. |
| J8 · trigger | XL330 rear case to handed palm | Handed lever to horn | 4 plastic taps 2 × 10 at case; 4 factory 2 × 6 TAP at horn. |

The exact factory-compatible **2 × 10 TAP source is unresolved**, as is a qualified sample for the unchanged 2 × 7 callout. The lengths above satisfy the nominal stacks; they are not approval to substitute ordinary M2 machine screws. Factory 2 × 6 and 2 × 8 TAP screws are listed in the XL330 kits. Retain each horn's factory center screw separately from the four perimeter screws. [Head dimensions, quantities and sourcing status](Hardware_buying_guide.md)

## Assemble the unchanged J2 shoulder pitch fork

Support the arm and disconnect motor power. Start with the J1 faceplate, J2 motor and saddle. Install the J2 case screws while the saddle is detached. [External shoulder sequence](Shoulder_assembly.md)

![J2 XM430 pitch fork with driven horn, idler and service cheek; this illustration does not show the smaller J4 elbow](../Images/Pitch_fork_assembly.png)

1. Fasten the J2 case to the loose saddle with four M2.5 × 7 pan heads on the 24 × 12 mm pattern. The 4.3 mm land leaves 2.7 mm inside the case against a 3.0 mm maximum.
2. Fit the HN12-N101 horn, OEM center screw and thrust washer, then the HN12-I101 rear idler, bearing and DC12 cap. Follow the factory indexing procedure. [ROBOTIS X430 assembly](https://emanual.robotis.com/docs/en/dxl/x/xm430-w210/#how-to-assemble)
3. Separate the L2 service cheek, seat both halves and start four low-head M2 × 6 on **each** Ø16 pitch circle. The 4.35 mm cheeks leave 1.65 mm nominal engagement in the 2.0 mm maximum taps.
4. Join the lap with two M3 × 16 button heads, head toward the motor and low locking nut outward. Use a Ø3.2 × Ø7 × 0.5 washer under both head and nut. Tighten evenly and check nut engagement and free movement with the arm supported.

## Install J3 and the new L3 cradle

The rear pad on L2 remains **3.00 mm** thick, with four holes on a 16 × 30 mm rectangle. Omit the optional X330 rear idler at J3 so its bare case sits flush. Four 2 × 10 plastic taps project 7.0 mm through the pad; after the rear case's 4.5 mm clearance entrance, nominal pilot reach is 2.5 mm. A 2 × 8 reaches only 0.5 mm into that pilot; a 2 × 12 can bottom out.

Attach L3 to J3 **before inserting the J4 motor into its cradle**. The new L3 horn foot is **5.5 mm**, so four factory 2 × 8 TAP screws give 2.5 mm nominal reach into the horn's 3.0 mm maximum. The previous 2 × 7 callout is no longer used here. A compact right-angle driver is needed: a 4 mm nose and side approach were checked in the nominal CAD. Verify your actual bit and tool fit; a long straight shaft alone does not solve this access.

## Install the XC330 elbow and close L4

1. Inventory an **XC330-T288-T**, its stock driven horn/retainer, and an **X330 rear idler with its cap and retaining screw**. The rear idler is not included with the servo. One FPX330-H101 4pcs Set covers both elbows and leaves spares; the X430 HN12-I101 is incompatible. [ROBOTIS X330 idler kit](https://robotis.us/products/fpx330-h101-4pcs-set) · [XC330 assembly](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/#how-to-assemble)
2. With both L4 pieces removed, slide the motor into the open side of L3. Place one **Ø2.2 × Ø5 × 0.3 mm shim between the case and cradle at each of the four case screws**. Do not put them under the heads. Fit the four thread-compatible 2 × 10 plastic taps. Most seats are 3.0 mm; the rear upper head seat has a 0.5 mm recess. With the shims, nominal case insertion is 6.7 mm at three seats and 7.2 mm at the recessed seat. Check the real pilot and tip clearance before tightening. The screw heads and a 6 mm straight driver-shaft envelope clear with L4 absent.
3. Connect the J4 leads before closing the fork. Fit the factory driven horn and rear idler hardware, then fit the main L4 fork and detachable L4 service cheek. Start **four factory 2 × 6 TAP per face** on the Ø12 pitch circle. Each 3.5 mm cheek leaves 2.5 mm nominal reach into the horn/idler's 3.0 mm maximum.
4. Close the flat lap with two M3 × 16 button-head bolts, four 0.5 mm M3 washers and two low locking nuts, using the same head/nut orientation as J2. The combined printed lap is 9.0 mm. With two washers and a 4 mm nut, a 16 mm bolt leaves about 2 mm beyond the nut. Keep both rotating faces parallel and confirm the fork turns without pinching the case.
5. Install the J5 XL330 rear case on L4's 3.0 mm pad before adding L5. One hidden J5 case screw has **no straight axial screwdriver route** in the selected groove-free L4. Use a low-profile right-angle tool; an approximately 8 mm nose envelope was checked. Confirm access with your screw and tool before final assembly.

The fixed L3 cradle must remain stationary with the motor case while L4 rotates. The nominal J4 mapping remains −60° to +125°; that is a kinematic range, not a statement that every complete-arm pose in it is collision-free.

## Fit the reinforced L5, wrist and grips

1. Leave the J5 horn and its center retainer installed. Attach the selected two-rib L5 using **four factory 2 × 6 TAP** on its Ø12 pitch circle. The 4.2 mm foot gives **1.8 mm nominal engagement**. Use a slender driver shaft no larger than 4 mm, with at least 40 mm exposed length before a handle up to 25 mm diameter. Fit this subassembly while the elbow is open and accessible. The nominal tool check does not establish printed pull-out strength.
2. Mount J6's bare rear case on L5 with four thread-compatible 2 × 10 taps through the **3.0 mm screw-seat lands**. The selected reinforced L5 has thicker ribs behind and between those lands; the whole rear plate is not uniformly 3 mm. The case-contact plane remains unchanged and the conservative 20 × 34 × 23 mm case-body envelope is clear. A 4.6 mm shaft with 40 mm exposed length and a 25 mm handle cleared the checked CAD. Fit L6 to the J6 horn using its existing four 2 × 7 taps: 4.2 mm of print leaves 2.8 mm nominal horn reach. Keep the dogleg orientation shown in the matching arm STEP.
3. Fit J7's rear case on L6 with four 2 × 10 taps, then the handed palm with four 2 × 6 TAP. Fit J8 to the palm with four 2 × 10 taps and its trigger with four 2 × 6 TAP. Verify both molded stops with the hand supported. CAD trigger travel is 0° to 30°; calibrate each hand's real endpoints and encoder sign before mapping to GP80 opening. [Grip assembly](FACTR_grip.md)

![Palm, trigger motor and lever screw groups](../Images/Grip_assembly.png)

## Harness and first motion check

Use a regulated 11.1 V rail for J1/J2/J4 and a separate 5.0 V rail for the XL330s. XC330-T288-T is rated 6.5–12.0 V, so the shared higher rail must stay within the XM430/XC330 overlap of 10.0–12.0 V. Isolate power pins at J2–J3, J3–J4 and J4–J5 while preserving TTL data and a shared ground. [Power and TTL wiring](Hardware_buying_guide.md#power-and-ttl-wiring)

With power disconnected, support the hand and move one joint at a time. Check screw heads, connector exits, a real service loop, inter-arm clearance and the J1 seam. During powered commissioning keep the follower disabled, identify every motor and verify zeros/signs. For angle-only teleop the leader remains powered for encoder reads with torque disabled; it does not need to hold its pose or generate reflected force. Confirm startup and goal-update settings do not turn torque on unexpectedly.

The former whole-station motion and gravity checks used different L3/L4/L5 solids. Use only results identified as applying to the current revision; full validation and physical testing must not be inferred from the old reports. Cable bending, printed tolerances, screw retention and hand clearance require an actual supported assembly. [Station check status](../Checks/Collision_and_workspace.md) · [Joint conventions](../Checks/Hexfellow_geometry.md)
