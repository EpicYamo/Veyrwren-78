# Individual replacements

[Print guide](README.md) · [Detailed CSV](../data/parts.csv) · [Assembly](../docs/BUILD.md)

Choose **one** route for each part. A plate already contains its listed objects. Open an STL by part ID only for a replacement, test, or option. Keep the exported orientation at 100%. Dimensions are the print bounding box in mm. L and R are the pilot's left and right. The two P20 and P21 entries on T00 are test copies.

The last columns give isolated dry-slice grams and layer / brim in mm. These settings can differ from the packed plates. Use the matching plate profile as a starting point, adjust both values for a single file and review every layer. The single LW tests assume the lighter trial flow. A08 is a solid envelope for individual spiral printing only. Its CAD volume does not represent the print.

| ID | Part | Plate | Filament | X × Y × Z | g | Layer / brim |
| --- | --- | --- | --- | --- | --- | --- |
| [A06](stl/options/A06-rectangular-pattern-firewall.stl) | Rectangular-pattern firewall | Single | PLA | 37.0 × 38.0 × 6.2 | 5.21 | 0.20 / 0 |
| [A08L](stl/options/A08L-spiral-elevon-envelope-left.stl) | Spiral elevon envelope left | Single | Hyper LW-PLA | 77.9 × 22.8 × 206.1 | 3.98 | 0.20 / 15 |
| [A08R](stl/options/A08R-spiral-elevon-envelope-right.stl) | Spiral elevon envelope right | Single | Hyper LW-PLA | 77.9 × 22.8 × 206.1 | 3.98 | 0.20 / 15 |
| [A09a](stl/options/A09a-short-battery-front-stop.stl) | Short battery front stop | Single | PLA | 12.0 × 33.4 × 6.5 | 1.08 | 0.20 / 0 |
| [A09b](stl/options/A09b-short-battery-rear-stop.stl) | Short battery rear stop | Single | PLA | 12.0 × 33.4 × 6.5 | 1.08 | 0.20 / 0 |
| [A10](stl/options/A10-forward-receiver-shelf.stl) | Forward receiver shelf | Single | PLA | 9.8 × 20.4 × 23.0 | 0.77 | 0.20 / 2 |
| [A30L](stl/options/A30L-tall-skid-left.stl) | Tall skid left | T08B | PLA | 206.6 × 82.9 × 5.0 | 9.89 | 0.20 / 3 |
| [A30R](stl/options/A30R-tall-skid-right.stl) | Tall skid right | T08B | PLA | 206.6 × 82.9 × 5.0 | 9.89 | 0.20 / 3 |
| [G10](stl/tests/G10-root-section-gauge.stl) | Root section gauge | Single | Hyper LW-PLA | 148.3 × 133.6 × 12.0 | 1.86 | 0.20 / 0 |
| [G11](stl/tests/G11-box-spar-sample.stl) | Box spar sample | T00 | PLA | 7.8 × 24.0 × 10.6 | 1.24 | 0.20 / 0 |
| [G12](stl/tests/G12-rear-key-sample.stl) | Rear key sample | T00 | PLA | 4.7 × 18.0 × 4.2 | 0.49 | 0.20 / 3 |
| [G13](stl/tests/G13-single-wall-gauge.stl) | Single-wall gauge | Single | Hyper LW-PLA | 32.0 × 22.0 × 12.0 | 0.32 | 0.20 / 0 |
| [G14](stl/tests/G14-skid-receiver-sample.stl) | Skid receiver sample | T00 | PLA | 11.9 × 44.5 × 35.0 | 5.21 | 0.20 / 6 |
| [G15](stl/tests/G15-right-t-head-sample.stl) | Right T head sample | T00 | PLA | 24.0 × 10.5 × 5.0 | 0.78 | 0.20 / 3 |
| [G16](stl/tests/G16-brace-socket-sample.stl) | Brace socket sample | T00 | PLA | 11.3 × 10.6 × 3.3 | 0.37 | 0.20 / 3 |
| [P01](stl/pla/P01-camera-fork-and-nose-guard.stl) | Camera fork and nose guard | T02 | PLA | 46.0 × 60.0 × 52.1 | 9.30 | 0.20 / 5 |
| [P02](stl/pla/P02-fuselage-and-four-t-slots.stl) | Fuselage and four T slots | T01 | PLA | 34.8 × 60.0 × 228.2 | 38.67 | 0.24 / 7 |
| [P03](stl/pla/P03-through-box-spar.stl) | Through box spar | T03 | PLA | 7.8 × 204.0 × 10.6 | 9.62 | 0.20 / 5 |
| [P04](stl/pla/P04-rear-anti-rotation-key.stl) | Rear anti-rotation key | T03 | PLA | 4.2 × 156.0 × 4.7 | 4.10 | 0.20 / 3 |
| [P05](stl/pla/P05-low-skid-left.stl) | Low skid left | T08 | PLA | 206.6 × 65.6 × 5.0 | 8.37 | 0.20 / 3 |
| [P06](stl/pla/P06-low-skid-right.stl) | Low skid right | T08 | PLA | 206.6 × 65.6 × 5.0 | 8.38 | 0.20 / 3 |
| [P07](stl/pla/P07-dual-pattern-analog-vtx-tray.stl) | Dual-pattern analog VTX tray | T02 | PLA | 40.8 × 40.8 × 5.2 | 2.53 | 0.20 / 0 |
| [P08](stl/pla/P08-ventilated-esc-bridge.stl) | Ventilated ESC bridge | T02 | PLA | 44.0 × 24.0 × 7.1 | 1.69 | 0.20 / 0 |
| [P09](stl/pla/P09-battery-rail.stl) | Battery rail | T03 | PLA | 167.8 × 44.0 × 5.2 | 8.94 | 0.20 / 0 |
| [P10a](stl/pla/P10a-long-battery-front-stop.stl) | Long battery front stop | T02 | PLA | 4.0 × 32.0 × 5.3 | 0.75 | 0.20 / 3 |
| [P10b](stl/pla/P10b-long-battery-rear-stop.stl) | Long battery rear stop | T02 | PLA | 4.0 × 32.0 × 5.3 | 0.75 | 0.20 / 3 |
| [P11](stl/pla/P11-sliding-service-hatch.stl) | Sliding service hatch | T01 | PLA | 60.7 × 60.0 × 181.6 | 21.02 | 0.24 / 15 |
| [P12](stl/pla/P12-receiver-hatch-and-antenna-exit.stl) | Receiver hatch and antenna exit | T02 | PLA | 18.4 × 60.0 × 51.0 | 3.71 | 0.20 / 7 |
| [P13](stl/pla/P13-flexible-hatch-pin.stl) | Flexible hatch pin | T03 | PLA | 8.4 × 66.6 × 3.0 | 0.88 | 0.20 / 3 |
| [P14](stl/pla/P14-vented-tail-cone.stl) | Vented tail cone | T02 | PLA | 38.0 × 60.0 × 41.0 | 8.16 | 0.20 / 5 |
| [P15](stl/pla/P15-cross-pattern-firewall.stl) | Cross-pattern firewall | T02 | PLA | 37.0 × 38.0 × 6.2 | 5.16 | 0.20 / 0 |
| [P16L](stl/pla/P16L-front-splice-key-left.stl) | Front splice key left | T03 | PLA | 7.0 × 49.0 × 4.0 | 1.74 | 0.20 / 0 |
| [P16R](stl/pla/P16R-front-splice-key-right.stl) | Front splice key right | T03 | PLA | 7.0 × 49.0 × 4.0 | 1.74 | 0.20 / 0 |
| [P17L](stl/pla/P17L-rear-splice-key-left.stl) | Rear splice key left | T03 | PLA | 4.7 × 36.0 × 4.2 | 0.97 | 0.20 / 3 |
| [P17R](stl/pla/P17R-rear-splice-key-right.stl) | Rear splice key right | T03 | PLA | 4.7 × 36.0 × 4.2 | 0.97 | 0.20 / 3 |
| [P18L](stl/pla/P18L-servo-cassette-left.stl) | Servo cassette left | T02 | PLA | 37.4 × 60.6 × 13.0 | 3.04 | 0.20 / 0 |
| [P18R](stl/pla/P18R-servo-cassette-right.stl) | Servo cassette right | T02 | PLA | 37.4 × 60.6 × 13.0 | 3.05 | 0.20 / 0 |
| [P19L](stl/pla/P19L-control-horn-left.stl) | Control horn left | T02 | PLA | 23.7 × 19.4 × 5.7 | 0.45 | 0.20 / 0 |
| [P19R](stl/pla/P19R-control-horn-right.stl) | Control horn right | T02 | PLA | 23.7 × 19.4 × 5.7 | 0.45 | 0.20 / 0 |
| [P20](stl/pla/P20-skid-cross-brace.stl) | Skid cross brace | T03 / T00 | PLA | 70.7 × 8.4 × 2.4 | 1.01 | 0.20 / 0 |
| [P21](stl/pla/P21-skid-retaining-pin.stl) | Skid retaining pin | T03 / T00 | PLA | 50.2 × 7.8 × 2.8 | 0.58 | 0.20 / 3 |
| [PT01](stl/pan-tilt/PT01-reinforced-service-hatch.stl) | Reinforced service hatch | PT-A | PLA | 60.7 × 60.0 × 181.6 | 21.86 | 0.24 / 15 |
| [PT02](stl/pan-tilt/PT02-pan-servo-mount.stl) | Pan servo mount | PT-B | PLA | 46.4 × 32.4 × 18.3 | 5.50 | 0.20 / 4 |
| [PT03](stl/pan-tilt/PT03-pan-platform-and-tilt-mount.stl) | Pan platform and tilt mount | PT-B | PLA | 40.2 × 34.1 × 24.5 | 4.67 | 0.20 / 4 |
| [PT04](stl/pan-tilt/PT04-camera-cradle.stl) | Camera cradle | PT-B | PLA | 27.4 × 24.2 × 15.9 | 2.06 | 0.20 / 4 |
| [PT05](stl/pan-tilt/PT05-vented-nose-blank.stl) | Vented nose blank | PT-B | PLA | 19.0 × 19.0 × 7.1 | 1.03 | 0.20 / 4 |
| [W01L](stl/lw-pla/W01L-inboard-panel-left.stl) | Inboard panel left | T04 | Hyper LW-PLA | 171.4 × 156.0 × 148.7 | 21.71 | 0.24 / 5 |
| [W01R](stl/lw-pla/W01R-inboard-panel-right.stl) | Inboard panel right | T04 | Hyper LW-PLA | 171.4 × 156.0 × 148.7 | 21.66 | 0.24 / 5 |
| [W02L](stl/lw-pla/W02L-outboard-panel-left.stl) | Outboard panel left | T05 | Hyper LW-PLA | 139.8 × 122.7 × 210.0 | 15.57 | 0.24 / 5 |
| [W02R](stl/lw-pla/W02R-outboard-panel-right.stl) | Outboard panel right | T05 | Hyper LW-PLA | 139.8 × 122.7 × 210.0 | 15.57 | 0.24 / 5 |
| [W03L](stl/lw-pla/W03L-ribbed-elevon-left.stl) | Ribbed elevon left | T06 | Hyper LW-PLA | 77.9 × 22.8 × 206.1 | 4.10 | 0.20 / 15 |
| [W03R](stl/lw-pla/W03R-ribbed-elevon-right.stl) | Ribbed elevon right | T06 | Hyper LW-PLA | 77.9 × 22.8 × 206.1 | 4.10 | 0.20 / 15 |
| [W04L](stl/lw-pla/W04L-vertical-tip-fin-left.stl) | Vertical tip fin left | T07 | Hyper LW-PLA | 140.0 × 96.5 × 5.2 | 3.19 | 0.20 / 0 |
| [W04R](stl/lw-pla/W04R-vertical-tip-fin-right.stl) | Vertical tip fin right | T07 | Hyper LW-PLA | 140.0 × 96.5 × 5.2 | 3.19 | 0.20 / 0 |
