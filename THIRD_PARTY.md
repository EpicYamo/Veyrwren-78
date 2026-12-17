# References and third-party notices

Product names identify example hardware. Their owners have not endorsed this project. External sources and software retain their own terms. No license in this repository changes those terms. All links are optional for offline use of the files.

## Design and aerodynamics

The external shape, part arrangement, skins, ribs, fittings and artwork were built for this project. The Helix was a reference for component access and joiner layout. No Helix CAD or print files are distributed here. The MH 45 coordinates inform the modified section. The project uses its own geometry and lift model.

- [Helix design reference](https://www.eclipson-airplanes.com/helix)
- [MH 45 section and coordinates](https://www.mh-aerotools.de/airfoils/mh45koo.htm)
- [Flying-wing design notes](https://www.mh-aerotools.de/airfoils/flywing1.htm)
- [Lift equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/lift-equation/)

## Printer and materials

Machine volume, nozzle and material handling are starting constraints. Use your own printer, spool and local safety instructions. The trial flow multipliers are independent of the two assumed finished densities.

- [Ender 3 V3 SE](https://www.creality.com/products/creality-ender-3-v3-se)
- [Hyper Lightweight PLA](https://store.creality.com/products/hyper-lightweight-pla-3d-printing-filament-1kg)
- [Arachne wall generator](https://help.prusa3d.com/article/arachne-perimeter-generator_352769)
- [Printing lightweight PLA](https://help.prusa3d.com/article/lw-pla_304914)
- [Standard PLA and heat](https://help.prusa3d.com/article/pla_2062)

## Strength estimates

These references support the orders of magnitude used in the assumed material cases and the flat plate equation. The foam proxy is a different brand. No supplier certifies the assembled structure. See [analysis methods](analysis/METHODS.md) for the limits.

- [Foamed PLA tensile modulus example](https://colorfabb.com/media/datasheets/tds/colorfabb/TDS_E_ColorFabb_LW-PLA.pdf)
- [Printed PLA properties](https://prusament.com/wp-content/uploads/2022/10/PLA_Prusament_TDS_2021_10_EN.pdf)
- [Pultruded carbon reference](https://media.easycomposites.co.uk/datasheets/EC-TDS-Carbon-Fibre-Pultrusions.pdf)
- [Axially compressed plates](https://engineeringlibrary.org/reference/analysis-of-plates-axial-compression-air-force-stress-manual)

## Electronics

Check the exact revision of each component. Compare its case, plug, shaft and screws with the physical gauges before installation.

- [Caddx Ratel 2](https://en.caddxfpv.com.cn/support/ratel-2.html)
- [Ratel 2 camera documentation](https://wiki.caddxfpv.com/en/Analog-Series/Single/Ratel2)
- [SG90 Analog](https://towerpro.com.tw/product/sg90-analog/)
- [MG90S](https://towerpro.com.tw/product/mg90s-3/)
- [Model battery care](https://amablog.modelaircraft.org/blog/battery-care-and-safety/)

## Propellers

The performance examples are selected static values from APC two-blade electric predictions. The project derives current and thrust ratios from those examples. The actual motor, battery, ESC and propeller need their own test evidence.

- [Propeller performance data](https://www.apcprop.com/performance-data-new/)
- [Propeller RPM limits](https://www.apcprop.com/technical-information/rpm-limits/)
- [Propeller safety](https://www.apcprop.com/technical-information/safety-concerns/)
- [APC 5×4.5E](https://www.apcprop.com/files/PER3_5x45E.dat)
- [APC 5×5E](https://www.apcprop.com/files/PER3_5x5E.dat)
- [APC 6×4E](https://www.apcprop.com/files/PER3_6x4E.dat)
- [APC 6×4.5E](https://www.apcprop.com/files/PER3_6x45E.dat)

## Optional head tracking

Consult the transceiver, sensor, power supply and installed firmware documentation before assigning any channel or pin. The add-on is a mechanical design. It contains no flight firmware.

- [MPU-9250 status](https://product.tdk.com/en/search/sensor/mortion-inertial/imu/info?part_no=MPU-9250)
- [Head tracker hardware](https://headtracker.gitbook.io/head-tracker-v2.2/getting-started/hardware-required)
- [Camera gimbal](https://ardupilot.org/plane/docs/common-camera-gimbal.html)
- [Mount targeting](https://ardupilot.org/plane/docs/common-mount-targeting.html)
- [Plane parameters](https://ardupilot.org/plane/docs/parameters.html)

## Authoring tools

The editable file was prepared in Blender. The third-party MCP bridge is only used for authoring. These tools and the slicer are separate software products with their own licenses. There is no runtime dependency on MCP.

- [Blender 5.2](https://www.blender.org/releases/5-2/)
- [MCP for Blender](https://github.com/ahujasid/mcp-for-blender)
- [MCP for Blender 2.6.7](https://pypi.org/project/mcp-for-blender/2.6.7/)
- [PrusaSlicer](https://www.prusa3d.com/p/prusaslicer/)

## Permission to reuse

The project uses its own [noncommercial license](LICENSE.md). Commercial redistribution is part of the open hardware definition. The project reserves that permission. Creative Commons discusses limitations for hardware and software in its FAQ.

- [Open Source Hardware Definition](https://oshwa.org/definition/)
- [Creative Commons FAQ](https://creativecommons.org/faq/)

## Analysis dependencies

The optional analysis imports NumPy, SciPy and Shapely. These packages are installed separately. No third-party libraries or external datasets are bundled as dependencies. Blender renders show modeled equipment envelopes, not product photographs.
