# Veyrwren 78

**780 mm flying wing · Analog FPV · 3S 1800 mAh · 0.4 mm nozzle**

Veyrwren is a compact experimental airframe for learning how to build, instrument and modify a printed RC aircraft. Two elevons handle pitch and roll. The same fuselage accepts a protected nose camera or a two-axis camera hatch. The skid pair slides out for replacement.

[Build the fixed camera version](docs/FIXED-CAMERA.md) · [Add pan and tilt](docs/PAN-TILT.md) · [Check support-free printing](print/SUPPORTS.md)

![Veyrwren 78 with the fixed camera, two wingtip fins and low skids](docs/images/field-cover.png)

**Bench prototype.** The geometry and slice paths have been checked digitally. The aircraft has not been printed, load-tested, powered or flown. No safe manoeuvre load, propeller combination or flight envelope has been established.

[Illustrated guide](docs/BUILD.md) · [36-page workshop PDF](docs/Build-Guide.pdf) · [Print files](print/README.md) · [Blender source](model/Veyrwren-78.blend) · [Offline calculator](calculator.html) · [Wing study](analysis/METHODS.md)

## Choose your build

| [Fixed nose camera](docs/FIXED-CAMERA.md) | [Pan and tilt conversion](docs/PAN-TILT.md) |
| --- | --- |
| ![Fixed camera and low skids](docs/images/fixed.png) | ![Two-axis camera hatch](docs/images/pan-tilt.png) |
| Two servos total. Protected sight line at +17.5°. Start here for a first build. | Four servos total. Reuse the Ratel 2. Print PT-B first, then PT-A. Allow another 37.6 g before adding a controller or regulator. |

Use **Code → Download ZIP** on GitHub and extract the whole folder. Open the workshop PDF for the bench and open `calculator.html` in a browser for your own measurements. Keep the original print orientations.

## Start with three small prints

1. Read the [wing assessment](analysis/METHODS.md) and [hardware list](docs/BUILD.md#step-4). The first bench configuration uses a 3S 1800 mAh pack, two SG90 flight servos, a fixed Ratel 2 and the low skid pair. A 2205 around 2400 KV and a two-blade 5×5 are the propulsion reference. Check the exact parts before buying or printing the motor plate.
2. Use the [print settings](print/README.md#step-6). Print [T00 in PLA](print/plates/T00-fit-test.3mf), then the [G13 wall coupon](print/stl/tests/G13-single-wall-gauge.stl) and [G10 root section](print/stl/tests/G10-root-section-gauge.stl) in Hyper LW-PLA. Budget about 12.5 g and 1 h 31 min. Test the lock, wall thickness, sockets and adhesive before the full plates.
3. Inspect the [first layer and bridges](print/SUPPORTS.md). Print [T01 through T07](print/README.md#step-7) once. Add [T08 for 5 inch blades](print/plates/T08-low-skids.3mf) or [T08B for 6 inch clearance](print/plates/T08B-tall-skids.3mf). The individual [STLs](print/PARTS.md) are for substitutions, tests and replacements. There are **34 printed parts** in the baseline aircraft.
4. Follow the [assembly order](docs/BUILD.md#step-13). Fit both printed keys, route the servo leads, and decide on the optional tube before closing the wings. Check a fully cured article in a protected [static fixture](docs/BUILD.md#step-10).
5. Weigh the trimmed parts and hardware. Download the project and open [calculator.html](calculator.html) locally to choose the battery position. Check the physical balance marks with the flight equipment installed. Record the results on [page 32](docs/Build-Guide.pdf#page=32).

The PDF includes clickable contents, hardware templates on page 31 and labelled installation drawings on pages 35–36. The calculator and model work offline. No Blender add-on is required to view the file.

## Design at a glance

| Property | Reference |
| --- | --- |
| Span and gross area | 780 mm · 12.936 dm² |
| Section | Modified MH 45, 1 mm trailing edge, 1.8° tip washout |
| Balance target | X182, 90 mm behind the root leading edge, at the two ridges below W01 |
| 1800 mAh build | 509.4–536.9 g estimated, SG90 pair, 39.4–41.5 g/dm² |
| 850 mAh option | 435.9–463.4 g estimated, 80 g pack, SG90 pair, receiver forward |
| Primary print set | 149.13 g PLA and 88.95–114.59 g LW, about 25 h 52 min with T08 |
| Faster panel option | About 24 h 14 min with 0.28 mm layers on T04 and T05 only |
| Printer | Ender 3 V3 SE, 0.4 mm nozzle, 1.75 mm filament |
| Video | Analog Ratel 2 at +17.5°, VTX holes at 20 or 30.5 mm |
| Flight controls | Two SG90 or measured MG90S servos, Ø1 mm steel pushrods |
| Main structure | P03 box spar, P04 rear key, P16 and P17 splice keys, bonded faces |

The all-up mass estimates use two assumed finished foam densities. Filament figures come from independent slicer trials and include brims. The values are not interchangeable.

## Does it need carbon?

**Carbon remains optional for a bench prototype.** Both printed keys and bonded faces are essential. The 350 mm tube ends 4 mm before each outer panel seam. At 1 g the reference simulation predicts **1.70 mm** of tip displacement with the printed structure. One well-coupled 5 × 3 × 350 mm tube gives **1.61 mm** and adds 6.60 g. The 5 × 4 × 350 mm alternative gives **1.63 mm** and adds 3.71 g.

A compliant, thin-walled build with uniform lift and no wing inertia relief reaches an idealized local skin warning near **1.08 g without a tube**. The nominal assumptions give a much higher warning. That spread is the reason to test the material, bonded faces and a representative wing. These are model sensitivities, not a load rating. At 1 g, a 3 mm bore tube reduces tip displacement by only 0.10 mm. In the adverse case it moves the first local warning outboard of the tube. Neither tube establishes a safe flight margin.

[Read the assumptions and numerical checks](analysis/METHODS.md) · [Review paired sensitivities](analysis/results/combined.csv) · [Check the seven load zones](analysis/results/lift-bands.csv)

## Options on the same airframe

| Choice | Practical difference |
| --- | --- |
| [Low or tall skids](docs/BUILD.md#step-23) | Slide the matched pair aft 22 mm, brace with P20 and lock with P21. Keep the rails dry. Tall skids give clearance for a 6 inch propeller. |
| [2204, 2205 or 2207](docs/BUILD.md#step-21) | Check the case and bolt pattern against P15 or A06. Diameter and pitch choices 5040, 5045, 5050, 6040 and 6045 need their own motor, current and RPM evidence. |
| [Short battery](docs/BUILD.md#step-16) | Substitute A09a and A09b. The forward A10 receiver shelf can help balance. The light short-pack build with pan and tilt exceeds the reference tray travel. |
| [Pan and tilt](docs/BUILD.md#step-26) | Replace the hatch, move the same camera to a two-axis cradle and fit a vented nose blank. Add two SG90s and about 37.64 g before any new controller or regulator. |

<details>
<summary>See the printed wing joints and optional tube</summary>

![Inboard and outer panel joints with the printed keys and optional tube](docs/images/wings.png)

</details>

## Project files

| Location | Use |
| --- | --- |
| [model](model/README.md) | One editable Blender file, fixed and optional camera scenes, 17 view layers |
| [print](print/README.md) | 12 geometry-only 3MF plates, 54 individual STLs, 18 PrusaSlicer print presets |
| [docs](docs/BUILD.md) | Step-by-step assembly, physical scale gauges and troubleshooting |
| [data](data/README.md) | Parts, dry slices, detents, mass, clearance, power and physical test records |
| [analysis](analysis/METHODS.md) | Numerical methods, source and reproducible reference calculations |
| [Verification](docs/VERIFICATION.md) | What passed digitally, where to inspect the prints and what still needs testing |

## Help test the prototype

The most useful contributions are measured wall thickness, trimmed part weights, pictures of the first layer and results from a guarded load fixture. Include the plate ID, filament, slicer settings and a photo of the setup. Keep simulated values separate from measurements. Use the [test records](data/README.md#record-a-real-test) and [contribution guide](CONTRIBUTING.md).

## Sharing and changes

Veyrwren 78 is **source-available for noncommercial use**. You may study, modify and share the covered project free of charge under the [license](LICENSE.md). Include credit, the editable changes and the same terms. Sales of files, derivatives, prints, kits and aircraft require separate permission wherever the relevant rights apply. The project does not claim open-source hardware certification.

[Contributing](CONTRIBUTING.md) · [Third-party references](THIRD_PARTY.md) · [File checksums](SHA256SUMS)
