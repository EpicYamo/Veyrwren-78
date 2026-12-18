# Convert to a two-servo FPV camera

[Project](../README.md) · [Fixed camera](FIXED-CAMERA.md) · [Illustrated assembly](BUILD.md#step-26) · [Electrical checks](BUILD.md#step-28)

![Optional camera on the reinforced service hatch](images/pan-tilt.png)

The conversion moves the same analog Ratel 2 to the top of the fuselage. PT05 closes the empty fork while keeping the vents open. The original wing controls remain in place. Add two SG90 Analog servos, a suitable regulated supply and two independent control channels.

## Print only what changes

| Order | File | Contents | Trial settings | Trial consumption |
| --- | --- | --- | --- | --- |
| 1 | [PT-B](../print/plates/PT-B-mechanism.3mf) | PT02 base, PT03 rotating platform, PT04 cradle, PT05 blank | PLA, 0.20 mm, 4 mm brim | 13.25 g, 1 h 21 min |
| 2 | [PT-A](../print/plates/PT-A-hatch.3mf) | PT01 reinforced hatch | PLA, 0.24 mm, 15 mm inner and outer brim | 21.85 g, 1 h 32 min |

Check real servo dimensions and arm spacing on PT-B before printing PT-A. Use the [PT presets](../print/Veyrwren-78-PrusaSlicer.ini). Preview the keeper ramps near Z39 and Z113. Do not add supports inside the tray retainers.

**Existing build.** Set P11 aside and keep P01, P02, P12 and P13. Save the original camera screws. The conversion plates consume about 35.1 g of filament. The installed change is about 37.6 g with servos and wires after subtracting the displaced parts. Add your own controller and regulator masses.

**New build.** Follow the [fixed print plan](FIXED-CAMERA.md#what-to-print). To save P11, open T01 and remove only P11 in the slicer. Keep P02 on its original face and inspect the new brim. The [individual P02](../print/stl/pla/P02-fuselage-and-four-t-slots.stl) is also available. Use PT01 in place of P11.

## Assemble with the propeller removed

<p><img src="images/pt-hatch.png" width="31%" alt="Pan servo in PT02"> <img src="images/pt-exploded.png" width="31%" alt="Tilt servo and rotating deck"> <img src="images/pt-cradle.png" width="31%" alt="Camera and cradle"></p>

1. Centre each servo electrically, then disconnect power. Check ear spacing and arm hole radii against [the hardware list](BUILD.md#step-26). Reserve the two original spline screws.
2. Install PT05 with its flat face forward. Attach PT02 to PT01 from underneath. The lower servo shaft points aft. Keep all screw tips away from the battery.
3. Mount the arm under PT03 pointing aft. Seat it on the spline, secure the centre screw through the access hole and fit the second servo from the left. Its output faces left.
4. Fasten the camera in PT04 with the long lug to the right. Attach the cradle to the tilt arm. Leave a loose service loop through the rear left slot. See [fasteners and arm direction](BUILD.md#step-27).
5. Use two ordinary transmitter controls first. Start with a narrow range and slowly approach the endpoints. Check cable drag, screw clearance, gear noise, voltage drop, video dropouts and the supply under simultaneous movement of all four servos. Never connect a 3S pack directly to an SG90.
6. Check neutral at 0° pan and +17.5° tilt. The [digital test](VERIFICATION.md#what-the-geometry-check-covered) sampled ±45° pan and −10° to +35° tilt. Those angles describe geometry. Set physical endpoints to match your actual hardware.

## Future head tracking

A supported IMU and processor on the goggles feed yaw and pitch through a compatible trainer input, radio and receiver. Map two independent outputs on the flight controller. Provide recentring and a return to forward view on loss of tracker data. Verify that camera commands cannot operate throttle or elevons. An MPU-9250 alone cannot supply this signal chain. No firmware or flight-controller pin map is included.

## Recheck the aircraft

With 3S 1800 mAh and SG90 flight servos, begin the balance check at detent 8 for light foam or 6 for denser foam. The light 850 mAh example runs out of adjustment. Check [the sight lines and balance](BUILD.md#step-29) with all hardware fitted. The raised camera is more exposed in a rollover. Return to the [nose installation](FIXED-CAMERA.md) by restoring P11 and the camera in P01.
