# Stand and shoulder assembly

Use the matching [left](../Left_arm/STEP/) and [right](../Right_arm/STEP/) parts. Each shoulder has a fixed drum, a rotating faceplate and a saddle carrying J2. **Configure the servos in [DYNAMIXEL Wizard](../README.md#set-up-the-servos-before-assembly) before mounting them**, then disconnect power for assembly.

![Shoulder assembly](../Images/Shoulder_cartridge.png)

## Prepare the stand

1. Cut a **40 × 40 × 2 mm square aluminum tube to 453 mm** and deburr both ends. Use the [mast STEP](../Parts/Metal/F03_Square_mast_40x40x2_L453.step) to orient it.
2. Drill centered **Ø6.6 mm cross-holes** through both walls at the positions below, measured from the lower cut end.
3. Install an aluminum **Ø10 outside × Ø6.6 bore × 36 mm long sleeve** inside the tube at each hole. The sleeve spans the two inner walls so tightening the bolt does not crush the tube. Use an alignment pin to hold each sleeve while fitting the printed foot or torso.
4. Bolt the foot to the bench using four M6 bolts on **100 × 102 mm centers**, with washers and nuts. Select bolt length for the bench thickness; see the [hardware guide](Hardware_buying_guide.md).
5. Seat the tube in the foot, slide the torso onto the top, and install the four crossbolts. Use a washer under each head and nut. Confirm the sleeves bear on both walls and all nuts have full thread engagement.

| Distance from tube bottom | Cross-hole direction in the assembled stand | Bolt |
| ---: | --- | --- |
| 18 mm | Fore–aft, lower foot | M6 × 75 |
| 56 mm | Left–right, upper foot | M6 × 65 |
| 419 mm | Left–right, lower torso collar | M6 × 65 |
| 442 mm | Left–right, upper torso collar | M6 × 65 |

The torso’s shoulder mounting faces are 130 mm apart. Orient the shoulder shaft line forward of the post as shown in the [full assembly](../Assemblies/Bimanual_leader.step).

![Mast sleeves](../Images/Mast_sleeves.png)

## Install the fixed drum and J1 motor

1. Heat-set **four short M4 RX-M4Sx4.0 inserts** into the torso’s outward-facing pockets on each side. Let them cool flush and square. These are blind pockets: no inner hole or nut is needed.
2. Place the **empty drum** against the torso, open mouth facing the arm. Align its four mounting holes and cable opening. Drive four **M4×14 button-head screws** through the open mouth into the torso inserts. Do this before installing the motor.
3. Fit J1’s **HN12-N101 horn**, factory thrust washer and **WB M2.5×6 center retainer**, following the motor’s alignment marks. Slide the motor into the drum from the open arm side with its horn facing outward.
4. Secure the J1 case through the drum wall with four **M2.5×7 socket-cap screws**. Connect the cables through the side windows and leave the moving loop clear of the rim.

## Fit the faceplate and J2 saddle

1. Put **three plain M3 nuts** in the faceplate’s torso-facing hex pockets. Use 5.5 mm across-flats × 2.4 mm-high nuts; fork locknuts are too tall. Keep these nuts seated while handling the plate.
2. Place the faceplate on the J1 horn, with its locating boss facing outward. Attach it using **four M2×6 socket-cap screws**. Check that the center retainer clears the plate and that the plate turns without touching the fixed drum.
3. Mount J2 in the **detached saddle** using **four M2.5×7 pan-head screws**. Their access is covered after the saddle is installed. Fit J2’s factory drive horn and **HN12-I101 rear idler**.
4. Seat the saddle on the faceplate boss and install **three M3×10 socket-cap screws** through its access channels into the captive nuts. Start all three before tightening.
5. Support the assembly and gently turn J1 by hand. The drum and J1 case stay fixed; the faceplate and J2 saddle turn together. Check the cables and rim clearance, then continue with the [arm assembly](Arm_interfaces.md).

Use the exact head styles and insert sizes in the [hardware list](Hardware_buying_guide.md), and check screw projection through the actual prints before tightening. For servicing, support the arm and remove the three saddle screws first; catch the loose captive nuts when removing the faceplate.
