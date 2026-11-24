# Read-only hardware and assembly-access audit

Scope: exact three uploaded L3/L4 STEP files, plus the restored reinforced L5 candidate. No CAD was changed. Nominal bores, head envelopes and stated tool envelopes pass the geometric checks. This is not a physical assembly, print-strength or torque validation.

## Fasteners required by the actual geometry

All counts below are **per arm**. “2 mm TAP” means the factory-compatible plastic-tapping thread, not a generic M2 machine screw. Length is under-head length.

| Interface | Quantity and screw | Printed grip | Calculated engagement / condition |
|---|---|---:|---|
| L3 → J3 horn | 4 × 2×8 mm TAP | 5.5 mm | 2.5 mm in horn; 3 mm maximum |
| L3 → J4 XC330 case | 4 × 2×10 mm TAP | 3 mm, with 0.3 mm shim inside | Front pair 3.2 mm pilot engagement; rear lower 2.2 mm; recessed rear upper 2.7 mm |
| L4 → J4 driven horn and rear idler | 8 × 2×6 mm TAP | 3.5 mm | 2.5 mm in each horn/idler; 3 mm maximum |
| L4 service-cheek lap | 2 × M3×16 socket-head machine bolts | 9 mm | Two 0.5 mm washers and one 4 mm-high nyloc nut per bolt; about 2 mm thread protrusion |
| L4 → J5 rear case | 4 × 2×10 mm TAP | 3 mm | 7 mm case insertion; 2.5 mm engagement in the Ø1.6 mm pilot |
| Reinforced L5 → J5 horn | 4 × 2×6 mm TAP | 4.2 mm | 1.8 mm horn engagement; **2×8 mm is too long** (3.8 mm insertion) |
| Reinforced L5 → J6 rear case | 4 × 2×10 mm TAP | 3 mm | 7 mm case insertion; 2.5 mm pilot engagement |

For the interfaces in this table only, both arms need 8 × 2×8 TAP, 24 × 2×6 TAP, 24 × 2×10 TAP, 4 × M3×16 bolts, 8 M3 washers and 4 M3 nyloc nuts. This excludes unchanged joints and original servo-retaining hardware.

The 2×10 TAP choice is dimensionally appropriate but **an approved exact replacement thread form/pitch has not been established**. Do not buy a generic M2×10 machine screw on the assumption it is equivalent. ROBOTIS S3 M2×10 is sold for AX-series and is not established as the X330 TAP replacement. The supplied X330 2×8 TAP is too short at the 3 mm rear-case pads: it reaches only 0.5 mm into the pilot; a 2×6 screw does not reach the pilot.

J4 cradle requires four flat shims per arm, **2.2 mm ID × 5 mm OD × 0.3 mm thick**, between case and printed pad. The inner gap is 23.6 mm for a 23 mm case. Screw-head envelopes tested are at most Ø4.3 × 1.7 mm. Rear upper seat is recessed 0.5 mm.

## Exact M3 lap stack and collision-envelope assumptions

The two axes are x=14.55 mm, z=313.52/325.52 mm. Bolts point +Y. The printed grip occupies y=-27.5 to -18.5 mm. Each head-side washer occupies y=-28.0 to -27.5; the M3×16 bolt under-head plane is y=-28.0 and its tip is y=-12.0. Each nut-side washer occupies y=-18.5 to -18.0; a 4 mm-high nut occupies y=-18.0 to -14.0. A nominal 3 mm-high socket head ends at y=-31.0. The conservative moving hardware envelope is Ø7.2 mm, y=-32 to -12 mm.

Both 0.5 mm washers are required for this certificate. Without the head-side washer the 16 mm tip would reach y=-11.5, outside that tested envelope. Check actual fastener dimensions; do not silently substitute taller nuts, longer bolts or wider heads/washers.

## Assembly access

- Mount the J4 motor in L3, install the four case shims and case screws, then fit the L4 driven fork and rear service cheek. Case slides through the open +X side. Supplier motor and connector-insertion envelopes clear L3.
- J3 horn screws need a compact right-angle driver; a Ø4 mm nose with a 10 mm reach and modeled side approach clears. A long straight driver is not a guaranteed solution here.
- One L4 → J5 rear-case screw at x=17.75, y=-22.5 is blocked from a straight axial approach by the lap. A Ø2 mm straight driver probe overlaps 81.1268 mm³. A modeled Ø4 mm nose with about 8 mm axial reach and low-profile side approach clears, but an actual matching right-angle driver still needs confirmation. The user explicitly preferred the version without the long access groove.
- Preferred reinforced L5 horn screws: a Ø4 mm shaft with **at least 40 mm free reach before a Ø25 mm handle** clears all four paths in nominal CAD. Head Ø4.3 × 1.7 mm clears. This preserves the user's strong, hard-to-screw version.
- Reinforced L5 J6 case screws: Ø4.6 mm shaft × 40 mm reach followed by a Ø25 mm handle clears all four paths in nominal CAD.

## Optional idler hardware and electrical condition

The J4 rear cheek needs one X330 idler, one idler cap and its original retaining hardware per elbow. The supplier STEP explicitly models **one rear retaining screw per elbow** (component 12 with cap 11 and idler 10), therefore two installed rear screws for the bimanual CAD. They are **not included in the standalone XC330-T288-T servo package**. ROBOTIS FPX330-H101 4PCS set, SKU 903-0302-000, includes four idlers, four caps and eight BHS M2.6×6 TAP bolts; one kit covers both elbows with spares. Use the kit's assembly instructions to confirm the retaining assembly; kit quantity alone does not establish how many retaining screws are used per idler, and the reason for the kit's 8:4 screw-to-idler ratio was not independently established.

XC330-T288-T is rated 6.5–12 V (11.1 V recommended). XL330-M288-T is rated 3.7–6 V (5 V recommended). If retained small joints are XL330-M288-T, they must not be powered from a 12 V three-wire daisy chain. Existing separate supply rails and correct common TTL wiring need confirmation before energizing. Geometry does not verify wiring.

Primary sources checked 2026-11-22:

- https://www.robotis.com/shop/item_export_only.php?it_id=902-0171-000 — XC330 package, voltage and optional-idler statement.
- https://en.robotis.com/shop_en/item.php?it_id=903-0302-000 — FPX330-H101 kit contents.
- https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/ — XL330 voltage specification.
- https://robotis.us/products/s3-bolt-phs-m2x10-50-pcs — S3 screw described for AX-series, not an established X330 TAP replacement.

## Remaining physical checks

Confirm exact 2×10 TAP thread compatibility, actual tool fit and recess, printed hole/tolerance fit, cable slack and strain relief, allowable tightening torque and printed load capacity. Full joint motion and whole-bimanual interference are separate audit tasks; this report makes no claim that an arbitrary pose is collision-free.

Machine-readable evidence: `hardware_audit.json` and `l5_hardware_audit.json` in this directory.
