# Grip assembly

Each hand has a fixed palm and a finger trigger connected to a **XC330-T288-T at J8**. Its encoder measures squeeze angle for the Hexfellow GP80 gripper. The modeled trigger travel is 0° open to 30° closed; calibrate the two physical endpoints in the teleop software.

![Illustration of released and squeezed grip travel](../Images/Grip_travel.png)

Use the handed STEP files below for the current geometry; the image illustrates the trigger travel.

| Per hand | Quantity | Hardware |
| --- | ---: | --- |
| Handed palm and trigger | 1 each | Use the matching left/right STEP and STL files |
| J8 motor | 1 | XC330-T288-T, stock horn and factory center screw |
| J7 horn to palm | 4 | 2 × 6 mm plastic tapping screws; head ≤Ø3.8 × 1.7 mm |
| J8 case to palm | 4 | 2 × 10 mm plastic tapping screws; head ≤Ø3.7 × 1.8 mm |
| Trigger to J8 horn | 4 | 2 × 6 mm plastic tapping screws; head ≤Ø3.7 × 1.7 mm |
| J7-to-J8 lead | 1 | Compatible three-pin TTL cable on the shared motor supply |

1. Configure J8 in DYNAMIXEL Wizard before installation: **left ID 8, right ID 18, 1 Mbps**.
2. Fit the stock horns and their center screws. Mount the palm to J7, then mount J8 inside it while the case screws remain accessible.
3. Attach the trigger to J8’s horn. Leave a cable loop that allows wrist and trigger motion, and move the trigger gently between its stops with torque disabled.
4. Record the open/closed encoder values for each hand. Set the squeeze direction independently for the two arms.

Use the ROBOTIS-compatible tapping thread, not an M2 machine screw. Confirm actual screw projection and fit before tightening; the long tapping-screw source still needs qualification. See the [hardware guide](Hardware_buying_guide.md).

[Left grip: released](../Left_arm/Assemblies/Grip_released.step) · [squeezed](../Left_arm/Assemblies/Grip_squeezed.step) · [Right grip: released](../Right_arm/Assemblies/Grip_released.step) · [squeezed](../Right_arm/Assemblies/Grip_squeezed.step)

The palm and trigger are adapted from [FACTR Hardware](https://github.com/JasonJZLiu/FACTR_Hardware/tree/081c832e6f3837c0f7d7a20e183d06699cf75262), by Jason Jingzhou Liu, Yulong Li, Kenneth Shaw, Tony Tao, Ruslan Salakhutdinov and Deepak Pathak. The adaptation adds the J7 mount and handed trigger geometry. The [Apache 2.0 license](Licenses/FACTR_Apache-2.0.txt) is included.
