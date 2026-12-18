# Veyrwren 78 build guide

[Project overview](../README.md) · [Print files](../print/README.md) · [PDF for the workshop](Build-Guide.pdf) · [Wing analysis](../analysis/METHODS.md)

The following steps use the pilot’s left and right. A top view with the nose pointing down puts the right wing on the left of the image. Click a picture to inspect it at full resolution. Numbering follows the PDF.

## Contents

**Prepare**  
[03 Choose the first build](#step-3) · [04 Gather the hardware](#step-4) · [05 Run three inexpensive tests](#step-5) · [06 Set up the slicer](#step-6) · [07 Print seven shared plates and one skid pair](#step-7) · [08 Read the build plates](#step-8)

**Check the wing and balance**  
[09 Decide on the optional tube](#step-9) · [10 Compare both wings on the bench](#step-10) · [11 Find the two physical balance marks](#step-11) · [12 Select a battery detent](#step-12)

**Build the aircraft**  
[13 Dry-fit the fuselage in order](#step-13) · [14 Protect the Ratel 2 in the nose](#step-14) · [15 Route video, power and cooling air](#step-15) · [16 Fit the pack and close the hatch](#step-16) · [17 Bond the roots and outer panels](#step-17) · [18 Seat each servo cassette](#step-18) · [19 Hinge the two elevons](#step-19) · [20 Install the vertical tip fins](#step-20)

**Fit power and skids**  
[21 Match the firewall to the motor](#step-21) · [22 Check the electrical load separately](#step-22) · [23 Choose a matched skid pair](#step-23) · [24 Slide aft, lock and release](#step-24) · [25 Allow for pitch and soft ground](#step-25)

**Optional camera**  
[26 Convert the hatch to pan and tilt](#step-26) · [27 Assemble the two-axis mount](#step-27) · [28 Prepare a future head tracker](#step-28) · [29 Check sight lines and rebalance](#step-29)

**Workshop references**  
[30 Inspect the editable model](#step-30) · [31 Full-size fit gauges](#step-31) · [32 Record the physical checks](#step-32) · [33 Airfoil and planform data](#step-33) · [34 Troubleshoot before assembly](#step-34) · [35 Fuselage assembly key](#step-35) · [36 Analog installation key](#step-36)

<a id="step-3"></a>

## 03  Choose the first build

Start with the protected nose camera, two flight servos and a 3S 1800 mAh pack. The other parts are alternatives.

<p><a href="images/fixed.png"><img src="images/fixed.png" alt="Fixed camera, low skids and two elevons" width="47%"></a> <a href="images/pan-tilt.png"><img src="images/pan-tilt.png" alt="Optional pan and tilt using two more SG90 servos" width="47%"></a></p>

*Fixed camera, low skids and two elevons* · *Optional pan and tilt using two more SG90 servos*

**Keep the first build small**  
Use T01 to T07 once, then T08 for the low skids. This gives 26 PLA and 8 Hyper LW-PLA parts. Use the complete 3MF plates or the matching STLs. Printing both duplicates the parts.

**Check the motor before T02**  
A 2205 around 2400 KV and a two-blade 5×5 are the design reference. Match the real bolt circle to the full-size gauge. If the holes form a rectangle, substitute A06 for P15. Verify electrical compatibility separately.

**Choose the landing gear**  
For a 5 inch propeller use P05 and P06. For a 6 inch propeller replace T08 with T08B. Both need P20 and P21 from T03. Keep the spares from the fit plate.

**Defer the optional equipment**  
Fit the short pack only after checking balance. Reserve PT-A and PT-B for a later camera conversion. No carbon tube is required to assemble the bench prototype. Decide on reinforcement before bonding the wings.

> **Check before continuing**  
> Prototype only. Print the test parts first. No physical strength, propulsion, cooling or flight tests have been performed.

[Back to contents](#contents)

<a id="step-4"></a>

## 04  Gather the hardware

Measure the actual components, including plug bodies, cooling fins and cable bends. Reference shapes in Blender are not printable electronics.

| Item | Qty | Example size or function | What to verify |
| --- | --- | --- | --- |
| Battery | 1 | 3S 1800 mAh, 155 g, 105 × 35 × 25 mm | Width, cell condition and cable exit |
| Motor and ESC | 1 each | 2205 and 3S ESC with suitable BEC | Current, cooling, screw length, 3S rating |
| Propeller | 1 | 5×5, two blades, pusher installation | Rotation, shaft, nut and RPM limit |
| Flight servos | 2 | SG90 or measured MG90S, plus arms | Ears, spline, plug and extension leads |
| FPV | 1 set | Ratel 2, analog VTX and matched antenna | Two short M2 screws, board holes and power |
| Radio link | 1 set | RC receiver and compatible transmitter | Elevon mix, range and throttle failsafe |
| Linkage | 2 | Ø1 mm steel wire, allow 80–90 mm each | Z bends, free travel and play |
| Consumables | 1 set | Adhesive, hinge tape, straps, mounting screws | No sharp buckle above the battery |
| Optional tube | 0 or 1 | Ø5 × 350 mm, bore 3 or 4 mm | Straightness, mass, actual OD and bond |

**Tools**  
Use calipers, a 0.1 g scale, a square, a flat alignment board, a deburring tool, wire cutters, Z-bend pliers and two equal padded CG supports. Keep small fasteners in labelled trays.

**Bonding and retention**  
Choose an adhesive compatible with both actual prints. Test a joint on scraps, allow the specified cure and inspect the failure mode. A dry friction fit cannot carry the wing loads. Use two independent battery straps.

**Mass allowance**  
The model includes 8 g adhesive, 4 g tape and straps, 8 g wiring, 3 g antennas and 3 g fasteners. Replace each allowance with what you install. Add the mass of any adapter, controller or regulator.

> **Check before continuing**  
> Use the hardware maker’s screw depth and voltage limits. Check clearance with the propeller removed and the battery disconnected.

[Back to contents](#contents)

<a id="step-5"></a>

## 05  Run three inexpensive tests

First print T00 in PLA. Then print G13 and G10 individually in Hyper LW-PLA. Together they use about 12.5 g and 1 h 31 min at the lighter trial flow.

<p><a href="images/gauge.png"><img src="images/gauge.png" alt="G14 receiver, G15 head and P21 pin" width="47%"></a> <a href="images/samples.png"><img src="images/samples.png" alt="G13 wall, G10 root and two PLA test keys" width="47%"></a></p>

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
| [T01](../print/plates/T01-fuselage.3mf) | P02 P11 | 0.24 | 15 | 60.21 g | 60.21 g | 4:36:04 |
| [T02](../print/plates/T02-mounts.3mf) | P01 P14 P12 P15 P18L P18R P07 P08 P19L P19R P10a P10b | 0.20 | 7 | 41.25 g | 41.25 g | 3:35:47 |
| [T03](../print/plates/T03-joiners.3mf) | P03 P04 P20 P21 P09 P16L P16R P17L P17R P13 | 0.20 | 3 | 30.92 g | 30.92 g | 2:33:03 |
| [T04](../print/plates/T04-inboard.3mf) | W01R W01L | 0.24 | 5 | 43.36 g | 55.86 g | 6:26:52 |
| [T05](../print/plates/T05-outboard.3mf) | W02R W02L | 0.24 | 6 | 31.21 g | 40.21 g | 4:48:12 |
| [T06](../print/plates/T06-elevons.3mf) | W03R W03L | 0.24 | 14 | 8.01 g | 10.31 g | 1:27:30 |
| [T07](../print/plates/T07-fins.3mf) | W04R W04L | 0.20 | 0 | 6.37 g | 8.21 g | 1:02:21 |
| [T08](../print/plates/T08-low-skids.3mf) | P05 P06 | 0.20 | 3 | 16.75 g | 16.75 g | 1:22:29 |
| [T08B](../print/plates/T08B-tall-skids.3mf) | A30L A30R | 0.20 | 3 | 19.79 g | 19.79 g | 1:36:05 |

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

![Plate placement and layer heights](../print/plate-index.svg)

**Check the tall parts**  
P02 reaches about 228.18 mm. Keep the first layer flat. W01 rests on the panel seam and W02 on the inboard face. W03 stands on end. Watch for lifting, wobble and nozzle strikes. T07 and both skid sets lie flat.

**Review the thin edges**  
Inspect the P11 and PT01 internal tray clips around print heights 39 and 113 mm. Their tapered tips can round off. Also inspect the P03 bridge, fin tabs, skid noses and elevon bevels. Reject a loose tray or missing latch.

**Optional spiral elevons**  
Only A08L and A08R use spiral vase mode. Slice each alone at 0.20 mm with a 15 mm brim, one perimeter, no infill, three bottom layers and no top. Seal the open end lightly. Recheck stiffness and balance. The baseline uses ribbed W03.

> **Check before continuing**  
> Use the supplied plate files. Match the material and profile before slicing. The outlines help identify parts and are not full-size templates.

[Back to contents](#contents)

<a id="step-9"></a>

## 09  Decide on the optional tube

Every build needs P03 and P04. The optional tube is one continuous Ø5 × 350 mm piece. Dimensions below give outside × inside diameter.

<p><a href="images/root-cells.png"><img src="images/root-cells.png" alt="W01 revised root and the two printed key sockets" width="94%"></a></p>

*W01 revised root and the two printed key sockets*

| Design | Added | AUW | 1 g tip | Compliant lift* | Combined adverse* |
| --- | --- | --- | --- | --- | --- |
| Printed | 0 g | 536.92 g | 1.704 mm | 1.99 g | 1.08 g |
| 5 × 3 mm | 6.60 g | 543.52 g | 1.605 mm | 2.30 g | 1.20 g |
| 5 × 4 mm | 3.71 g | 540.63 g | 1.632 mm | 2.20 g | 1.21 g |

**Start with the printed structure**  
The no-tube reference has a calculated 1.70 mm tip displacement at 1 g. The 3 mm bore produces the smallest displacement. A 4 mm bore saves 2.89 g. Keep the channel open until you have decided.

**Check the joints first**  
In the keys-only calculation, the root and seam faces contribute no stiffness. The no-tube tip displacement rises to 4.68 mm. A loose 5 × 3 tube gives 1.73 mm in the otherwise nominal assembly. A dry sliding fit gets no reinforcement credit.

**Read the warning correctly**  
The screen compares skin strain to an ideal flat plate. Thin, compliant walls and uniform lift without local mass relief give the last column. The nominal no-tube warning is about 5.04 g. Neither result establishes a permitted manoeuvre or failure load.

The two right-hand columns show first local skin warnings under two assumptions, in multiples of gravity. Read the [model limits and tube comparison](../analysis/METHODS.md).

> **Check before continuing**  
> One tube stops 4 mm before the outer seam. It cannot compensate for weak adhesive, missing walls or a poor seam. Test a representative wing before flight.

[Foamed PLA tensile modulus example](https://colorfabb.com/media/datasheets/tds/colorfabb/TDS_E_ColorFabb_LW-PLA.pdf) · [Printed PLA properties](https://prusament.com/wp-content/uploads/2022/10/PLA_Prusament_TDS_2021_10_EN.pdf) · [Pultruded carbon reference](https://media.easycomposites.co.uk/datasheets/EC-TDS-Carbon-Fibre-Pultrusions.pdf) · [Axially compressed plates](https://engineeringlibrary.org/reference/analysis-of-plates-axial-compression-air-force-stress-manual)

[Back to contents](#contents)

<a id="step-10"></a>

## 10  Compare both wings on the bench

Use a fully cured, representative test article, with the propeller and battery removed. Secure the centre in a protected fixture. Keep clear of the load path.

| Band from centre (mm) | 30–80 | 80–130 | 130–179 | 179–230 | 230–280 | 280–335 | 335–389 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Force centre Y (mm) | 55.1 | 104.9 | 154.3 | 204.2 | 254.6 | 306.4 | 357.6 |
| One side at 1 g (gf) | 45.1 | 44.6 | 42.4 | 41.9 | 37.6 | 35.3 | 21.7 |

**Record the starting shape**  
Measure both tips. Check the root, P03 and P04 sockets and the Y179 seam. Look for wrinkles near Y31, Y113 and Y224 on both upper skins. Measure Y from the centreline. Use broad padded supports near the fuselage sides. [Locate the three inspection areas](../analysis/METHODS.md#where-to-inspect-the-skin).

**Spread the load**  
Apply upward force to the fixed wing through conforming pads on both sides. Use a small fraction of each listed value. Increase in equal proportions only after unloading and inspecting. Keep pressure off the fins, cassettes, balance ridges and elevons. Avoid point loads.

**Use the right comparison**  
The seven bands add up to 268.46 gf per side at the reference 1 g. They describe a distribution, not a proof target. In an upright rig, the change from unloaded sag under this full force would be about 2.53 mm in the ideal model. Fixture compliance changes the reading.

**Know when to stop**  
Stop at a crease, noise, whitening, bond opening, permanent set, uneven response or a sudden change in stiffness. Do not reload a damaged part. A successful low-load check only supports further testing.

Download the [seven force bands](../analysis/results/lift-bands.csv) or view [all load cases](../analysis/results/cases.csv).

> **Check before continuing**  
> The model covers symmetric static bending. It omits torsion, impact, flutter, hot joints, fatigue and actual layer strength. No safe flight load is established.

[Back to contents](#contents)

<a id="step-11"></a>

## 11  Find the two physical balance marks

The body axes start at the fixed camera lens. X increases aft, Y toward the right wing and Z upward. Left and right always follow the pilot.

<p><a href="images/top.png"><img src="images/top.png" alt="Plan view. With the nose down the right wing appears on the left." width="31%"></a> <a href="images/balance.png"><img src="images/balance.png" alt="Two underside marks on the same X182 line" width="31%"></a> <a href="images/ridge.png"><img src="images/ridge.png" alt="Printed ridge, shown close up" width="31%"></a></p>

*Plan view. With the nose down the right wing appears on the left.* · *Two underside marks on the same X182 line* · *Printed ridge, shown close up*

**Locate X182**  
The root leading edge beside the fuselage is X92. Measure 90 mm aft parallel to the centreline. Do not follow the swept leading edge. Two raised ridges sit underneath at Y ±53 mm. Each is 10.8 mm long and 0.62 mm high with a 0.84 mm crest.

**Check in flight configuration**  
With power disconnected, secure all equipment, the flight pack and both covers. Account for the propeller mass at its installed position. Rest the ridges on equal soft supports. If the tail drops, move the pack forward. If the nose drops, move it aft. Check lateral balance too.

**Understand the estimate**  
The wing-only vortex-lattice results put the neutral point near X192.2, with X191.9–192.5 across the meshes. The X182 target gives about 6.0% of mean aerodynamic chord ahead of that point. Fuselage, fins, propwash, trim and flexibility can change the result.

> **Check before continuing**  
> X182 is an initial test reference. A drawn mark on the skin is cosmetic. The two underside ridges are part of the actual W01 meshes.

[MH 45 section and coordinates](https://www.mh-aerotools.de/airfoils/mh45koo.htm) · [Flying-wing design notes](https://www.mh-aerotools.de/airfoils/flywing1.htm)

[Back to contents](#contents)

<a id="step-12"></a>

## 12  Select a battery detent

Fixed camera and low skids. Capacity in mAh, effective LW density in g/cm³, positions in mm. The short-pack cases include the forward receiver shelf.

| 3S | Servo | LW density | AUW | g/dm² | Detent | Battery X | CG X | Vs km/h |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1800 | SG90 | 0.80 | 536.9 g | 41.5 | 5 / 11 | 131.0 | 182.21 | 29.3–35.1 |
| 1800 | SG90 | 0.62 | 509.4 g | 39.4 | 7 / 11 | 141.0 | 182.07 | 28.6–34.2 |
| 1800 | MG90S | 0.80 | 545.7 g | 42.2 | 4 / 11 | 126.0 | 181.73 | 29.6–35.4 |
| 1800 | MG90S | 0.62 | 518.2 g | 40.1 | 6 / 11 | 136.0 | 181.57 | 28.8–34.5 |
| 850 | SG90 | 0.80 | 463.4 g | 35.8 | 3 / 7 | 98.5 | 182.15 | 27.3–32.6 |
| 850 | SG90 | 0.62 | 435.9 g | 33.7 | 7 / 7 | 118.5 | 182.16 | 26.4–31.6 |
| 850 | MG90S | 0.80 | 472.2 g | 36.5 | 2 / 7 | 93.5 | 182.38 | 27.5–32.9 |
| 850 | MG90S | 0.62 | 444.7 g | 34.4 | 6 / 7 | 113.5 | 182.40 | 26.7–31.9 |

**Reference mass**  
CAD predicts 143.65 g of PLA and 94.83–122.37 g of LW at the two densities. The installed SG90 equipment and pack total 244.90 g, plus 26 g of consumables. Slicer usage includes brims and uses a different material model.

**Make the calculation yours**  
The centre of gravity is the sum of mass times X divided by total mass. Both stops move with the pack. One step shifts the long-pack CG by about 1.5 mm. Use the offline calculator with actual masses and measure again after closing the hatch.

**Speed is uncertain**  
The estimate uses 1.225 kg/m³ air, gross area 0.12936 m² and an assumed maximum lift coefficient of 0.70–1.00. Actual stall behaviour is unknown. The slower number is not a safe speed.

[All pack positions and strap slots](../data/detents.csv) · [Offline calculator](../calculator.html) · [Mass budget](../data/mass-budget.csv)

> **Check before continuing**  
> Use the detent as a starting position. At either end of travel you have little adjustment in one direction. Do not fly with an unresolved balance error.

[Lift equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/lift-equation/) · [Hyper Lightweight PLA](https://store.creality.com/products/hyper-lightweight-pla-3d-printing-filament-1kg)

[Back to contents](#contents)

<a id="step-13"></a>

## 13  Dry-fit the fuselage in order

Lay out the nose, lower hull, two printed keys, accessory trays, skids, covers and motor end. Fit the removable parts before bonding anything.

<p><a href="images/fuselage.png"><img src="images/fuselage.png" alt="Exploded assembly with the hatch, battery, P02 hull, nose, skids and tail" width="47%"></a> <a href="images/inside.png"><img src="images/inside.png" alt="Fit the lower electronics before the battery rail" width="47%"></a></p>

*Exploded assembly with the hatch, battery, P02 hull, nose, skids and tail* · *Fit the lower electronics before the battery rail*

**01   Nose and hull**  
Fit the fixed camera or blank in P01 first. If using the forward receiver, trial-fit A10 now. Slide the P02 side guides and lower tongue into P01. Keep the camera wire clear. Mark the bonding faces and remove the electronics before adhesive work.

**02   Main structure**  
Centre P03 and P04 so the protrusion matches on both sides. Try both W01 panels. Check the four T slots with the skid pair. Remove the skids for bonding. The rails, P20 and P21 remain dry.

**03   Lower electronics**  
Install P07 and P08 with the actual plugs and screws. Route both servo extensions. Check clearances and airflow before seating P09. Keep the pack stops, tray and service hatch removable.

**04   Tail and closure**  
Assemble the motor plate outside P14. Feed the power wires forward. Dry-fit the cone and plate before bonding. Align the P12 rear cover with P11 and P13. Check access and the wire path first.

> **Check before continuing**  
> Use a thin continuous bond on permanent mating faces. Keep glue out of the air path, tube bore, cable holes and removable interfaces. Let it cure fully.

[Back to contents](#contents)

<a id="step-14"></a>

## 14  Protect the Ratel 2 in the nose

The lower bumper and side cheeks print with P01. The lens datum stays at X0. The leading edge of the guard is at X−6.07 mm.

<p><a href="images/camera.png"><img src="images/camera.png" alt="Slide the body in from the front and align the side screws" width="47%"></a> <a href="images/guard.png"><img src="images/guard.png" alt="The lower bumper leads the lens rim" width="47%"></a></p>

*Slide the body in from the front and align the side screws* · *The lower bumper leads the lens rim*

**Fit the camera**  
Pass the cable aft. Slide the 19 × 19 mm body in from the front through the 19.44 mm fork. Align it against the upper guide at 17.5° up. Use two short M2 side screws in the 2.44 mm clearance holes. Verify thread depth before tightening.

**Check the image**  
Leave the Ø14 mm barrel clear. The closest modeled corner is 90.7° from the optical axis, outside the nominal 82.5° half-field. Verify all four corners on the actual goggles. Lens choice, focus and crop can change the result.

**Understand the guard**  
The bumper projects 4.39 mm beyond the front rim of the lens. In the rigid, level-roll model it reaches the ground at about 35.5° nose-down with low skids and 42.2° with tall ones. Camera clearance there is about 13.7 and 13.0 mm respectively.

> **Check before continuing**  
> The front opening still admits stones, grass and branches. Inspect the fork and camera screws after a nose strike. A hard impact can defeat the guard.

[Caddx Ratel 2](https://en.caddxfpv.com.cn/support/ratel-2.html) · [Ratel 2 camera documentation](https://wiki.caddxfpv.com/en/Analog-Series/Single/Ratel2)

[Back to contents](#contents)

<a id="step-15"></a>

## 15  Route video, power and cooling air

Video path     Ratel 2  →  optional analog OSD  →  analog VTX with matching antenna  →  analog goggles.

<p><a href="images/inside.png"><img src="images/inside.png" alt="Nose at left. The electronics sit below the battery tray." width="47%"></a> <a href="images/esc.png"><img src="images/esc.png" alt="Dual-pattern P07 tray and P08 bridge" width="47%"></a></p>

*Nose at left. The electronics sit below the battery tray.* · *Dual-pattern P07 tray and P08 bridge*

**P07 • Choose one hole pattern**  
Use 20 × 20 mm M2 or 30.5 × 30.5 mm M3 mounting centres. Example boards are 26 and 38 mm square. Fit countersunk screws from below. Check that unused supports clear solder joints and the screw heads clear the hull.

**P08 • Check ESC and receiver**  
The ESC reference is 38 × 19 × 9 mm. The receiver is 23 × 18 × 7 mm. Allow space for the heat sink and cable exits. Secure the VTX antenna lead at the side opening. Route the receiver antenna through P12 and keep both clear of the propeller.

**Keep the duct open**  
Look from the nose inlets toward the rear shoulder vents and P12 openings. Keep cables flat and leave space over the VTX. Check supply voltages, common signal reference, video quality and temperature under controlled bench conditions.

**Protect the PLA**  
Standard PLA can soften near 60 °C. Check the firewall, VTX mount, ESC bridge and battery compartment after a thermal test. Reject softening, warping or loose screws. Check the exact filament specification.

> **Check before continuing**  
> Connect the correct antenna before powering the VTX. Provide airflow during stationary checks. The enclosure has no verified thermal rating.

[Standard PLA and heat](https://help.prusa3d.com/article/pla_2062) · [Caddx Ratel 2](https://en.caddxfpv.com.cn/support/ratel-2.html)

[Back to contents](#contents)

<a id="step-16"></a>

## 16  Fit the pack and close the hatch

Count from the nose. Set both stops to the same number. The long pack has 11 positions from X111 to X161, spaced 5 mm apart.

<p><a href="images/rail.png"><img src="images/rail.png" alt="Stops and two flexible straps on P09" width="47%"></a> <a href="images/battery.png"><img src="images/battery.png" alt="Tray seated over the lower electronics" width="47%"></a></p>

*Stops and two flexible straps on P09* · *Tray seated over the lower electronics*

**1800 mAh • Primary pack**  
Seat P10a ahead and P10b behind the 105 × 35 × 25 mm pack. The tray is 35.44 mm wide internally. For position 5 the stop pins are at X76.28 and X185.72 with straps at X98 and X150. For position 7 use X86.28 and X195.72, straps X124 and X176.

**850 mAh • Short option**  
Replace both P10 stops with A09a and A09b, feet inward. Use the middle seven rear pairs. Example pack 60 × 30 × 25 mm and 80 g. Move the receiver to X38 on A10 for the examples. At position 3 the battery centre is X98.5 and straps are X98 and X124.

**Install the tray**  
Thread two thin buckle-free straps, 10 mm wide for the long pack or 8 mm for the short one. The example material is 0.7 mm thick. Seat the P09 notches on P02. Check that the pack cannot shift or touch sharp edges.

**Lock and release**  
Slide the P11 tongue forward into P01. Lower the rear, align P12 and insert P13 from the right until the fork opens. To remove, pinch the tip, pull the pin, lift the rear about 18 mm and slide the hatch 4.5 mm aft. Then lift free.

[All pack positions and strap slots](../data/detents.csv) · [Offline calculator](../calculator.html) · [Mass budget](../data/mass-budget.csv)

> **Check before continuing**  
> Check the tray retainers, connector, leads and pack condition. Never force the hatch over a swollen or damaged pack. Verify both strap positions in the detent table.

[Model battery care](https://amablog.modelaircraft.org/blog/battery-care-and-safety/)

[Back to contents](#contents)

<a id="step-17"></a>

## 17  Bond the roots and outer panels

Keep a flat reference board, equal supports and a straightedge ready. Preserve the designed washout. Match the two sides before the adhesive sets.

<p><a href="images/wings.png"><img src="images/wings.png" alt="The dark tube is optional. Both printed root keys are required." width="47%"></a> <a href="images/joint.png"><img src="images/joint.png" alt="Match the front and rear outer keys at the panel seam" width="47%"></a></p>

*The dark tube is optional. Both printed root keys are required.* · *Match the front and rear outer keys at the panel seam*

**01   Centre the two keys**  
The P03 box at X178 is 204 × 7.8 × 10.6 mm, with 0.90 mm side walls and 1.20 mm caps. Centre P04 at X232. Dry-fit the root faces to P02. Confirm equal engagement. Never omit either key.

**02   Decide on reinforcement**  
The optional 5 mm tube runs through 5.44 mm guides. Centre one 350 mm piece with 175 mm on each side. Verify the dry passage before any glue. A useful bond requires actual transfer at the guides and inboard sleeve. Test the tube, adhesive, clearance and cure on sacrificial pieces.

**03   Wire before closing**  
Pull a draw thread through the root corridor and the opening at X211.1–220.9. Draw the servo lead through before joining W02. Protect each plug. Do not cut through the partitions to enlarge the passage.

**04   Join at Y179**  
Centre the P16 front key at X200 and the P17 rear key at X232. Confirm the skins meet without a step. Bond the sleeves and mating faces continuously. Hold each side in the same alignment through the full adhesive cure.

> **Check before continuing**  
> Insufficient face contact changes the load path. Reject adhesive gaps, damaged sockets and split layer lines. The tube does not bridge the outer joint.

[Back to contents](#contents)

<a id="step-18"></a>

## 18  Seat each servo cassette

Fit the flight servo on its side in P18. The perimeter sits close to the airfoil. The centre must rise slightly to clear the case.

<p><a href="images/pod.png"><img src="images/pod.png" alt="Servo installed from below" width="31%"></a> <a href="images/gap.png"><img src="images/gap.png" alt="The rim rests on two internal shelves" width="31%"></a> <a href="images/cassette.png"><img src="images/cassette.png" alt="Seated rim and raised centre" width="31%"></a></p>

*Servo installed from below* · *The rim rests on two internal shelves* · *Seated rim and raised centre*

**Measure before fitting**  
The reference case is 23 × 12.2 × 29 mm. The mounting ear spacing is 27.6 mm with 1.7 mm pilot holes. Compare both actual servos and their output shafts with the gauge. Copies sold under the same model name vary.

**Centre and mount**  
With the propeller removed, use the radio to centre both servos. Disconnect power. Fit each servo from the underside of its cassette. Route the lead through the forward slot. Attach the neutral arm and retain the servo by its ears without splitting the pilots.

**Seat from above**  
Lower the cassette onto the two shelves in W02 and secure it. Keep the arm slot open. The side and shelf allowance is 0.22 mm. The ideal edge height difference is 0.04–0.06 mm. A lifted edge suggests a trapped cable, burr or incomplete seating.

**Why the top rises**  
The inset lets the servo sit 2.2 mm lower. The curved central fairing still reaches 2.65 mm above the local wing surface. It provides space over the 12.2 mm case. Do not sand it through to make the top flush.

> **Check before continuing**  
> Check the cassette by its rim, not its crown. No rocking, trapped lead, loose screw or binding is acceptable.

[SG90 Analog](https://towerpro.com.tw/product/sg90-analog/) · [MG90S](https://towerpro.com.tw/product/mg90s-3/)

[Back to contents](#contents)

<a id="step-19"></a>

## 19  Hinge the two elevons

Each elevon controls both pitch and roll. No rudder servo is needed. Keep the battery disconnected while bending and fitting the wire.

<p><a href="images/link.png"><img src="images/link.png" alt="Double Z linkage from servo arm to moving control horn" width="47%"></a> <a href="images/cassette.png"><img src="images/cassette.png" alt="Keep the output slot and the upper hinge line clear" width="47%"></a></p>

*Double Z linkage from servo arm to moving control horn* · *Keep the output slot and the upper hinge line clear*

**Form the hinge**  
Place W03 with the 27° bevel underneath. Leave about 0.7 mm along the upper gap. Apply a continuous strip of suitable hinge tape across the top. Confirm it bonds to the real foam print and the surface can move both ways.

**Set the horns**  
Put each P19 hole directly above the hinge at Y ±233.2 mm. Bond the horn to the moving surface only. The reference hole is Ø1.48 mm. Keep adhesive out of the hinge and linkage.

**Bend the pushrods**  
Use Ø1 mm steel wire. The reference arm radius is 12.04 mm. Start at 51.42 mm between bend axes with the servo hole 2.2 mm lower. The unfolded example uses about 72.6 mm of wire. Leave extra and form the final Z bends in place.

**Test the mix**  
Start with the trailing edges aligned to the airfoil. Pulling back should raise both. Right roll should raise the aircraft’s right elevon and lower its left. Check combined commands with reduced travel and the propeller removed.

> **Check before continuing**  
> The ±24° digital sweep left about 0.61 mm to fixed surfaces and 0.21 mm at the linkage. These are geometry checks. Establish travel and trim separately.

[Back to contents](#contents)

<a id="step-20"></a>

## 20  Install the vertical tip fins

W04 is a fixed vertical stabilizer at the wingtip. The “78” is artwork. The thin membrane, ribs and attachment tabs print as geometry.

<p><a href="images/fin.png"><img src="images/fin.png" alt="Smooth outside and ribbed inside. Print the smooth side down." width="47%"></a> <a href="images/underside.png"><img src="images/underside.png" alt="One fixed vertical stabilizer at each wingtip" width="47%"></a></p>

*Smooth outside and ribbed inside. Print the smooth side down.* · *One fixed vertical stabilizer at each wingtip*

**Why this area**  
The fixed fins help the aircraft turn into a sideslip and damp yaw. This wing has no long tail boom. The estimated yaw lever about the CG is only 134 mm. Each exposed fin contributes about 54.85 cm². Together they represent 8.48% of gross wing area.

**Resist trimming the tips**  
The free height is about 81.8 mm. Cutting 20 mm from the top would reduce the estimated area-times-arm measure by about 19%. This is a geometric comparison. Directional stability and the best fin size still need flight validation.

**Print flat on T07**  
Place the broad smooth outer face down with tabs and ribs facing up. Each part occupies roughly 140 × 96.5 × 5.2 mm. The membrane is 0.68 mm thin. Check the 26 layers at 0.20 mm for continuous spans, both tabs and a flat base.

**Install on the correct side**  
Align both tabs with their paired guide webs. Move about 4.65 mm inboard and 1.91 mm forward together. Avoid pinching the trailing edge. Bond the mating areas and check both fins are square and aligned.

> **Check before continuing**  
> Do not rely on friction alone. Inspect the fin roots after transport and after any wingtip strike.

[Back to contents](#contents)

<a id="step-21"></a>

## 21  Match the firewall to the motor

The reference is a 2205, 2400 KV motor on 3S. The 2204 and 2207 designations describe the stator. Check the actual case, shaft and mounting holes.

<p><a href="images/motor.png"><img src="images/motor.png" alt="P14 tail cone, one selected firewall and motor" width="47%"></a> <a href="images/side-low.png"><img src="images/side-low.png" alt="Low skid installation viewed from the side" width="47%"></a></p>

*P14 tail cone, one selected firewall and motor* · *Low skid installation viewed from the side*

**P15 • Cross pattern**  
Measure between opposite M3 holes through the shaft centre. One axis is 16 mm and the slotted axis accepts 16–19 mm. Compare the motor with the full-size pattern on page 31.

**A06 • Rectangular pattern**  
For adjacent distances of 16 × 16 through 16 × 19 mm use A06 in place of P15. The openings are 3.44 mm wide. Do not combine the two patterns on one plate.

**Assemble outside the cone**  
The local plate thickness is 3.2 mm. Use hardware that engages the motor without reaching the windings. Feed leads through P14, check the bell turns freely by hand with power disconnected, then secure the aligned tail. Keep the wires away from moving parts.

**Check the real swept volume**  
The large reference motor is Ø30 × 21 mm. With a 152.4 mm disk and forward limit at X315.9, modeled clearance is 6.48 mm to fixed bodywork and 14.14 mm to the wing. Measure the actual hub, nut, cable loops and flex allowance.

> **Check before continuing**  
> Keep the propeller off for setup. Verify pusher orientation, rotation, retention and all equipment ratings before any guarded power test.

[Propeller RPM limits](https://www.apcprop.com/technical-information/rpm-limits/) · [Propeller safety](https://www.apcprop.com/technical-information/safety-concerns/)

[Back to contents](#contents)

<a id="step-22"></a>

## 22  Check the electrical load separately

Illustrative APC two-blade E-series static predictions at specified RPM. No motor was measured. Propeller labels alone do not predict current.

| Two blades | RPM | Static gf | Shaft W | Estimated A | Thrust / weight |
| --- | --- | --- | --- | --- | --- |
| 5040 | — | — | — | — | No matched curve |
| 5045 | 20,000 | 701.5 | 164.6 | 20.3 | 1.31 |
| 5050 | 18,000 | 392.6 | 78.4 | 9.7 | 0.73 |
| 5050 | 20,000 | 485.4 | 107.1 | 13.2 | 0.90 |
| 5050 | 22,000 | 588.4 | 142.2 | 17.6 | 1.10 |
| 6040 | 20,000 | 904.0 | 184.1 | 22.7 | 1.68 |
| 6045 | 20,000 | 1392.5 | 341.0 | 42.1 | 2.59 |

**Read the assumptions**  
Current is shaft watts divided by 10.8 V and by an assumed 0.75 efficiency. Ratios use 536.92 g. The nominal unloaded figure of 2400 × 11.1 = 26,640 rpm does not establish loaded RPM. Use the data for the exact blade family.

**Select conservatively**  
A 2204 may have little reserve at this weight. A 2207 can add mass aft. For either motor, recalculate CG. High KV and a 6 inch propeller, especially 6045, may overload the motor or ESC. An 850 mAh pack can be more limited in current delivery.

**Verify the combination**  
Check the motor maker’s 3S data, propeller RPM ceiling, ESC, BEC, connector and battery limits. Compare measured current, voltage sag, thrust and temperature on an appropriate guarded test stand. Exclude combinations without adequate evidence.

[APC examples with shaft power](../data/propeller-examples.csv)

> **Check before continuing**  
> These rows do not approve any propeller or RPM. Never test a spinning propeller on the aircraft resting on its skids. Keep clear of the propeller plane.

[Propeller performance data](https://www.apcprop.com/performance-data-new/) · [Propeller RPM limits](https://www.apcprop.com/technical-information/rpm-limits/) · [Propeller safety](https://www.apcprop.com/technical-information/safety-concerns/) · [APC 5×4.5E](https://www.apcprop.com/files/PER3_5x45E.dat) · [APC 5×5E](https://www.apcprop.com/files/PER3_5x5E.dat) · [APC 6×4E](https://www.apcprop.com/files/PER3_6x4E.dat) · [APC 6×4.5E](https://www.apcprop.com/files/PER3_6x45E.dat)

[Back to contents](#contents)

<a id="step-23"></a>

## 23  Choose a matched skid pair

Both sets slide into the same four T slots. Keep P20 and P21 with the aircraft. No glue is required on the skid interfaces.

<p><a href="images/low-skids.png"><img src="images/low-skids.png" alt="T08 with P05 and P06 for 5 inch blades" width="47%"></a> <a href="images/tall-skids.png"><img src="images/tall-skids.png" alt="T08B with A30L and A30R" width="47%"></a></p>

*T08 with P05 and P06 for 5 inch blades* · *T08B with A30L and A30R*

**T08 • Lower and lighter**  
Use P05 and P06 with 5040, 5045 or 5050. The 60 mm belly height gives about 16.0 mm clearance with a vertical 5 inch blade on level ground. Overall width is 81.1 mm. Installed mass including the brace and pin is about 17.0 g.

**T08B • More clearance**  
Use A30L and A30R for 6040 or 6045. The 76 mm belly height gives 19.3 mm level clearance for a 6 inch blade. Width is 94.0 mm. Installed mass with locks is about 19.8 g. A 5 inch blade on this pair has about 32 mm clearance.

**Print and inspect**  
Both pairs splay outward by 22°. Keep the flat inner faces on the bed. Remove the 3 mm brim without nicking the T heads. Inspect the short bridges under each head and check both long runners for warp.

> **Check before continuing**  
> A 6 inch blade on the low pair has only 3.3 mm clearance and reaches the ground at about 2° nose-up. Use the tall pair for 6 inch geometry.

[Back to contents](#contents)

<a id="step-24"></a>

## 24  Slide aft, lock and release

Disconnect the battery and remove the propeller. Right and left are the aircraft’s own sides. The curved ends of the runners face forward.

<p><a href="images/brace.png"><img src="images/brace.png" alt="P20 cross brace between runners" width="31%"></a> <a href="images/slide.png"><img src="images/slide.png" alt="Engage the four heads and slide aft" width="31%"></a> <a href="images/latch.png"><img src="images/latch.png" alt="P21 blocks forward travel" width="31%"></a></p>

*P20 cross brace between runners* · *Engage the four heads and slide aft* · *P21 blocks forward travel*

**01   Join the skids**  
Position the runners with the feet splayed outward. Press P20 between them from the inside at X172. Confirm that both barbs have emerged through their sockets. The brace should sit square.

**02   Align the heads**  
Hold the joined pair 22 mm forward of its final position. Seat all four T heads in the entry openings together. Push the set toward the tail until it meets the stops. If a head binds, withdraw it and clear the burr.

**03   Lock with P21**  
Point the barb toward the nose. Insert the fork from right to left and seat the head. Watch the left barb spring open. Pull gently forward to confirm the pair cannot slide out. Landing drag alone cannot retain the skids.

**04   Replace a pair**  
Squeeze the exposed left barb. Pull the pin from the right, slide the whole pair 22 mm forward and lower it away. Swap the two skids together. Replace a cracked, whitened or permanently bent brace or pin.

> **Check before continuing**  
> Do not glue the rails. Inspect the four heads, the front and rear stops, and both retaining features after every firm landing.

[Back to contents](#contents)

<a id="step-25"></a>

## 25  Allow for pitch and soft ground

Static vertical-blade clearance in mm at zero roll. Positive pitch raises the nose. A negative gap means interference.

<p><a href="images/side-tall.png"><img src="images/side-tall.png" alt="Tall skids increase the braking lever and the ground clearance" width="94%"></a></p>

*Tall skids increase the braking lever and the ground clearance*

| Pitch | Level | +3° | +5° | +7° | +10° | Contact |
| --- | --- | --- | --- | --- | --- | --- |
| T08 with 5 inch | 16.0 | 10.9 | 7.5 | 4.1 | −1.0 | 9.4° |
| T08B with 6 inch | 19.3 | 14.2 | 10.8 | 7.4 | 2.3 | 11.3° |

**Why a taller skid can tip**  
The first forward contact is 80 mm ahead of X182. The rear contact is 69.6 mm aft. At assumed CG height Z10, the braking force acts through an 84 mm arm on the low set or 100 mm on the tall one. The same drag produces about 19% more nose-over moment.

**What soft ground changes**  
At 5° nose-up and 8 mm of sink the matched pairs have about −0.5 and +2.8 mm of remaining clearance. A runner can also catch or sink unevenly. The 4.8 mm sole and curled toe cannot guarantee a clean slide.

**Before and after contact**  
Use a smooth, unobstructed surface. With the battery removed, measure actual gaps through expected attitudes. Stop the motor before touchdown. Airflow can still spin the propeller. After a strike inspect the propeller, shaft, firewall, rails and camera.

[Pitch and roll samples](../data/clearance.csv)

> **Check before continuing**  
> This is a rigid geometry check. It does not predict friction, bouncing, blade flex, ground resistance or the probability of a nose-over.

[Back to contents](#contents)

<a id="step-26"></a>

## 26  Convert the hatch to pan and tilt

Keep the fixed nose installation for the first bench checks. The conversion reuses the same analog Ratel 2 and leaves both flight servos in place.

<p><a href="images/pt-deck.png"><img src="images/pt-deck.png" alt="The extra two servos direct the original camera." width="47%"></a> <a href="images/pt-blank.png"><img src="images/pt-blank.png" alt="PT05 protects the empty nose without sealing the vents." width="47%"></a></p>

*The extra two servos direct the original camera.* · *PT05 protects the empty nose without sealing the vents.*

**01   Check the extra servos**  
The mechanism assumes two additional SG90 Analog units. Check a 23 × 12.2 × 29 mm case, 27.6 mm ear spacing, shaft offset 5.5 mm and arm holes near radii 8 and 14 mm. Do not infer MG90S compatibility from the wing cassette.

**02   Print PT-B first**  
Dry-fit PT02, PT03, PT04 and PT05. The 0.20 mm PLA plate uses a 4 mm outer brim. Allow 13.25 g and 1 h 21 min. If the real parts fit, print PT-A at 0.24 mm with a 15 mm inner and outer brim. Allow 21.85 g and 1 h 32 min.

**03   Change the hatch**  
PT01 replaces P11. Keep P01, P02, P12 and P13. When building from scratch you can omit P11 by printing P02 alone. Keep the original hatch for a reversible conversion.

**04   Fit the nose blank**  
Remove the Ratel 2 from P01 and save its two short M2 screws for PT04. Place PT05 flat face forward in the empty fork. Secure it with two short screws. Keep both ventilation slots open.

[PT-B mechanism](../print/plates/PT-B-mechanism.3mf) · [PT-A hatch](../print/plates/PT-A-hatch.3mf)

> **Check before continuing**  
> Added mass at neutral is about 37.64 g, including two 9 g servos and 4 g extra wiring. A controller, regulator and their mounting hardware are additional.

[SG90 Analog](https://towerpro.com.tw/product/sg90-analog/) · [Ratel 2 camera documentation](https://wiki.caddxfpv.com/en/Analog-Series/Single/Ratel2)

[Back to contents](#contents)

<a id="step-27"></a>

## 27  Assemble the two-axis mount

Centre the servos electrically with the propeller removed. Disconnect power before fitting the arms. Never force a geared servo by hand.

<p><a href="images/pt-hatch.png"><img src="images/pt-hatch.png" alt="PT01, PT02 and lower pan servo" width="31%"></a> <a href="images/pt-exploded.png"><img src="images/pt-exploded.png" alt="PT03 rotates with the tilt unit" width="31%"></a> <a href="images/pt-cradle.png"><img src="images/pt-cradle.png" alt="PT04 camera cradle and arm" width="31%"></a></p>

*PT01, PT02 and lower pan servo* · *PT03 rotates with the tilt unit* · *PT04 camera cradle and arm*

**01   Lower servo**  
Align PT02 to PT01. Insert four screws upward from inside. Seat the pan servo with its output shaft toward the tail. Route the cable between the front feet to the left opening. Secure both ears.

**02   Rotating deck**  
Fix a single arm under PT03 using two holes, pointing aft. Seat it on the lower spline. Install the original centre screw through the access hole. Keep the two high supports on the right. Insert the tilt servo from the left, output facing left. Attach the aft-pointing arm.

**03   Cradle and wiring**  
Lower the camera into PT04 with the lens forward and long lug to the right. Use the two M2 screws. Bring the cradle in from the left and secure it to the arm. Clear the centre screw. Leave a loose cable loop at the left rear slot for full motion and hatch removal.

**04   Fastener examples**  
Eight Ø2 × 6 mm plastic screws cover the base and servo ears. Use two Ø2 × 4 for PT05, four Ø1.6 × 4 for the arms and both original spline screws. Measure the screws and pilot depths first. No screw end may touch the battery.

> **Check before continuing**  
> Through holes are Ø2.44 and Ø2.04 mm. The Ø1.70 mm pilots and example servo arms need actual fit checks. Stop if a lug starts to split.

[Back to contents](#contents)

<a id="step-28"></a>

## 28  Prepare a future head tracker

Keep analog video independent of the two pointing commands. First prove the camera with two normal transmitter controls and the propeller removed.

| Channel | Input function | Servo output | Digital geometry | Neutral |
| --- | --- | --- | --- | --- |
| Pan | Mount yaw | Independent PWM A | −45° to +45° | 0° |
| Tilt | Mount pitch | Independent PWM B | −10° to +35° | +17.5° |

**Signal path**  
A supported IMU and microcontroller on the goggles estimate orientation and handle recentring. Feed two values to a compatible transmitter input, then through the receiver to the flight controller. An MPU-9250 alone cannot drive the two servos. Verify sensor and trainer protocol support.

**Reserve two channels**  
Use two spare RC inputs and two independent servo-compatible PWM outputs. A servo-gimbal setup can assign one mount yaw function and one mount pitch function. Check the actual board and firmware documentation. No pin assignments or configuration are installed.

**Power it separately from 3S**  
The reference SG90 Analog is specified for 4.8 V. Use an appropriate regulated servo supply with a common signal ground. Follow the board’s rail diagram. Never connect 3S directly to the servos or parallel regulator outputs without explicit manufacturer support.

**Test the failure modes**  
Measure rail voltage and peak current with all four servos moving together. Start with narrow travel. Check that camera motion cannot move flight channels, reset the receiver or spoil video. Add a centre switch. Simulate loss of trainer signal and verify recovery to forward view.

> **Check before continuing**  
> This is a mechanical provision. The optional controller and regulator have no dedicated mounts. Verify fit, cooling, power and CG separately.

[SG90 Analog](https://towerpro.com.tw/product/sg90-analog/) · [MPU-9250 status](https://product.tdk.com/en/search/sensor/mortion-inertial/imu/info?part_no=MPU-9250) · [Head tracker hardware](https://headtracker.gitbook.io/head-tracker-v2.2/getting-started/hardware-required) · [Camera gimbal](https://ardupilot.org/plane/docs/common-camera-gimbal.html) · [Mount targeting](https://ardupilot.org/plane/docs/common-mount-targeting.html) · [Plane parameters](https://ardupilot.org/plane/docs/parameters.html)

[Back to contents](#contents)

<a id="step-29"></a>

## 29  Check sight lines and rebalance

The images simulate a 165° equidistant fisheye. The clear region is unobstructed. Black corners fall outside this projection.

<p><a href="images/pt-left.png"><img src="images/pt-left.png" alt="Left 45°, down 10°" width="23%"></a> <a href="images/pt-right.png"><img src="images/pt-right.png" alt="Right 45°, up 35°" width="23%"></a> <a href="images/pt-view.png"><img src="images/pt-view.png" alt="Forward at +17.5°" width="23%"></a> <a href="images/pt-downward.png"><img src="images/pt-downward.png" alt="Forward at −10°" width="23%"></a></p>

*Left 45°, down 10°* · *Right 45°, up 35°* · *Forward at +17.5°* · *Forward at −10°*

**Preview the camera**  
In scene 02 select PT | Aim controls. Open Object Properties > Custom Properties. Positive Pan looks right. Positive Tilt looks up. The stored neutral is 0° and +17.5°. View layer 02 isolates the mechanism.

**Check both extremes**  
No modelled collision was found in 703 pan and tilt combinations. Start with smaller travel. Watch wires, screw heads, vibration and power draw. The forward nose appears about 54° below the neutral optical axis and about 24° below the down-tilted axis. [Read the motion check details](VERIFICATION.md#what-the-geometry-check-covered).

**Recheck balance**  
With the 1800 mAh pack and SG90 flight servos the low-skid estimates are 547.0 g at position 8 for light foam and 574.6 g at position 6 for dense foam. The light 850 mAh example needs X131.9, beyond the X118.5 end stop. Resolve the layout before flight.

> **Check before continuing**  
> Always measure CG relative to the fixed datum and printed ridges. Pan and tilt add drag, exposure, vibration and load on the hatch.

[Back to contents](#contents)

<a id="step-30"></a>

## 30  Inspect the editable model

Open model/Veyrwren-78.blend in Blender 5.2 LTS. The file uses metric units at 0.001 scale. One scene unit is one millimetre.

| Layer in scene 01 | What it shows | What to check |
| --- | --- | --- |
| 01 / 02 | 1800 mAh at X141 / X131 | Light / dense foam reference |
| 03 / 04 / 05 | Open bay / 20 mm VTX / 30.5 mm VTX | Plug and board clearance |
| 06 / 07 | 850 mAh at X98.5 / wing joiners | Forward receiver / optional tube |
| 08 / 09 | 2207 and 6 inch sweep / test parts | Hardware envelope / physical clearance |
| 10 / 11 / 12 | 34 flight parts / tall pair / 6 inch | Print scope and skid choice |

**Scene 01 • Fixed camera**  
Use the view layer selector to inspect one configuration at a time. Hover over the viewport and press Home to frame visible parts. Print the prepared files to preserve orientation. Painted lettering and colours are visual references.

**Scene 02 • Optional mount**  
Choose the second scene for the two-axis accessory. Its five layers show the aircraft, isolated camera, hatch, blank and printable parts. The scene includes arm and electronics envelopes. Use the provided angle properties to preview the mechanism.

**Evidence and sources**  
See analysis/METHODS.md for assumptions, scripts and checks. Read THIRD_PARTY.md for the hardware references, material proxies, MH 45 profile and propeller data. The model opens offline without the authoring bridge. Check LICENSE.md before sharing.

[Blender assembly](../model/Veyrwren-78.blend) · [License](../LICENSE.md) · [Sources](../THIRD_PARTY.md)

> **Check before continuing**  
> Always select one coherent build. Invisible alternatives may occupy the same space in the editable file. Do not export the entire scene as a printable solid.

[Blender 5.2](https://www.blender.org/releases/5-2/) · [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) · [MCP for Blender 2.6.7](https://pypi.org/project/mcp-for-blender/2.6.7/) · [PrusaSlicer](https://www.prusa3d.com/p/prusaslicer/)

[Back to contents](#contents)

<a id="step-31"></a>

## 31  Full-size fit gauges

Print this page on A4 landscape at 100% actual size. Turn off Fit to page. Measure the horizontal and vertical check bars first.

[Open the full-size template sheet in the PDF](Build-Guide.pdf#page=31). Check both the 100 mm and 50 mm bars with a ruler. The gauges include P15, A06, P07, P18, the wire bend axes and the 90 mm root CG distance.

> **Check before continuing**  
> Use these patterns to compare hardware. Do not combine the two motor patterns or drill an unverified firewall.

[Back to contents](#contents)

<a id="step-32"></a>

## 32  Record the physical checks

Keep a copy with the model. Recheck after a change of hardware, heat exposure, damage or a hard landing.

### Airframe and balance

- [ ] P03 and P04 are centred. Both root and panel joints are fully cured. A representative structure has been assessed under controlled load.
- [ ] No skin splits, missing webs or loose fins. Skids, T heads, brace and retaining pin are secure.
- [ ] Both hinges, horns, arms and pushrods move freely. No backlash, loose screws or contact at combined commands.
- [ ] Battery and cables are secure. All four internal tray keepers engage and P13 springs fully open.
- [ ] With all equipment installed, CG was measured at the raised marks. Lateral balance and washout were compared.

### Electronics and power

- [ ] With the propeller removed, check elevon directions, combined travel, throttle cut, failsafe and radio range.
- [ ] Verify antennas, actual camera image, VTX and ESC temperatures, regulated voltage and peak servo load.
- [ ] Battery is undamaged. Motor screws clear the windings. No cable, strap or antenna can reach the propeller.
- [ ] Exact motor and propeller combination checked on a suitable guarded test stand for current, speed and temperature.
- [ ] Verify real ground clearance, safe launch and motor stop. Inspect all parts again after a hard landing.

[Print the workshop record sheet](Build-Guide.pdf#page=32)

> **Check before continuing**  
> Abort on damage, uncertain control, power loss, overheating or unresolved balance. Observe local model-aircraft and FPV rules.

[Back to contents](#contents)

<a id="step-33"></a>

## 33  Airfoil and planform data

Dimensions are millimetres. Coordinates refer to the original fixed lens datum even with the moving camera installed.

| Geometry | Value | Geometry | Value |
| --- | --- | --- | --- |
| Span / fuselage width | 780 / 60 mm | Root / tip chord | 200 / 126 mm |
| Root / tip leading edge | X92 / X240 | Leading edge sweep | 22.35° |
| Gross / exposed area | 12.936 / 11.736 dm² | Aspect ratio | 4.70 |
| Mean aerodynamic chord | 168.97 mm | MAC leading edge | X154.06 |
| Estimated neutral point | X192.20 | First balance reference | X182.00 |

**Section and twist**  
The MH 45 source is approximately 9.85% thick. The printed design opens the trailing edge to 1.0 mm and uses 1.8° tip washout. The exposed root starts near Y30. The full centre strip is included in gross area.

**Low speed**  
At 13 m/s the approximate Reynolds numbers are 176,000 at the root and 111,000 near the tip. At 10 m/s the tip is near 85,000. The section may behave differently at this scale and surface finish.

**Balance estimate**  
The static margin is (neutral point − actual CG) / mean aerodynamic chord. Gross wing loading at 536.92 g is 41.51 g/dm². Based on exposed area alone it is 45.75 g/dm². Use a consistent area when comparing designs.

> **Check before continuing**  
> No low-speed polar, trim setting, launch speed or stall margin has been demonstrated on a physical model.

[MH 45 section and coordinates](https://www.mh-aerotools.de/airfoils/mh45koo.htm) · [Flying-wing design notes](https://www.mh-aerotools.de/airfoils/flywing1.htm) · [Lift equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/lift-equation/)

[Back to contents](#contents)

<a id="step-34"></a>

## 34  Troubleshoot before assembly

Start with the affected part ID. Check the layer preview before changing the design. Change a single print setting at a time.

| Symptom | Inspect first | Action |
| --- | --- | --- |
| Skin or web missing | W01, W02 or W03 preview | Use regular layers, one wall and Arachne. Repeat G13 and G10. |
| Wall too thick or thin | Four straight G13 walls | Recheck flow, speed and temperature at the actual layer height. |
| Root sockets bind | G10, G11, G12 and first-layer lip | Remove strings, check the bridge and recalibrate on samples. |
| Tray can move | P09 notches and P11 or PT01 clips | Check all four keepers, straps and P13. Reject a loose assembly. |
| Servo rim sits proud | P18 lands, ear screws and cable | Untrap the lead. Check the case. Preserve the raised centre. |
| Skid pair slides out | P20, P21 and the four T heads | Test T00 again. Replace whitened or cracked parts. |
| Balance beyond travel | Pack mass and RX position | Recheck every component moment. Change layout and measure. |
| Receiver resets or video drops | Servo supply, grounds and cooling | Disconnect power. Verify ratings and peak load before retesting. |

**If an option does not fit**  
Keep the original interface intact. Compare the real hardware with the full-size gauge, board envelope and cable exits. Reprint only the affected test piece or adapter before committing another full plate.

**When reporting a problem**  
Include the part ID, side, measured dimensions, photo or layer number, material, printer, nozzle and slicer settings. Keep physical observations separate from predictions. Include the actual mass, support method and force distribution in a load report.

> **Check before continuing**  
> Do not hide cracks with adhesive or force a binding servo. Replace questionable load-bearing parts and repeat the relevant checks.

[Back to contents](#contents)

<a id="step-35"></a>

## 35  Fuselage assembly key

Exploded view. Identify the printed interfaces before routing wires. The propeller is shown as a reference for the installed direction.

[Open the labelled drawing](Build-Guide.pdf#page=35)

> **Check before continuing**  
> P05 is the left low skid. The opposite side takes P06. Use A30L and A30R together if you select the tall set.

[Back to contents](#contents)

<a id="step-36"></a>

## 36  Analog installation key

Fixed lens arrangement with the hatch and battery removed. Compare your board outlines, plugs and antenna leads to the space available.

[Open the labelled drawing](Build-Guide.pdf#page=36)

> **Check before continuing**  
> The receiver is at the rear in this view. The short battery example moves it forward to X38 with A10.

[Back to contents](#contents)
