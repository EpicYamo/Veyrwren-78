# Print Veyrwren 78

[Project](../README.md) · [Illustrated assembly](../docs/BUILD.md) · [Individual STL index](PARTS.md) · [Plate manifest](../data/plates.csv) · [Slicer trial records](../data/slicing.csv)

**Do the fit tests first.** The supplied plates are geometry. Select the machine, calibrated filament and matching print preset yourself. Check the toolpath before starting the printer. The project does not contain machine commands.

## Contents

[Test pieces](#step-5) · [Settings](#step-6) · [Print order](#step-7) · [Plate map](#step-8) · [Options](#options)

## Check the slicer first

[Read the layer preview guide](SUPPORTS.md) before printing. It covers the angled hatch, physical bed contact and bridge locations. The supplied profiles target PrusaSlicer 2.9.8. Cura 4.6.1 settings have not been validated. Select an exact machine profile separately.

## First three files

1. [T00 fit plate](plates/T00-fit-test.3mf) in PLA.
2. [G13 wall gauge](stl/tests/G13-single-wall-gauge.stl) in Hyper LW-PLA.
3. [G10 root gauge](stl/tests/G10-root-section-gauge.stl) in Hyper LW-PLA.

[Download the 18 print presets](Veyrwren-78-PrusaSlicer.ini) · [PrusaSlicer import documentation](https://help.prusa3d.com/article/how-to-import-and-export-custom-profiles-in-prusaslicer_382766)

<a id="step-5"></a>

## 05  Run three inexpensive tests

First print T00 in PLA. Then print G13 and G10 individually in Hyper LW-PLA. Together they use about 12.5 g and 1 h 31 min at the lighter trial flow.

<p><a href="../docs/images/gauge.png"><img src="../docs/images/gauge.png" alt="G14 receiver, G15 head and P21 pin" width="47%"></a> <a href="../docs/images/samples.png"><img src="../docs/images/samples.png" alt="G13 wall, G10 root and two PLA test keys" width="47%"></a></p>

*G14 receiver, G15 head and P21 pin* · *G13 wall, G10 root and two PLA test keys*

**T00 • Check the removable skids**  
Use a 0.20 mm layer and a 6 mm outer brim. Slide G15 into the right channel in G14. Push P21 fork first from right to left. Try P20 in G16. The tabs must spring back without whitening. Keep P20 and P21 as spares.

**G13 • Measure foaming**  
Print at 0.20 mm with no brim. Let it cool. Measure four straight wall centres away from seams and corners. Aim for 0.455 mm. Reject walls outside 0.40–0.50 mm. Adjust one setting at a time and repeat.

**G10 • Check the root fit**  
Use the same test profile. Slide the PLA G11 and G12 into their matching openings. Check the bridge over G11. The design has 0.22 mm per side, or 0.44 mm across. If using carbon, run the actual tube through the samples.

**Before the full panels**  
Try G10 at the intended panel layer height, speed and temperature as well. Look for continuous skin-to-web joins. Test a small bonded joint. Clean only stray strings and first-layer lips. Do not scale the entire wing to correct a tight fit.

> **Check before continuing**  
> If a lock cracks, a socket splits or a web detaches, correct the print process and repeat the coupon before continuing.

[Back to contents](#contents)

<a id="step-6"></a>

## 06  Set up the slicer

Ender 3 V3 SE • 220 × 220 × 250 mm • 0.4 mm nozzle • 1.75 mm filament • PrusaSlicer 2.9.8 dry runs.

| Trial setting | Standard PLA | Creality Hyper LW-PLA |
| --- | --- | --- |
| Line / perimeters | 0.45 mm / 2 | 0.46 mm / 1 |
| Infill / bottom / top | 100% / 4 / 4 | 0% / 3 / 3 |
| Nozzle / bed | 210 / 55 °C | 245 / 55 °C |
| External wall / retraction | 45 mm/s / 0.7 mm | 40 mm/s / 0 mm |
| First layer / wall engine | 0.20 mm / Arachne | 0.20 mm / Arachne |
| Supports / spiral | Off / off | Off / off except A08 |

**Import the profiles**  
Use File > Import > Import Config Bundle and select Veyrwren-78-PrusaSlicer.ini. Match the plate ID in Print Settings. The 18 presets contain print settings only. Choose your own machine and filament profiles. Set temperature, multiplier and retraction there.

**Preserve the geometry**  
Keep 100% scale and the supplied orientation. Open 3MF as geometry with separate objects. Keep the placement. Avoid auto-arrange and automatic rotation. Check the brim, bed clips, purge line and complete travel. Slice locally.

**Understand the hollow panels**  
W01, W02 and W03 contain their own skins and webs. Use regular layers and one perimeter. W04 prints flat. PLA at 100% fills the thin solids modeled in CAD. The modeled cavities stay open.

**Match the real spool**  
The two LW trials use extrusion multipliers 0.52 and 0.67. Neither guarantees a particular density. Follow the spool and hotend limits. Check cooling, stringing and layer bond. Keep the foam flow stable. Weigh finished parts without brims.

> **Check before continuing**  
> The temperatures and flows are trial inputs. Use settings allowed for your exact hardware and material. No machine G-code is supplied.

[Ender 3 V3 SE](https://www.creality.com/products/creality-ender-3-v3-se) · [Arachne wall generator](https://help.prusa3d.com/article/arachne-perimeter-generator_352769) · [Hyper Lightweight PLA](https://store.creality.com/products/hyper-lightweight-pla-3d-printing-filament-1kg) · [Printing lightweight PLA](https://help.prusa3d.com/article/lw-pla_304914)

[Back to contents](#contents)

<a id="step-7"></a>

## 07  Print seven shared plates and one skid pair

Layer and brim are in mm. Times are hours, minutes and seconds. The two estimates change only LW flow. T00 and the optional camera are separate.

| Plate | Parts | Layer | Brim | Low flow | High flow | Time |
| --- | --- | --- | --- | --- | --- | --- |
| [T01](plates/T01-fuselage.3mf) | P02 P11 | 0.24 | 15 | 60.21 g | 60.21 g | 4:36:04 |
| [T02](plates/T02-mounts.3mf) | P01 P14 P12 P15 P18L P18R P07 P08 P19L P19R P10a P10b | 0.20 | 7 | 41.25 g | 41.25 g | 3:35:47 |
| [T03](plates/T03-joiners.3mf) | P03 P04 P20 P21 P09 P16L P16R P17L P17R P13 | 0.20 | 3 | 30.92 g | 30.92 g | 2:33:03 |
| [T04](plates/T04-inboard.3mf) | W01R W01L | 0.24 | 5 | 43.36 g | 55.86 g | 6:26:52 |
| [T05](plates/T05-outboard.3mf) | W02R W02L | 0.24 | 6 | 31.21 g | 40.21 g | 4:48:12 |
| [T06](plates/T06-elevons.3mf) | W03R W03L | 0.24 | 14 | 8.01 g | 10.31 g | 1:27:30 |
| [T07](plates/T07-fins.3mf) | W04R W04L | 0.20 | 0 | 6.37 g | 8.21 g | 1:02:21 |
| [T08](plates/T08-low-skids.3mf) | P05 P06 | 0.20 | 3 | 16.75 g | 16.75 g | 1:22:29 |
| [T08B](plates/T08B-tall-skids.3mf) | A30L A30R | 0.20 | 3 | 19.79 g | 19.79 g | 1:36:05 |

**Standard set**  
T01–T03 and T08 consume 149.13 g PLA. T04–T07 use about 88.95–114.59 g LW. The total for the low skids is 238.08–263.72 g and 25 h 52 min. T08B adds 3.04 g and about 14 minutes.

**Faster panels**  
Change T04 and T05 only to the 0.28 mm presets. Allow 24 h 14 min and 235.87–260.87 g with T08. Return to 0.24 mm if coupons, bond quality, web continuity or the CG ridges deteriorate.

**Save material**  
If you only have enough LW for one set, verify the coupons and remaining spool mass first. Weigh each job. Reserve extra filament for purging, tuning and reprints. Dry-run estimates include brims and exclude warm-up and changeovers.

> **Check before continuing**  
> T01 uses a 15 mm inner and outer brim. Other listed brims are outside only. Leave the T04 panels diagonal. Do not print both skid plates for one aircraft.

[Back to contents](#contents)

<a id="step-8"></a>

## 08  Read the build plates

The outlines are convex top projections of the actual 3MF objects. Each square is the 220 mm bed. Brims are omitted. Plate positions are already set.

![Plate placement and layer heights](plate-index.svg)

**Check the tall parts**  
P02 reaches about 228.18 mm. Keep the first layer flat. W01 rests on the panel seam and W02 on the inboard face. W03 stands on end. Watch for lifting, wobble and nozzle strikes. T07 and both skid sets lie flat.

**Review the thin edges**  
Inspect the P11 and PT01 internal tray clips around print heights 39 and 113 mm. Their tapered tips can round off. Also inspect the P03 bridge, fin tabs, skid noses and elevon bevels. Reject a loose tray or missing latch.

**Optional spiral elevons**  
Only A08L and A08R use spiral vase mode. Slice each alone at 0.20 mm with a 15 mm brim, one perimeter, no infill, three bottom layers and no top. Seal the open end lightly. Recheck stiffness and balance. The baseline uses ribbed W03.

> **Check before continuing**  
> Use the supplied plate files. Match the material and profile before slicing. The outlines help identify parts and are not full-size templates.

[Back to contents](#contents)

## Options

| If you change | Use these instead | Remove or skip |
| --- | --- | --- |
| Rectangular motor bolt pattern | [A06](stl/options/A06-rectangular-pattern-firewall.stl) | P15 |
| 850 mAh pack | [A09a](stl/options/A09a-short-battery-front-stop.stl) + [A09b](stl/options/A09b-short-battery-rear-stop.stl) + [A10](stl/options/A10-forward-receiver-shelf.stl) | P10a and P10b. A10 is the optional forward receiver shelf. |
| Tall landing gear | [A30L](stl/options/A30L-tall-skid-left.stl) + [A30R](stl/options/A30R-tall-skid-right.stl) | P05 and P06. Keep P20 and P21. |
| Spiral trial | [A08L](stl/options/A08L-spiral-elevon-envelope-left.stl) + [A08R](stl/options/A08R-spiral-elevon-envelope-right.stl) | W03L and W03R. Print each alone. |

For the [optional camera conversion](../docs/BUILD.md#step-26) use [PT-B](plates/PT-B-mechanism.3mf) then [PT-A](plates/PT-A-hatch.3mf). PT01 replaces P11. If you keep the complete T01 plate, set P11 aside as a spare.

## After printing

Deburr the first-layer edge only where needed. Inspect every printed web, bridge and attachment tab. Match pairs by side. Record the trimmed mass for the [balance calculator](../calculator.html). Continue to the [wing study](../analysis/METHODS.md) and [assembly steps](../docs/BUILD.md#step-13).
