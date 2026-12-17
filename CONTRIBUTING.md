# Contribute to Veyrwren 78

Use the current [Blender source](model/Veyrwren-78.blend) and [part IDs](print/PARTS.md). The repository keeps one active design. History belongs in version control. Avoid adding old product folders, zipped duplicates or Blender recovery files.

## Report a fit, print or test result

- State the part IDs, side, plate, printer, nozzle, slicer version, layer height, filament, temperatures, flow and the direction in which you measured.
- Include a photo with a scale or a screenshot of the failing layer, expected and observed dimensions, and the smallest repeatable example.
- Separate simulation output from bench observations and flights. For a structural result, include the article mass, actual walls, print orientation, joint treatment, support geometry, load distribution and residual displacement.
- Remove private local paths, serial numbers and personal data. The [workshop logs](data/README.md#record-a-real-test) give a starting format.

## Change the design

1. Explain the purpose and name the affected interfaces. Keep the main file in mm, the fixed lens datum at X0 and left/right as seen by the pilot.
2. Apply common edits in both scenes. Keep hardware references separate from printable solids. Check the relevant assembly, travel limits, fit coupons and both sides. Review mesh orientation, connectedness, intersections and clearance.
3. Export the changed STLs in manufacturing orientation. Update the 3MF, part list, masses, measurements, profile assumptions, illustrations and guide together. Slice all affected choices and inspect the actual paths, including brims and internal webs.
4. For structural changes update [analysis geometry](analysis/assembly.json), centre of gravity, assumed weight and supporting cases. Run both numerical studies in a scratch directory. Report the uncertainty and any new failure modes. Never present a simulated number as a test result.
5. Check offline operation, relative links and file checksums. Keep the project in English. Do not include machine G-code, user profiles, personal file paths, paid assets or unlicensed third-party CAD.

Contribute only work you have permission to share under the [project license](LICENSE.md). Describe changes and give appropriate attribution. Sales and other commercial uses require separate permission.
