# Design references

The FACTR 2 Nero demonstration inspired the bimanual layout. Hexfellow’s URDF supplies the scaled joint geometry. The external shoulder drums and torso are this project’s design; the grips adapt the published FACTR parts.

- [FACTR 2 and Nero demonstration](https://jasonjzliu.com/factr2/)
- [FACTR 2 NEXT](https://github.com/philiphan0109/factr2_next)
- [Hexfellow MAVER X4 / GP80 URDF](https://github.com/ZiWang1105/hexfellow-deploy-106/blob/9ba8ea5f0aa7115a9d2f9b905c8a456904f92dd9/robot_resources/urdf/maver_x4_gp80.urdf)
- [FACTR Hardware and original grip design](https://github.com/JasonJZLiu/FACTR_Hardware/tree/081c832e6f3837c0f7d7a20e183d06699cf75262)
- [Included FACTR Apache 2.0 license](Licenses/FACTR_Apache-2.0.txt)

## Motors and setup

The current build uses **XM430-W210-T at J1/J2** and **XC330-T288-T at every joint from J3 through J8** on both arms.

- [XM430-W210: specifications, assembly and drawings](https://emanual.robotis.com/docs/en/dxl/x/xm430-w210/)
- [XC330-T288-T: specifications, assembly and drawings](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/)
- [DYNAMIXEL Wizard 2.0](https://emanual.robotis.com/docs/en/software/dynamixel/dynamixel_wizard2/)
- [XM430 supplier CAD](https://www.robotis.com/service/download.php?no=158)
- [XC330 supplier CAD](https://www.robotis.com/service/download.php?no=1987)

Use the project’s [servo ID and baud-rate settings](../README.md#set-up-the-servos-before-assembly) and [hardware guide](Hardware_buying_guide.md).
