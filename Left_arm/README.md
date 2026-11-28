# Left arm

This folder contains the left shoulder, arm and hand for the current handed CAD revision. **Mounting fit issues remain; inspect the [current review](../Checks/Handed_revision_review.md) before printing or ordering changed-interface screws.**

| Folder | Contents |
| --- | --- |
| [STEP/](STEP/) | Individual solid CAD parts for this side. |
| [STL/](STL/) | Corresponding meshes, centered and placed on the print bed. Print one of each only after resolving the fit findings. |
| [Assemblies/](Assemblies/) | [Left_leader.step](Assemblies/Left_leader.step), including the shoulder, servos, arm, grip and reference fasteners; separate [released](Assemblies/Grip_released.step) and [squeezed](Assemblies/Grip_squeezed.step) grip endpoints. |

The shared torso, table foot, mast and sleeves remain under [Parts/](../Parts/). Use the [bimanual assembly](../Assemblies/Bimanual_leader.step) to see both arms on the stand.

The STEP files preserve the uploaded left geometry. They are the reference for creating the matching right prints. Their assembly translations are recorded in [inputs.json](../CAD_Source/handed/inputs.json); do not assume every part uses the same standalone origin.
