# Wing structure and static load study

[Project](../README.md) · [Build guide](../docs/BUILD.md) · [Results](results/) · [Material references](../THIRD_PARTY.md)

**Choose the printed spar for the first instrumented bench article. Keep the tube channel clear until you decide.** Both printed keys P03 and P04 remain mandatory with every option. There is no measured breaking load and no approved flight envelope. The predictions below explain what to measure before committing to the build.

![Open root of the right panel showing the load-bearing partitions](../docs/images/root-cells.png)

## What the calculation says

The reference aircraft has the protected nose camera, 3S 1800 mAh pack, SG90 pair, low skids, 30 g motor, 4.5 g propeller and dense foam mass estimate. The two wings together support 5.265 N in the 1 g calculation. Forces below refer to total aerodynamic lift except where a half-wing value is shown. One kilogram-force (kgf) equals 9.80665 N.

| Configuration | Added tube | AUW | Tip at 1 g | P03 at 1 g | Root face at 1 g | Sleeve peak at 1 g |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Printed keys only | 0 g | 536.92 g | 1.704 mm | 0.545 MPa | 0.248 MPa | 0.102 MPa |
| One 5 × 3 × 350 mm | 6.60 g | 543.52 g | 1.605 mm | 0.520 MPa | 0.230 MPa | 0.104 MPa |
| One 5 × 4 × 350 mm | 3.71 g | 540.63 g | 1.632 mm | 0.527 MPa | 0.235 MPa | 0.097 MPa |

Dimensions are outside diameter, inside diameter and length. The 3 mm bore gives approximately 5.8% less tip displacement, the 4 mm bore 4.2%. The larger bore saves 2.89 g. A loose 3 mm bore tube gives 1.728 mm and the same tube engaged only in P03 gives 1.652 mm. The added adhesive mass is unknown. The tube ends at Y175, four millimetres before the panel seam. It cannot carry a broken outboard joint.

**The face bonds matter.** Removing the effective root and seam face springs while retaining the bonded sleeves raises the no-tube tip displacement to 4.682 mm. P03 rises to 2.843 MPa and the sleeve peak reaches 0.743 MPa. With that same joint assumption the two tube cases give 3.757 and 3.981 mm. These are demands, not material strengths. A tube is no remedy for unbonded keys, missing extrusion or a separating face.

### Forces in the no-tube reference calculation

| Equivalent symmetric load | Total lift | Both wings | One side, distributed | Net moment at Y29 | Tip displacement |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 g | 5.27 N | 0.537 kgf | 0.268 kgf | 0.285 N m | 1.70 mm |
| 1.5 g | 7.90 N | 0.805 kgf | 0.403 kgf | 0.428 N m | 2.56 mm |
| 2 g | 10.53 N | 1.074 kgf | 0.537 kgf | 0.571 N m | 3.41 mm |
| 3 g | 15.80 N | 1.611 kgf | 0.805 kgf | 0.856 N m | 5.11 mm |

These rows extrapolate linear bending. They are not load targets for a bench test. Some plausible combinations of assumptions produce a local instability warning before 2 g. No load in this table proves flight suitability. A concentrated tip load would produce a different bending moment.

### What 1.08 g means for a first build

Here g is a load factor. In straight, steady, wings-level flight the lift equals the weight and the load factor is 1. A value of 1.08 means 8% more lift. In a coordinated turn holding altitude the factor is approximately 1 / cos(bank angle). At 30° it is 1.15, at 45° it is 1.41 and at 60° it is 2.00. See the [FAA Airplane Flying Handbook](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/airplane_handbook/11_afh_ch10.pdf#page=2). These examples illustrate demand. They do not set permissible bank angles.

A tip moving upward under load is normal elastic bending. A local warning means the thin upper skin between two webs could start to wrinkle in that particular calculation. The model does not simulate a wing folding, crack growth or the load at which a joint separates. It also does not exclude those failures.

The 3 mm bore tube helps most with centre stiffness. The tip changes by 0.099 mm at 1 g under nominal conditions. Under the adverse assumptions the warning changes from 1.08 to 1.20 and shifts beyond the tube. Making the tube mandatory would leave the shortfall unresolved. Prioritize the printed wall, the two bonded joints and guarded tests. Do not fly on the strength of these numbers alone.

### What changes the local warning

For each closed bay in compression, the model compares the top skin strain with a simply supported flat strip. The table gives the first load factor where the two become equal. A local wrinkle, bond failure, heat softening or print defect can occur earlier. Curvature can also delay wrinkling. No safety factor is included.

| Assumptions | No tube | 3 mm bore | 4 mm bore |
| --- | ---: | ---: | ---: |
| Nominal, incremental lifting surface distribution | 5.04 | 5.43 | 5.31 |
| Nominal, uniform lift without inertia relief | 3.01 | 3.25 | 3.18 |
| Compliant build, incremental lift distribution | 1.99 | 2.30 | 2.20 |
| Compliant build, uniform lift with inertia relief | 1.48 | 1.55 | 1.56 |
| Compliant build, uniform lift without inertia relief | 1.08 | 1.20 | 1.21 |
| Compliant build, moving camera at neutral | 1.80 | 2.08 | 1.99 |

In the last uniform no-relief case the reference no-tube warning represents **about 5.71 N total, or 0.582 kgf across both sides**. In the compliant lifting-surface case it is about 10.48 N or 1.07 kgf. The nominal value near 5 g is especially sensitive to local boundary conditions. None of these values is a physical break test or a guaranteed minimum. The two bore sizes trade places in some cases because load redistributes between bays.

The final W01 has two additional 0.455 mm webs that merge into the leading partition near Y78 and Y112. Its aft web runs from about X260 to X270. W02 adds a short leading web to Y224 and carries the rear socket wall up to the servo opening. The two sides together add about 1.79 to 2.32 g in CAD relative to the original shell. G10 represents the revised root section. The external airfoil and printed CG ridges remain unchanged.

## Where to inspect the skin

Look along the top skin under grazing light before, during and after a low-load comparison. Measure Y outwards from the aircraft centreline on **both** sides. X increases aft from the front of the fixed camera lens. The table identifies skin between internal webs, not places to push on the wing.

| Part and span station | Approximate X range | Reason for inspection |
| --- | --- | --- |
| W01 at Y31 | 132–155 mm | First local warning in the nominal printed-only case, just outside the fuselage. Check the root bond at the same time. |
| W01 at Y112–113 | 203–229 mm | First local warning for a compliant, thin print without a tube and with the 4 mm bore under uniform lift without relief. Check for a ridge or dish across the 26.5 mm bay. |
| W02 at Y224 | 172–204 mm | First warning for the 3 mm bore under the same compliant uniform load and for the outboard-heavy loading shape without a tube. The 32 mm bay is beyond the end of either tube. |

The governing location can shift with the assumptions. Compare the corresponding left and right skins. Also inspect the ends of P03 near Y102, any tube ends at Y175, the seam at Y179 and the servo opening. A clean exterior cannot confirm the condition of hidden webs or adhesive.

## How the model works

1. **Geometry.** [sections.py](sections.py) converts the supplied print coordinates to the right-side assembly using [assembly.json](assembly.json). Plane cuts through the actual oriented STL triangles give net areas, centroid and second moment about the local fore-aft axis by signed Green integrals. Cavities subtract area. P03 at Y45 gives 498.48 mm⁴. No infill or slicer-generated reinforcement is assumed.
2. **Loading.** [lift_load.py](lift_load.py) calculates a linear vortex-lattice incidence derivative on the flat swept planform with 80 span by 12 chord panels. It sums circulation over each strip and renormalizes the two exposed halves to the entire aircraft weight. This is an incremental loading shape without camber, propwash, stall or trim. The comparison distributions are uniform, elliptical and linearly rising toward the tip. With relief enabled, estimated local skin, spar, fitting, servo, elevon and fin inertia opposes lift. A no-relief case deliberately keeps the full applied lift. Cases do not combine simultaneous roll or pitch acceleration.
3. **Structure.** [beam.py](beam.py) solves positive, small-deflection, symmetric bending using separate cubic Hermite Euler–Bernoulli beams for P03, P04, W01R, W02R, P16R and P17R, plus the tube when engaged. The centre plane has zero slope for the through members. P03 and P04 have fixed vertical displacement at Y29. The skin starts at Y30.22 and ends at Y389.10. The structural elements typically span 1 mm or less. Units are N, mm and MPa.
4. **Connections.** Three-point Gauss integration couples the sleeve regions through distributed vertical springs. A nominal 130 N/mm³ is multiplied by effective widths of 7.8, 4.2, 4.0, 4.2 or 2.0 mm for P03, P04, P16, P17 and tube. The root translation and rotation springs are 2,000 N/mm and 160,000 N mm/rad. At the seam, 20,000 N/mm and 1,800,000 N mm/rad act across a 0.22 mm gap. These are assumed effective wall and joint stiffnesses. They are not measured adhesive constants. Tube contact is idealized at Y0–3 and Y97–102 in P03 and Y107.23–175 in the inboard panel. The guides case keeps only the first two regions.
5. **Stress recovery.** Beam curvature gives normal stress. Projected overlap of actual section cuts gives nominal bonded areas of 241.09 and 1,514.16 mm² and section moduli of 921.12 and 3,159.56 mm³ for root and seam. Face demand is the resultant moment divided by section modulus. Shear is transverse force divided by projected area. The sleeve field is an equivalent distributed traction. Edge peel, incomplete contact and crack growth are unresolved.
6. **Local check.** For a clear projected bay width b and skin thickness t, the comparison strain is 4π²(t/b)² / [12(1 − 0.33²)]. The code uses the top surface at the bay midpoint and the local beam curvature. It skips openings and bays narrower than 8 mm. The coefficient 4 is a long, simply supported flat plate assumption. See the [plate reference](https://engineeringlibrary.org/reference/analysis-of-plates-axial-compression-air-force-stress-manual). Short, curved and open bays have different boundary conditions.

### Material assumptions

| Parameter | Nominal | Sensitivity |
| --- | ---: | --- |
| Effective foam modulus | 850 MPa | 450 or 1,350 MPa |
| Printed PLA modulus | 2,300 MPa | 1,650 or 2,800 MPa |
| Skin thickness | 0.455 mm | 0.40 or 0.50 mm |
| Effective joint scale | 1 | 0.10 to 10, with 0.25 in compliant cases |
| Tube flexural modulus | 25 GPa | 20 and 30 GPa, plus a high 100 GPa comparison |
| Tube density | 1.50 g/cm³ | Replace with the actual tube weight |
| Effective LW density | 0.80 g/cm³ | 0.62 g/cm³ in the lighter case |

[Foamed colorFabb PLA](https://colorfabb.com/media/datasheets/tds/colorfabb/TDS_E_ColorFabb_LW-PLA.pdf) and [printed Prusament PLA](https://prusament.com/wp-content/uploads/2022/10/PLA_Prusament_TDS_2021_10_EN.pdf) provide orders of magnitude. Neither measures the user's Creality material, layer adhesion or printer. The [pultrusion data sheet](https://media.easycomposites.co.uk/datasheets/EC-TDS-Carbon-Fibre-Pultrusions.pdf) motivates the 20–30 GPa range. A 5 × 4 mm tube of the same material is hypothetical. The model varies thickness by scaling skin section stiffness while holding the selected mass case fixed. There is no implied correlation between density, wall thickness and elastic modulus.

**Excluded mechanisms** include nonlinear shell buckling, printed anisotropy and layer fracture, shear deformation, torsional stiffness and flutter, local indentation, servo cutout stress concentration, negative g, one-sided load, landing impact, vibration, creep, heat and fatigue. The model cannot establish an ultimate load. Better material measurements and a representative physical wing are the next sources of evidence.

## A low-load comparison on the bench

Use a guarded fixture with a rigid centre support near the fuselage sides. Remove the propeller and battery. Keep people clear of the bending plane and protect the structure from falls. Use a representative, fully cured assembly. A disconnected inert substitute can represent equipment where necessary. Do not use a live LiPo as ballast.

1. Check the printed wall at four places, the root coupon, the complete sleeve fit and the actual adhesive on sacrificial scraps. Record the wing mass, span alignment, seam gap and unloaded deflection on each side.
2. Support the model **upright** and apply distributed upward force to the fixed wing through broad, padded, conforming pads. Do not load the elevons, fins, cassettes or tactile ridges. The fixture must react the centre loads without crushing the belly. Account for fixture weight. Never hang a single mass from each tip.
3. Use [lift-bands.csv](results/lift-bands.csv) as relative load proportions. Each half sums to 268.46 gram-force at the reference 1 g condition. The seven positions are force centroids measured from the aircraft centreline. Spread the pressure across each zone. Start with a small fraction, unload and compare both sides before increasing. The supplied values define a reference distribution, not a prescribed proof load.
4. Measure both tips and inspect the skins, seam and roots after unloading. Stop immediately at a crease, noise, whitening, joint opening, permanent displacement, asymmetric response or loss of stiffness. Do not continue loading a damaged print.
5. Gravity is already acting on a bench article. In the ideal upright fixture, the change from its unloaded sag to the full reference upward force is closer to the **no-relief increment of 2.53 mm** than to the absolute flight prediction of 1.70 mm. Fixture flexibility, pad position, self-weight and missing hardware change the comparison. Do not treat these values as pass thresholds.

A successful low-load check only supports further testing. Establish the required loads, material allowables, safety margin, torsional behaviour and failure modes with an experienced model-aircraft builder or engineer before any flight decision.

## Reproduce or review

All results are already included. The optional numerical work uses Python 3.12 with [pinned dependencies](requirements.txt) in a separate environment. No Blender process or printer connection is required to read or rerun the analysis. From this directory, a maintainer can run the following commands.

```sh
python -m pip install -r requirements.txt
python evaluate.py --out scratch-results
python sensitivity.py --out scratch-results
```

The included lift table is generated by [lift_load.py](lift_load.py). Regenerating that table replaces the local lift input. The two analysis programs write to the selected directory.

| Evidence | Contents |
| --- | --- |
| [Cases](results/cases.csv) | 63 load, material, joint, mass, bore and stiffness cases |
| [Paired sensitivities](results/combined.csv) | 48 combinations, including overlapping base cases |
| [Load scaling](results/loads.csv) | 54 linear extrapolations for nominal, keys-only and uniform cases |
| [Beam fields](results/beam-field.csv) | Separate members, element displacements and stresses |
| [Resolution checks](results/mesh-check.csv) | Four configurations at 4, 2, 1 and 0.5 mm |
| [Load bands](results/lift-bands.csv) | Seven distributed force zones on one side |

The solver checks a closed-form cantilever, two exact section properties, force and moment equilibrium, and mesh convergence. Refining from 1 to 0.5 mm changes the nominal no-tube tip result from 1.70395 to 1.70392 mm and the local warning from 5.035 to 4.998. Agreement checks numerical consistency only. The physical assumptions still dominate the uncertainty.
