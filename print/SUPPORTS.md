# Will it print without supports?

[Print settings](README.md#step-6) · [First three trials](README.md#step-5) · [Per-plate measurements](../data/support-screen.csv) · [Individual files](PARTS.md)

All twelve supplied layouts were sliced with **support material off** in PrusaSlicer 2.9.8. No automatic supports were generated. The parts rely on shaped ramps, short bridges and carefully oriented walls. A physical print on the intended machine is still required.

## Why the fuselage looks tilted

![Fuselage, hatch and fittings in flight orientation](../docs/images/fuselage.png)

The assembly view shows how the parts fit on the aircraft. The STL and 3MF files already have their own print orientation. The service hatch stands on an oblique end cut. Rotating the long axis until it looks vertical can lift one corner or remove the intended contact area.

| File | Part | First section in the solid model | Approximate height | Brim on the supplied plate |
| --- | --- | ---: | ---: | --- |
| T01 | P02 lower body | 153.51 mm² | 228.18 mm | 15 mm, inner and outer |
| T01 | P11 standard hatch | 75.77 mm² | 181.55 mm | 15 mm, inner and outer |
| PT-A | PT01 pan and tilt hatch | 75.77 mm² | 181.55 mm | 15 mm, inner and outer |

These are net CAD sections before the brim. Every STL starts at Z0. On all twelve sliced plates, part paths start at **Z0.20 mm** because the first layer is 0.20 mm thick.

## A five-minute preview before a long print

1. Import the [print presets](Veyrwren-78-PrusaSlicer.ini) with **File → Import → Import Config Bundle**. Use the correct machine and filament profiles. Open the 3MF as separate objects and preserve positions, scale and rotation.
2. Match the plate ID. Check the build volume, first layer, number of perimeters and brim in the [print table](README.md#step-7). Leave spiral vase mode off for the supplied plates.
3. Slice. Select **Preview → Feature type** and lower the upper layer slider until only layer one is visible. Confirm the actual body outlines touch the bed inside the brim. On T01 you should see the base of both parts. If only the brim is visible, stop and reopen the supplied layout.
4. Move up through the layers. Look for extrusions that begin in empty space, unsupported roofs and gaps in the perimeter. Check narrow internal webs and cable passages. Reject a profile that deletes a wall. Avoid automatic supports inside a closed wing.
5. Check that the brim and any purge line clear the bed clips and the parts. Check real vertical clearance to the gantry and wiring at full height. Stop a print if the base lifts, a wall splits or the nozzle catches the part.

## Where to look in Preview

| Plate | Height to inspect | What to look for |
| --- | --- | --- |
| T01 and PT-A | Around 39 and 113 mm | Both pairs of tray keepers should grow from the hatch walls. Test with the actual tray once cool. |
| T01 | Around 205.6 mm | Inspect the short bridge on the tall body and the layers just above it. |
| T02 | Around 25.8 mm | The longest single move tagged as bridge infill was 13.12 mm. Check the roof for sag before fitting hardware. |
| T00 and T03 | Around 9.6 mm | The G11 sample and P03 box spar each have a bridge move of about 6.1 mm. Use the sample to check settings first. |
| T04 and T05 | Entire height | Check every rib junction, the physical CG ridges, spar sockets and servo recess. |
| T06 and T07 | T06 near 205.6 mm, T07 from layer one | Inspect the elevon end and the thin fin membrane. The fins lie flat. |
| T08 and T08B | Around 1.6 mm | Check the small bridges near the four sliding heads. Test P20 and P21 before fitting. |
| PT-B | Around 12 mm | Look for sag beneath the platform. The longest tagged move was 9.55 mm. |

A bridge move is a slicer instruction. Its length can differ from the unsupported span.

## What changed in the hatches

The original dry slices showed four short isolated traces on each hatch, at Z39.08 and Z113.24. Changing layer height and wall settings did not remove them. The current P11 and PT01 taper the underside of each keeper into the wall. The updated full plates showed **zero isolated chains** under the same screening method.

The screen joined consecutive positive-extrusion segments into chains and excluded the brim and custom commands. From layer two onward, a chain needed a point within 0.42 mm of the preceding layer, directly or through a connected group of current-layer chains. This is a coarse test of local connectivity. It does not measure overhang strength, bead width or the actual order in which a group becomes supported. The [CAD boundary comparison](../docs/VERIFICATION.md) is a separate check.

## Choosing a slicer for the Ender 3 V3 SE

The reference used a 220 × 220 × 250 mm volume, Marlin 2 geometry settings, a 0.4 mm nozzle and 1.75 mm filament. The bundled Creality 1.1.0 definitions in the inspected Windows build of [PrusaSlicer 2.9.8](https://www.prusa3d.com/p/prusaslicer/) did not include a dedicated V3 SE. Look in the updated Configuration Wizard first. If the exact machine is absent, use a verified V3 SE profile or configure a custom FFF machine using the [printer documentation](https://www.creality.com/products/creality-ender-3-v3-se). Check homing, levelling, temperatures and retraction for your printer. The project presets contain print settings only. The test runs used no machine start or end sequence.

Cura 4.6.1 predates the [V3 SE profile](https://github.com/Ultimaker/Cura/issues/16795) and cannot import the PrusaSlicer presets. A custom 220 mm bed alone does not reproduce the wall generator, flow, first layer or brim. For a different slicer, rebuild the settings, inspect the paths and repeat T00, G13 and G10. No Cura profile has passed a full validation here.
