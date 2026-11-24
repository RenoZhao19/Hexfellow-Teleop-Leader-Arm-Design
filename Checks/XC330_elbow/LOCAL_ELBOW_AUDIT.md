# Exact-upload elbow audit

No design files were changed. All three uploaded STEP parts are valid single solids. L3 is byte-identical to the earlier dual-cradle candidate; the L4 uploads show zero bidirectional Boolean difference from the earlier flat-lap version, with small CAD re-export integration differences in reported volume.

The unchanged J3, J4 and J5 axes are retained. The supplier XC330-T288-T case fits the dual cradle and passes insertion through its open side. Both stationary connector insertion envelopes clear L3 and the rotating L4 parts. Cable loops and bend radius remain physical routing checks.

Fresh continuous checks on the exact uploads prove nominal L4-to-L3 clearance through J4 -60 to +125 degrees. The conservative guaranteed lower bound is 0.5723 mm for printed parts and 0.5803 mm for the modeled moving fasteners. The minimum observed printed-part gap was 1.0209 mm at -60 degrees. Separate rotationally invariant envelopes exclude the stationary motor case, rear idler cap and retaining screw from L4 motion. Intended horn/idler contacts are excluded.

These certificates depend on the exact screw, shim, washer and nut envelopes in `hardware_interfaces/FINDINGS.md`. They do not certify printed strength, servo continuous torque, arbitrary whole-arm poses, cable motion or physical assembly.

## Items that remain conditional

- The dimensional screw choice at the 3 mm X330 rear-case pads is 2x10 mm TAP; the exact factory-compatible replacement tapping thread has not been established. The supplied 2x8 mm screw reaches only 0.5 mm into the pilot. A generic M2 machine screw must not be substituted by assumption.
- L4/J5 has one hidden screw requiring a compact right-angle driver. L3/J3 also needs a compact right-angle tool. Reinforced L5 accepts a nominal 4 mm shaft with 40 mm free reach before a 25 mm handle.
- Both M3x16 lap bolts need 0.5 mm washers on both sides and a 4 mm high nyloc nut to match the tested stack.
- Each elbow needs the optional X330 rear idler/cap. The CAD includes one retaining screw per elbow; verify the actual kit assembly instructions.
- XC330-T288-T belongs on a 6.5-12 V supply; retained XL330-M288 joints require a 3.7-6 V supply. Separate supply rails are required if these servo families are mixed.
- Print tolerances, actual screw thread, bench tool access, cable routing and low-speed commissioning must be checked before declaring a build ready.

## Evidence

- `uploaded_geometry_comparison.json`: source hashes and geometry comparison.
- `uploaded_motion_certificate.json`: exact-upload continuous printed-part proof.
- `uploaded_moving_hardware_certificate.json`: moving hardware proof.
- `uploaded_motor_interface.json`: supplier case fit, insertion and invariant envelope proof.
- `uploaded_connector_envelopes.json`: connector envelope transforms and clearance.
- `hardware_interfaces/FINDINGS.md`: fastener dimensions, seats and access.
- `elbow_audit_summary.json`: combined machine-readable summary.
