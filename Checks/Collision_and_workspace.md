# XC330 elbow collision and workspace review

The assembled review uses the exact approved L3 dual cradle, L4 fork, L4 service cheek and reinforced L5 STEP masters, XC330-T288-T elbow geometry and revised fastener envelopes. The original axes and 65% kinematic scale are preserved. **Sampled working-task poses are clear in nominal CAD; the full joint-limit workspace is not collision-free.** This review does not establish printed strength, torque capacity or physical fit tolerances.

There are 101 occurrences. [Geometry hashes](XC330_collision/geometry_hashes.json) identify the tested BREPs. The comparison baseline is commit `fb770ca945e4ff2e4382fda366335a68adc9a375`, before these substitutions.

## Bimanual regression

| Test | Poses | Baseline positive poses | Revised positive poses |
|---|---:|---:|---:|
| Working and nominal hanging | 2 | 0 | 0 |
| Five two-hand tasks | 85 | 0 | 0 |
| Staged park to working | 34 | 0 | 0 |
| Direct park to working | 17 | 5 | 5 |
| Original near-working Sobol draws | 128 | 3 | 3 |
| Original full-range Sobol draws | 128 | 2 | 2 |
| Both palms targeting the same point | 1 | 1 | 1 |
| Additional independent near-working draws | 512 | 5 | 5 |
| Additional independent full-range draws | 512 | 16 | 16 |

No formerly clear sampled pose became positive in the combined **1,419-pose** screen. The original 395-pose collision-pair sets match. However, reinforced L5 increases the existing `full_79` forearm/mast overlap from **128.678 to 254.887 mm³**. The additional screen adds four part-pair intersections within three poses that already collided. Exact solid checks confirm both the original collisions and these additions:

| Existing invalid stress pose | Added revised contact | Overlap, mm³ |
|---|---|---:|
| `independent_near_305` | Left grip screws / right reinforced L5 | 6.527 |
| `independent_full_7` | Mast / left L4 service cheek | 172.756 |
| `independent_full_71` | Post pin / right L4 fasteners | 6.776 |
| `independent_full_71` | Post pin / right L4 service cheek | 12.032 |

[395-pose results](XC330_collision/regression_395_new.csv) · [Exact examples](XC330_collision/regression_395_exact_examples.csv) · [Baseline comparison](XC330_collision/regression_comparison.json) · [Additional 1,024 poses](XC330_collision/stress_1024_new.csv) · [Exact stress comparison](XC330_collision/stress_comparison.json) · [Original stress-collision witnesses](XC330_collision/baseline_stress_witnesses.json)

Working angles are `[90,100,90,90,0,0,0]°` left and `[-90,100,-90,90,0,0,0]°` right. The five tasks are forward reach, lowering, widening, approaching the center, and one-handed inward reach. Each task and park stage has 17 joint-space samples. In the sampled staged park, only J3 first turns to +90° left and −90° right, followed by movement to working angles. Those samples are clear; the complete continuous path is not certified. Direct interpolation collides; its clear endpoints do not make it a valid path.

## Adjacent interfaces and assembly

The global screen excludes directly adjacent same-arm interfaces. Separate checks cover:

| Interface | Range or scope | Result |
|---|---|---|
| J3, new L3 against adjacent J2 components | −159.998° to +159.998° | 65 sampled angles, 12 pairs; continuous proof, 64 leaves, zero unproven pairs |
| J4, actual fixed group 3 against moving group 4 | −60° to +125° | Complete composite check: 16 new interval pairs, 6 pairs covered by verified exact-input/invariant certificates; only 2 intended horn/idler bearing contacts excluded. Includes the downstream J5 case and actual F3/F4 hardware. |
| J5, revised elbow against reinforced L5 and adjacent components | −159.998° to +159.998° | 65 sampled angles, 12 pairs; continuous proof, 64 leaves, zero unproven pairs |
| J6, reinforced L5 and wrist adjacency | Entire revolution, including ±49.9997° limits | Seven expanded rotational-cylinder envelopes; zero overlap, 0.01 mm envelope margin |
| Reinforced L5 rigid interfaces | M5 horn, M6 case and F5 hardware | Zero exact intersection |
| M6 insertion into reinforced L5 | Straight approach from +Y, offsets 0–60 mm | Entire swept case box is clear; install wrist afterward |

[J3/J5 certificates](XC330_collision/adjacent_J3_J5.json) · [J4 integrated certificate](XC330_collision/J4_integrated_certificate.json) · [J4 exact-input audit](XC330_elbow/elbow_audit_summary.json) · [J6 envelope proof](XC330_collision/J6_invariant.json) · [L5 fit and insertion](XC330_collision/L5_static_fit.json)

## Method and limits

FCL screens 0.10 mm / 0.18 rad CAD tessellations for bilateral pairs, nonadjacent same-arm pairs, and stationary-frame pairs against arm groups J2 and higher. Rigid, direct-adjacent and J1/frame pairs use separate interface checks. Exact OpenCascade intersections confirm selected original positives and every newly positive stress pair. Working, hanging and the center-path start also receive exact checks over every relevant overlapping bounding box. [Exact nominal results](XC330_collision/exact_nominal_intersections.csv) contain no intersections. Surface-crossing counts alone are not exact-volume counts or proof of intermediate clearance.

Original Sobol seed: 851. Additional independent seed: 106330, with both triggers sampled independently from 0° to 30°. Near-working half-widths are `[15,15,25,20,25,15,20]°`; full-range draws use the supplied Hexfellow URDF limits. Separate release verification covers joint-axis locations and STEP identity.

Local continuous proofs cancel shared upstream motion, use conservative displacement and enclosing-box bounds, and check exact boundary distances for close pairs. J6 cylinders enclose the entire rotating shape, so its proof does not depend on finite angular sampling. These local certificates do not certify arbitrary whole-arm combinations.

## Continuous center-reaching path

**The previously unfinished center-reaching check now passes** for the linear interpolation of the recorded `approach_midline_0` and `approach_midline_16` joint/trigger angles. It covers all **4,089** cross-arm, nonadjacent same-arm, and frame-versus-J2-or-higher pairs in **two certified angular intervals** (three interval evaluations), with **42** boundary-box checks and zero unproven pairs. Ten fresh exact solid-intersection checks establish a nonintersecting start; all other initial pairs have disjoint enclosing boxes. The accepted bound includes a **0.01 mm nominal numerical margin**. This is the certification margin, not the minimum physical clearance of every pair. [Center-path certificate and exact endpoint angles](XC330_collision/center_path_certificate.json)

The method uses conservative OpenCascade `AddOptimal` whole-shape and face bounds, including shape tolerance and an additional 0.00001 mm enlargement. Each enclosing box is projected along 13 directions. Rotational chord-displacement bounds cover every angle between the checked endpoints; common upstream rotations cancel for same-arm pairs. Continuously separated boundaries plus the fresh nonintersecting start exclude both surface crossings and later containment. Tighter trimmed-geometry boxes avoid the previous slow spline-distance calculation. The result pins body hashes, scene grouping, kinematics, and trigger geometry.

The actual integrated J4 check also passes across −60°…125°. Of 24 fixed/moving component pairs, 16 receive new interval checks, six use the matching completed exact-input or invariant certificates, and only the two intended supplier bearing contacts are excluded. The actual F3 case-head/shim solids are checked against their certified dimensions. Its four additional J3 horn heads remain more than 25 mm outside the rotating L4 radial envelope. Seven fresh exact initial intersections are zero. The right elbow has byte-identical relative solids, so the same local result applies. [Integrated J4 certificate](XC330_collision/J4_integrated_certificate.json)

These results certify the specified center-reaching interpolation and local elbow range, **not arbitrary whole-arm combinations or every task path**. Other task/parking results above remain sampled screens. [Validation status](XC330_collision/validation_status.json)

Unpowered physical fitting, screw-thread sourcing, cable loops, calibration, anchoring and load testing remain necessary. Required long plastic-tapping screws must match the motor's factory thread; generic metric M2 screws are not interchangeable. See the hardware and assembly guides before purchasing or powering the prototype.
