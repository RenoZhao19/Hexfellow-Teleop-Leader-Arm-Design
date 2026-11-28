# Right arm

This folder contains the right shoulder, arm and hand for the current handed CAD revision. **Mounting fit issues remain; inspect the [current review](../Checks/Handed_revision_review.md) before printing or ordering changed-interface screws.**

| Folder | Contents |
| --- | --- |
| [STEP/](STEP/) | Individual solid CAD parts for this side. |
| [STL/](STL/) | Corresponding meshes, centered and placed on the print bed. Print one of each only after resolving the fit findings. |
| [Assemblies/](Assemblies/) | [Right_leader.step](Assemblies/Right_leader.step), including the shoulder, servos, arm, grip and reference fasteners; separate [released](Assemblies/Grip_released.step) and [squeezed](Assemblies/Grip_squeezed.step) grip endpoints. |

The shared torso, table foot, mast and sleeves remain under [Parts/](../Parts/). Use the [bimanual assembly](../Assemblies/Bimanual_leader.step) to see both arms on the stand.

These printed parts are mirrored from the left reference. The assembly rotates actual motor models into the matching right-side positions, preserving their physical horn and case details. Use these right-side files rather than printing a second copy from the left folder. Encoder directions and zeros still need independent calibration on the physical arm.
