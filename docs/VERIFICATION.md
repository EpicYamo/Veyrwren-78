# Verification record

[Start here](../README.md) · [Build steps](BUILD.md) · [Analysis](../analysis/METHODS.md) · [Bench records](../data/README.md)

## Digital checks

| Check | Result | Limits |
| --- | --- | --- |
| Editable source | Two scenes and 17 view layers, mm units, 12 packed image data blocks, no external libraries | The camera controller returned to pan 0° and tilt +17.5° after the motion check. |
| Printable meshes | 54 closed, connected solids with positive volume, matching normals and two oppositely directed faces at every edge | This checks geometric solids. Printed layer bonding needs separate tests. |
| Common geometry | All 49 fixed and 54 optional-scene parts matched their oriented STL files after reopening the model. Maximum coordinate difference below 0.000009 mm. | Five additional PLA objects are specific to the optional camera. |
| Main assemblies | No volumetric intersections above the screening tolerance in six assemblies and 703 camera poses | Alternative hardware envelopes intentionally occupy common space. Loose wires are not simulated. |
| Sliding interfaces | Nominal 0.22 mm at checked mating surfaces including G10/G11, G10/G12, panel keys, servo cassettes and tube guide | Printing tolerance depends on the actual machine, material and direction. |
| 3MF layout | 12 plates on a 220 × 220 mm bed. Each object matches its STL after translation and rotation around Z. Brims fit. | A custom purge line, clamp or modified bed mask may change usable area. |
| Printer space | Maximum individual bounds by axis are 206.63 × 204.00 × 228.18 mm, from different meshes | The highest deposition command in the reference slices was Z228.2. |
| Presets and slices | 18 print presets checked. PrusaSlicer 2.9.8 produced 54 single-part, 12 standard plate and 8 additional dry slices. | The machine and filament profiles must be chosen locally. The slicer did not run a printer. |
| Structure | 63 main cases, 48 paired sensitivity rows with overlap, 16 resolution checks and a closed-form beam check. The lift input and all six results tables were regenerated and matched byte for byte after line-ending normalization. | [Assumptions](../analysis/METHODS.md) include unmeasured stiffness and joint compliance. No physical load rating. |
| Offline calculator | 87 automated checks per viewport at 320, 390, 760 and 1300 px including 30 mass cases | A mass result does not establish physical fit. |
| Workshop PDF | 36 A4 landscape pages, bookmarks and internal navigation. Dimensions of the 100, 90, 50 and 51.42 mm vector references checked in the file. | Measure the scale bars again on paper. Browser or printer scaling can change the size. |

## What the geometry check covered

The check used the saved Blender scenes and the printed parts' XYZ rotation properties. After rotation, each part was translated to its minimum XYZ corner. Coordinates of corresponding triangle vertices were compared in order. The small residual measures numerical agreement between files. It has no bearing on physical print accuracy.

The fixed-camera checks used the 1800 mAh battery at X141 and X131, the 30.5 mm VTX layout, the 850 mAh battery with forward receiver, and the tall skids at X131. The sixth check used the complete two-servo camera assembly at X146. Together these checks covered 9,154 object pairs, counting a pair once in each assembly in which it appeared.

For the [optional camera](BUILD.md#step-29), the controller moved through 37 pan angles from −45° to +45° and 19 tilt angles from −10° to +35°, both in 2.5° increments. Each pose compared 874 pairs from different rigid groups. The groups were the fixed airframe, pan deck and tilt cradle. Axis-aligned bounds rejected separated pairs. The remaining 9,166 candidates across the full grid were checked by solid intersection. None exceeded 0.00005 mm³. This discrete check cannot rule out contact between samples, cable snags, manufacturing errors or servo overtravel.

[Configuration and camera checks](../data/fit-checks.csv) · [Per-part coordinate differences](../data/mesh-match.csv) · [Skin inspection locations](../analysis/METHODS.md#where-to-inspect-the-skin)

### Sliding, locking and cable paths

[Assembly checks](../data/assembly-checks.csv) cover 28 sampled motions and two stationary cable gauges. No interference above the same volume threshold was detected at the 1,490 samples. The offsets describe motion **away from the seated position**. Reverse that path for installation. Both entry checks start with the runners already 22 mm forward of the final station. The two rail sets gave a minimum nominal gap of 0.22 mm along the slide.

The P13, P20 and P21 checks assume that their tabs are already squeezed. They test the space required for the compressed shape. They cannot predict the force needed to engage it or whether the print springs back. Check with [T00](../print/README.md#step-5) before printing the fuselage. The brace check covers its right-hand socket.

The optional tube was checked through the centre before fitting the wings, then against each wing as it slid into place. Each wiring check used a straight 8.8 × 3.6 mm rectangular gauge from Y22 to Y202.7 on that side, with 0.50 mm minimum modelled clearance. Verify the actual lead, plug and bend at the cassette before bonding. These checks omit adhesive, print distortion, loose leads and installation tools.

## Where to inspect the slice preview

The sampled comparison measured the shortest XY distance from a CAD section boundary to an extruding path centre at selected layers. It excludes the brim. The 0.41 mm flag is a diagnostic screen. It is unrelated to the 0.22 mm design clearance. It cannot determine bead width, whether a bridge sags or whether foam bonds to a web.

Across the 12 standard plates, 393 of 1,185,557 sampled boundary points were more than 0.41 mm from a path centre. See [toolpaths.csv](../data/toolpaths.csv) for each plate and for the separate fast trials. The base T04 sample showed zero flags out of 547,350. T05 had 27 flags out of 423,454. Near the servo opening, check the sharp turns in the sliced path.

| Part | Where to look | Reject the print if |
| --- | --- | --- |
| P11 and PT01 | Internal tray keepers, notably around Z38.7 and Z112.9 in the print orientation | A keeper is missing, thin enough to flex away, or the tray can lift under the closed hatch. |
| W01 and W02 | Web-to-skin junctions, sleeve roofs, wingtip guides and servo opening | A web separates, skin has a slit, the slot is blocked or the wing is twisted differently on each side. |
| W03 and W04 | Bevels, membrane edges, tabs and ribs | A hinge area is discontinuous, the fin is warped or a tab is missing. |
| P05, P06 and A30 | Curved noses, four T heads and narrow bridges | A head cracks, a runner rocks on a flat plate or P21 cannot engage. |
| P03 and G11 | Long bridge over the box section and the optional tube path | A bridge collapses, the section splits or the gauge cannot seat without force. |

Both hatch designs use a tapered ramp at each lower tray retainer. See the [layer continuity check](../print/SUPPORTS.md) for the before and after results. Inspect both ends of each retainer and try the actual tray. The rear locking pin has a separate role.

## What still needs a real test

Start with coupons from the actual spool. Check both print orientations and the chosen bonding process. A representative wing must be evaluated for joint separation, local skin instability, permanent set and twist. Measure equipment fit, weight, lateral and longitudinal balance, servo travel, electrical supply under simultaneous load, RF link, video quality, cooling, motor current, thrust and temperature. Establish safe control settings and operating limits before deciding whether to fly.

## Recheck a download

A builder can inspect [SHA256SUMS](../SHA256SUMS) with a checksum tool. The manifest covers the supplied project files except the manifest itself. It excludes Git metadata and local caches. Text files use LF for hashing. Binary files are hashed byte for byte.

The optional [verification script](../analysis/verify.py) uses the [analysis dependencies](../analysis/requirements.txt). It reads the release, checks the manifest and compares binary STL facets, normals, dimensions, plate layouts, preset count and dry-slice input hashes. It does not launch Blender, a printer or the numerical study.
