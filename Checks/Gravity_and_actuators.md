# Static gravity estimates — XC330 elbow revision

The current arm uses **two XM430-W210-T servos at J1/J2, one XC330-T288-T at J4, and five XL330-M288-T servos at J3/J5/J6/J7/J8**. These estimates include the approved dual-cradle L3, the two uploaded L4 parts, and the restored reinforced L5. They replace the previous XM430-elbow mass and torque results.

The intended use is hand-supported angle teleoperation. The following values estimate the torque required to balance gravity without the operator supporting the arm. They do not establish sustained holding capacity, force-feedback capability, printed-part strength, or physical teleoperation performance.

| Joint | Actuator | Reference N·m | Local sampled maximum N·m | Full-range sampled maximum N·m |
|---|---|---:|---:|---:|
| J1 | XM430-W210-T | 0.252 | 0.361 | 0.686 |
| J2 | XM430-W210-T | 0.085 | 0.300 | 0.667 |
| J3 | XL330-M288-T | 0.043 | 0.115 | 0.249 |
| J4 | XC330-T288-T | 0.252 | 0.256 | 0.256 |
| J5 | XL330-M288-T | 0.010 | 0.024 | 0.039 |
| J6 | XL330-M288-T | 0.035 | 0.035 | 0.035 |
| J7 | XL330-M288-T | 0.006 | 0.028 | 0.035 |
| J8 | XL330-M288-T | 0.000 | 0.001 | 0.001 |

Each cell is the larger absolute value from the left and right arm. Maximum values are observed samples, potentially at different postures; they are not continuous bounds. Reference angles J1–J8 are [90, 100, 90, 90, 0, 0, 0, 0]° on the left and [−90, 100, −90, 90, 0, 0, 0, 0]° on the right.

The XC330 elbow's nominal reference demand is approximately **0.252 N·m**, with **0.256 N·m** observed over the broad samples. The smaller motor reduces upstream moving mass, but it does not remove the weight of the forearm and grip that J4 supports. The reinforced L5 adds some downstream gravity demand. Releasing the handle may allow the arm to lower, but friction, controller mode and current settings determine its actual motion; a smooth free fall has not been established.

ROBOTIS specifies XC330-T288-T stall torque of 0.92 N·m at 11.1 V, and distinguishes momentary stall output from continuous performance. This calculation **does not use stall torque as a sustained rating**, and does not infer a thermal margin from it. Holding tests would require the assembled hardware, current limits and temperature measurements. The previous single-pose haptic force-capacity calculation has been removed because force feedback is not the current requirement and its XM430 elbow assumption is obsolete. [XC330-T288-T specifications and performance notes](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/)

## Mass assumptions

Each moving arm is estimated at **394.52 g nominal**, with **326.69–492.63 g** light/heavy scenarios. The stationary J1 case, torso and mast are excluded; the J1 driven horn is included. The new nominal moving-arm estimate is about 53.28 g below the previous release's 447.80 g.

- XM430 J2 retains the 82 g allocation and published reference center-of-mass correction. The old XM430 J4 center is no longer used.
- The XC330 servo is 23 g according to ROBOTIS. The model allocates 1.175 g to its driven horn/screw and 21.825 g to its case. The optional rear idler adds 0.511 g, and its fixed cap/retainer adds 0.612 g, for **24.123 g including those accessories**. The horn/idler/cap allocations are density estimates (polymer 1.10 g/cm³ and steel 7.85 g/cm³), not separately published manufacturer masses. The fixed case group is therefore 22.437 g; the horn and idler move with L4.
- Each unchanged XL330 is 18 g, allocated as 17 g case and 1 g horn. Historical `XC330` identifiers for these other joints refer to shared mechanical geometry; their specified model remains XL330-M288-T.
- Except for the XM430 J2 correction, centers of mass use nominal solid-volume centroids. Internal motor mass distributions and the real hardware can differ. Moving the assumed 23 g XC330 center by 5 mm changes each upstream gravity moment by at most approximately 0.00113 N·m.
- Ordinary printed links use effective densities of 0.52 / 0.85 / 1.24 g/cm³. The grip uses the prior FACTR handle/trigger mass assumptions. Wires and unmodeled fixings add 0 / 21 / 42 g per arm. Actual material, infill, perimeters and harness mass must be weighed before a quantitative dynamic model is used.

[Item-level mass and center assumptions](Gravity_part_masses.csv) · [XM430 specifications](https://emanual.robotis.com/docs/en/dxl/x/xm430-w210/) · [XL330 specifications](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/)

## Calculation and limits

The model sums each downstream center-of-mass moment about each shaft, using g = 9.80665 m/s². It cross-checks all eight joint torques against a finite difference of gravitational potential at the reference pose; the maximum error is below 10⁻⁶ N·m for each arm.

For each arm, 4,096 scrambled Sobol local configurations and 16,384 broad configurations are evaluated. Local half-widths J1–J7 are [15, 15, 25, 20, 25, 15, 20]°, clipped to follower limits; J8 is sampled over its allowed trigger range. The broad samples vary all eight joints independently within the specified limits. Gravity sampling does **not** filter collisions, and therefore does not define an allowable workspace. This calculation excludes acceleration, friction, gear efficiency, motor heating, cable forces and operator contact.

[Detailed samples and extremizing postures](Gravity_estimates.csv) · [Collision review](Collision_and_workspace.md) · [Electrical and hardware requirements](../Design/Hardware_buying_guide.md)
