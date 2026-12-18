# Tables and bench records

[Project](../README.md) · [Assembly](../docs/BUILD.md) · [Calculator](../calculator.html) · [Numerical results](../analysis/results/)

All files are UTF-8 CSV with a comma separator and a decimal point. Positions are millimetres. The X datum is the front centre of the fixed lens, 6.07 mm aft of the leading bumper. Positive X is aft. All balance tables use the same datum with either camera.

## Estimates included in the design

| Table | How to use it |
| --- | --- |
| [parts.csv](parts.csv) | Match all 54 printable part IDs to their files, material, oriented bounding boxes, section checks and single-file slice estimates. |
| [plates.csv](plates.csv) | Find the objects on each of the 12 plates, the nominal layer and brim, print height, trial consumption and time. |
| [mesh-match.csv](mesh-match.csv) | Compare each saved Blender print object to its STL. The error is the largest coordinate difference after applying its print orientation. |
| [fit-checks.csv](fit-checks.csv) | Six assembly checks followed by 703 camera poses. Blank fields identify checks for which a value was not recorded or applicable. Read the [check method](../docs/VERIFICATION.md#what-the-geometry-check-covered) before interpreting the counts. |
| [assembly-checks.csv](assembly-checks.csv) | Compare the sampled insertion paths and two wire gauges. Read the [offset and latch assumptions](../docs/VERIFICATION.md#sliding-locking-and-cable-paths) before using these distances. |
| [slicing.csv](slicing.csv) | Compare 74 dry jobs. A suffix of `_fast` uses a 0.28 mm panel layer. A suffix of `_dense` uses 0.67 LW flow. Other LW jobs use 0.52. |
| [support-screen.csv](support-screen.csv) | Read the [layer continuity check](../print/SUPPORTS.md) for support-free slicing, bridge moves and initial contact. |
| [toolpaths.csv](toolpaths.csv) | Check the motion bounds of positive deposition, sampled contour distance and filament excluding skirts and brims for 12 standard plates and two fast trials. |
| [mass-budget.csv](mass-budget.csv) | Audit individual group masses and X moments. The base reference includes a 155 g pack at X141 and 0.62 g/cm³ foam. Apply the pack centre to both stops. |
| [balance.csv](balance.csv) | Review 30 reference configurations. The hardware and mass columns describe each case. The last two columns use assumed maximum lift coefficients of 1.0 and 0.7. |
| [detents.csv](detents.csv) | Select the station, strap slots and predicted CG for each of 11 long and 7 short pack positions. Short-pack examples here use the forward receiver. |
| [neutral-point.csv](neutral-point.csv) | Compare the wing-only vortex-lattice estimates at three resolutions and two centre-section treatments. |
| [clearance.csv](clearance.csv) | Rigid disk clearance at the sampled pitch and roll angles. P05 identifies the low pair. A30 identifies the tall pair. Negative values indicate interference. |
| [propeller-examples.csv](propeller-examples.csv) | Selected APC static examples at stated RPM. The current calculation assumes 10.8 V and 75% efficiency. No RPM is promised for a particular motor. |

### Read the mass columns correctly

The analysis retains a fixed 536.920 g reference for comparison. The updated tray keepers reduce calculated mass by about 0.011 g per installed hatch. Use the balance table for the current CAD mass.

- The geometry model assumes 1.24 g/cm³ for PLA and 0.62 or 0.80 g/cm³ for LW features. CAD mass of the solid A08 envelope is intentionally blank because the slicer creates the spiral skin.
- Filament consumed includes brims and uses 1.24 g/cm³ PLA or 1.20 g/cm³ unexpanded LW feedstock with a trial multiplier. Isolated parts and complete plates use different brims and travel. Do not add both.
- The installed mass is what remains after trimming, plus hardware, adhesive and wiring. Record actual group totals. Do not infer density from the flow setting alone.
- The calculator uses the same positions as the tables. Its load tab selects separate simulation records. Changing a measured mass in the balance tab does not recompute the finite-element model.

## Record a real test

Save a local copy of each template before entering results. Empty cells indicate no measurement. They never mean zero or a passed test.

1. [Inspection log](inspection-log.csv) for filament, wall readings, mass and bonding.
2. [Load log](load-log.csv) for fixture, distributed force, deflection and inspection after unloading.
3. [Power log](power-log.csv) for independently verified motor and propeller data, current, RPM, thermal checks and BEC behaviour.

Record whether displacement is measured relative to the unladen fixture, the sagging assembly or a rigid reference. Include the fixture arrangement and the distribution along the span. See the [bench procedure](../analysis/METHODS.md#a-low-load-comparison-on-the-bench) before starting.
