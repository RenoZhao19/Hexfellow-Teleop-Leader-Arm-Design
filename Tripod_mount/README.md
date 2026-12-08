# Tripod mount (F05)

A printed adapter that stands the leader's torso ([F01](../Parts/Printable_STL/F01_Arched_torso.stl)) on a camera tripod, in place of the aluminium mast (F03) and the table foot (F02). We used a tripod found in the lab (unknown model) with its pan head removed.

![F05 torso to tripod adapter](Images/F05_Torso_tripod_adapter.png)

## Files

| File | Contents |
| --- | --- |
| [STL/F05_Torso_tripod_adapter.stl](STL/F05_Torso_tripod_adapter.stl) | The adapter, 59 × 56 × 73 mm |
| [STL/Test_pieces/F05_test_tripod_gauge.stl](STL/Test_pieces/F05_test_tripod_gauge.stl) | 3.2 mm slice of the underside: checks the lobe slots and centre hole on your tripod |
| [STL/Test_pieces/F05_test_plug_slice.stl](STL/Test_pieces/F05_test_plug_slice.stl) | 2 mm ring of the plug: checks the fit in the torso socket |
| [CAD_Source/torso_tripod_adapter.py](CAD_Source/torso_tripod_adapter.py) | Parametric source; all dimensions are constants at the top |
| [CAD_Source/make_test_pieces.py](CAD_Source/make_test_pieces.py) | Cuts the two test pieces from the adapter |
| [Images/Tripod_measurements.png](Images/Tripod_measurements.png) | The tripod dimensions the design is based on |

## Fits

- **Torso:** 40.30 mm square plug for the 40.60 mm mast socket (49 mm deep), R2.5 corners and a 1.5 mm lead-in chamfer. It is locked by the torso's upper M6 crossbolt (M6 × 65), 37.0 mm above the torso's bottom face. The lower crossbolt is not used, because the tripod's centre post sits at that height.
- **Tripod, pan head removed:**
  - **Seat:** the adapter rests on the tops of the three lobes. Three 21.8 mm slots, 18 mm deep, fit over the 21 mm lobes at 120°.
  - **Centre hole:** R15.8 above the lobe tops for the ring and the 31 mm post, R21.8 below for the casting, with an R3 fillet between the two.
- **Knob:** sits between two lobes. A Ø5.6 hole 10 mm below the lobe tops passes through a 5 mm wall, with an Ø11 counterbore. Use the tripod's own knob (its shaft must be longer than about 10 mm) or a socket-head screw with the same thread (the shaft measured Ø5 mm). The knob also locks the centre column.

If your tripod is a different model, measure it, change the constants in the script, and print the two test pieces (a few minutes each) before the full part.

## Printing

Print upright with the underside on the bed; no supports are needed. Use 5 walls and at least 40% infill, since the screw side carries the clamping load.

## Assembly

1. Remove the tripod's pan head and its side knob.
2. Seat the adapter on the three lobes, with the slots over the lobes.
3. Put the knob or screw back through the side hole into the hub.
4. Insert the torso with the arms facing away from the knob, so that one tripod leg points forward under the arms.
5. Fit the M6 × 65 crossbolt through the torso and the plug.

## Revision history

- **v2 (2026-12-07):** the first print cracked on the outer face of the screw tab, where it hangs from the flange: tightening the screw bends the tab inward. Changes:
  - **Screw-side wall:** 3 mm thicker. The flange and the tab grew together, with no parting step between them.
  - **Screw wall:** 3 → 5 mm.
  - **Centre hole:** R3 fillet at the inside corner where it steps in.
  - **Footprint:** the base is now 59 mm on that axis and sticks out 3 mm behind the torso. See [Images/Screw_side_revision.png](Images/Screw_side_revision.png).
- **v1 (2026-12-06):** first print.

## Rebuilding

```bash
pip install numpy trimesh manifold3d
cd CAD_Source
python torso_tripod_adapter.py ../STL
python make_test_pieces.py ../STL/Test_pieces
```

Design: Zihe Liu
