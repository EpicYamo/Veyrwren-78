# Build the fixed camera version

[Project](../README.md) · [Print plan](../print/README.md) · [Full build sequence](BUILD.md#step-13) · [Pan and tilt conversion](PAN-TILT.md)

![Fixed camera, standard service hatch and low skids](images/fixed.png)

Use this version for the first bench assembly. The fixed Ratel 2 sits between the nose cheeks. The two wing servos provide all flight controls. You can change the camera arrangement later by swapping the hatch.

## What to print

1. Complete the [three fit tests](../print/README.md#step-5). Check the root key engagement and foam wall before spending a full plate of LW material.
2. Print [T01](../print/plates/T01-fuselage.3mf) in PLA with the 0.24 mm T01 preset and 15 mm inner and outer brim. Keep both P02 and P11. Follow the [layer preview check](../print/SUPPORTS.md).
3. Print [T02](../print/plates/T02-mounts.3mf) and [T03](../print/plates/T03-joiners.3mf). Identify P01 by its open fork and P07 by the two sets of VTX holes. Retain P12 and P13 for the hatch.
4. Follow the [plate order](../print/README.md#step-7) for T04 through T07. Choose T08 with 5 inch blades or T08B for the 6 inch envelope. Leave PT-A and PT-B out.

## Fit and inspect

<p><img src="images/camera.png" width="48%" alt="Camera enters the fork from the front"> <img src="images/guard.png" width="48%" alt="Side view of the guard ahead of the lens"></p>

- Remove the propeller and disconnect the battery. Measure the camera body, lens and screw depth. The fork is 19.44 mm wide for the nominal 19 mm body.
- Dry-fit P01 against P02. Pass the cable aft and slide the camera in from the front. Set +17.5° using the upper guide. Install the two short M2 side screws. Stop if either screw bottoms out before the camera is secure.
- Check that the bumper leads the front lens rim. The design gives 4.39 mm at the reference angle. The guard cannot exclude small objects.
- Fit the measured VTX on P07 and follow the [analog wiring and cooling check](BUILD.md#step-15). Keep both air passages clear. Attach the correct antenna before applying power.
- Check all four corners of the live image on your goggles. Move the hatch and leads. The image must stay stable and the lens must clear the guard.
- Engage the P11 front tongue, lower the rear and fit P13. Confirm all four keepers restrain the tray and no wire crosses a closing edge.

## Balance with the equipment fitted

With an assumed 155 g pack and two SG90s, the light-foam reference starts at detent 7, the denser one at detent 5. Count from the front. Use [actual masses](../calculator.html) and [balance on the two raised ridges](BUILD.md#step-11). The ridges are 90 mm behind the root leading edge.

Follow the [structural assessment](../analysis/METHODS.md) and [inspection record](BUILD.md#step-32) before any flight decision. No powered or flight test has been completed.
