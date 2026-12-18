# Inspect or edit the model

[Open the Blender source](Veyrwren-78.blend) · [Back to the aircraft](../README.md) · [Orientation and printing](../print/README.md)

## Navigate

Open the file in Blender 5.2 LTS. The scene selector and view layer selector are in the top bar. Hover over the 3D Viewport and press **Home** to frame visible parts. Use the navigation gizmo for side, top and underside views. The textured Solid view uses the packed paint maps. Print files carry geometry only.

One Blender scene unit represents 1 mm. The fixed camera lens plane defines X0. X increases aft, Y to the aircraft's right, and Z upward. The effective root leading edge is X92. The midline is Y0. A leading minus sign on Y means the left wing. This datum stays fixed when the camera moves.

| Fixed-camera layer | Visible configuration |
| --- | --- |
| 01 | Light-foam 1800 mAh example, battery at X141 |
| 02 | Dense-foam 1800 mAh example, battery at X131 |
| 03 | Access to the lower equipment bay |
| 04 and 05 | Analog VTX alternatives, 20 mm and 30.5 mm hole spacing |
| 06 | 850 mAh example with forward receiver, battery at X98.5 |
| 07 | Printed structure, splice keys and optional tube |
| 08 | Large motor and 6 inch propeller volume |
| 09 | Fit-test references |
| 10 | The 34 printed parts of the low-skid primary airframe |
| 11 and 12 | Tall skid installation and 6 inch clearance |

Objects with a **Part ID** include material, function, reference mass, centroid and, for printed solids, the orientation used during export. H and J objects represent hardware. The propeller sweep, optional tube and alternative arrangements may overlap when enabled together. Use the supplied layers to view coherent configurations.

## Aim the optional camera

1. Choose the second scene. Layer 01 shows the complete aircraft, 02 the isolated mechanism, 03 the hatch, 04 the nose blank and 05 the five printed parts.
2. Select **PT | Aim controls** in the Outliner. Under **Object Properties > Custom Properties**, set **Pan** and **Tilt** in degrees. Positive pan looks right and positive tilt looks up.
3. For the stored forward view set Pan to 0 and Tilt to 17.5. The modeled motion spans ±45° in pan and −10° to +35° in tilt. Actual servo limits need to be set and tested with smaller travel first.

The two mechanisms are linked by Blender drivers. No external geometry files, Python add-on, radio or controller are required for inspection.

## If you edit

Use the part IDs as the stable interface between the editable model, printed parts and guide. The two scenes are independent copies. Apply common geometry edits to both, then check both configurations. Update the mass and centroid metadata after editing. These values are stored snapshots.

For a replacement, use the [oriented STL index](../print/PARTS.md). If the geometry changes, restore the manufacturing orientation before export and compare the resulting dimensions in millimetres. Do not apply scene scaling twice. Recheck the mating parts, tube passage, CG ridges and the calibration pieces. A change to the root, outer panel, spar, body or keys also requires updating the [analysis transforms](../analysis/assembly.json) and rerunning the analysis.
