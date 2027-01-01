# Q20 Assembly & Mechanical Reinforcement Guide

**Revision:** `Q20` (1 January 2027) — builds directly on `Q19` without altering the visual silhouette, exposed pink feet, or single-colour (no-AMS) filament plan.

---

## 1. What Changed in Q20 (100% 3D-Printed Structural Spine — Zero 2020 Extrusion)

Q19 relied on three thin (`24 × 9 mm` web), upright-printed butt-jointed plastic spine sections (`Rear spine-1..3`) registered only with 1.75 mm filament pins — `37.9 mm` calculated tip deflection and unsafe layer-line tension under an overhead Poké Ball lamp (~`0.65–1.0 kg` at `163.4 mm` forward lever arm). Q20 replaces the spine with a **100% 3D-printed structural load path** designed specifically to print **FLAT on your Bambu Lab P1S bed** so continuous extruded fibers carry the bending load:

```
1.5 mm Aluminium Lamp Spreader (Z = 362..363.5)
   └─ 4× M3×10 + nyloc nuts + nylon insulating washers
100% 3D-Printed Upper Quick-Detach Saddle (Heat-rated PETG/ASA, 5 walls, 40% gyroid)
   └─ 4× M4×24 quick-detach bolts + hex nuts  ◄── 30-second mechanical disconnect
3-Piece Flat-Printed Deep Box-Spar Spine (20 × 38 mm, I = 91,095 mm⁴ — 62.5× Q19)
   • Q20-Printed-Spine-3 (226 mm, integral XT30 clip + cloud/cable ears)
   • 32 mm bolted lap joint (4× M4×24 bolts + hex nuts)
   • Q20-Printed-Spine-2 (232 mm, integral cloud/cable ears)
   • 32 mm bolted lap joint (4× M4×24 bolts + hex nuts)
   • Q20-Printed-Spine-1 (238 mm, integral cloud/cable ears + rear cable exit)
   └─ Gusseted receiver socket + 2× M4×50 cross-bolts
2-Piece 3D-Printed Weighted Ballast Base (6 pockets filled with ~1.35 kg wheel weights/coins/washers)
   └─ 6× Ø20 mm Silicone Anti-Slip Pads on desk
```

- **Print orientation rule (CRITICAL):** Print `Q20-Printed-Spine-1/2/3.stl` **FLAT ON THEIR SIDE** (`5 walls`, `40% gyroid infill`, **PETG-CF, PETG, or ASA** — do NOT print upright in basic PLA!). All 3 sections passed real Bambu Studio P1S flat-bed G-code checks (`0` exclusion hits, `0` out-of-bed hits, `0` warnings).
- **Exposed pink feet preserved:** `Q20-Printed-Ballast-Base-Front/Rear` sits `81.34 mm` clear below `Ball foot` / `Ball foot.001` (`248 mm` OD circle tucked inside the `366 mm` Dock).
- **Dock-to-Lab locking added:** Four `Q20-Dock-Retainer-Clip.stl` bridges bolt through the printed ballast base at `(±82, ±82)` via `4× M4 × 24` bolts, positively locking the Dock surround and Lab enclosure together.
- **Integral cloud & cable retention:** `Q20-Printed-Spine-1/2/3` include built-in rear cloud-retainer bars (`2.60 mm` clear of `Spine cloud 1–3`) with M3 retainer holes and separated left (`-X`, 12 V lamp) / right (`+X`, aux/service) snap-in cable loops!

---

## 2. Cable Routing & Removable Service Connection

1. **Physical circuit separation (mandatory):**
   - **12 V LED Lamp power lead (2-core flexible 22 AWG):** Exit the `1.5 mm` aluminium spreader through the bushed `6.5 mm` rear hole → pass through the `5.6 mm` spine bore (`Z = 373`) → plug into the **polarized XT30 quick-disconnect** snapped into **`Q20-Service-Disconnect-Clip.stl`** on the `2020` rear T-slot (`Z = 327 mm`, `6.01 mm` clear of `Spine cloud 3`) → route straight down the **LEFT (`-X`) snap-in cable loops** of the three `Q20-Spine-Clamp` brackets to the external inline dimmer and regulated 12 V DC adapter.
   - **Robot bus & sensor cables (5 V / 7.4 V):** Keep entirely inside the `Lab port`, `Fixed cloud support`, and neck cavity. Never tie 12 V lamp ground or positive to the Radxa ZERO 3W or Microduck Robot HAT.
   - **Optional aux/service lead:** Route down the **RIGHT (`+X`) snap-in cable loops** of the `Q20-Spine-Clamp` brackets if needed, keeping left/right channels physically separated across the `2020` extrusion.
2. **Removable overhead canopy servicing (30-second detach):**
   - Disconnect external 12 V lamp power at the wall/dimmer.
   - Unplug the **XT30 quick-disconnect** at `Z = 327 mm`.
   - Unhook the secondary safety tether from the `4.5 mm` eye on `Q20 Upper Lamp Bracket`.
   - Remove the **2× M5 × 12** rear quick-detach bolts (`Z = 350`, `Z = 364`) from the `2020` rear T-slot.
   - Lift the entire Poké Ball canopy + LED lamp assembly cleanly upward and off the robot.

---

## 3. Step-by-Step Build Sequence

### Stage 0 — First Test-Print Kit (Do This First!)
Complete `Test-Print-Kit/Test-Print-Checklist.md` (`13` parts, `70.1 g`, `4.4 h`). Do **not** purchase hardware or print large shells until bearing fits, dowel tolerances, head tabs, and eye layers pass physical dry-fit.

### Stage 1 — Bench-Test Electronics & Neck Mechanism (Unpowered First)
1. Confirm actual supplier drawings for HD-1910 servos, Microduck HAT (Feetech revision), Radxa ZERO 3W, IMX219 camera, and VL53L5CX ToF (`Docs/Q20-Hardware-BOM-Audit.md`).
2. Assemble `Mew pitch pedestal`, `08 neck_pitch`, `Pitch bridge` (`688-ZZ` bearing + `2× M3 × 16`), `09 yaw_roll_motion FT`, and `Mew roll cradle` (`3× 16 × 22 × 4` bearings) with **power OFF**. Verify smooth hand-driven sweep across all 3 axes and zero servo-cable pinching.
3. Run Companion hardware-free tests (`py -3 test_mew.py` in `Factory20/Companion/`) and live sensor-only preview (`--live`, NO `--arm`). Keep `bench_verified: false` until physical stops, holding torque, cutoff switch, and calibration ticks are measured on a supported bench rig.

### Stage 2 — 100% 3D-Printed Ballast Base, Dock & Deep Box-Spar Spine
1. Print `Q20-Printed-Ballast-Base-Front.stl` (`146.2 g`, `4.2 h`) and `Q20-Printed-Ballast-Base-Rear.stl` (`135.7 g`, `3.9 h`) in PETG (`4 walls, 25% gyroid`). Join front & rear halves with `2× M4 × 45` splice bolts at `X = ±88`, fill the 6 recessed ballast pockets with `~1.35 kg` of stick-on steel wheel weights, heavy washers, or coins (bonded cleanly with silicone/PVA so they never rattle), and attach `6×` silicone anti-slip pads to the underside.
2. Print `Q20-Printed-Spine-1.stl` (`111.4 g`), `Q20-Printed-Spine-2.stl` (`117.3 g`), and `Q20-Printed-Spine-3.stl` (`121.7 g`) **FLAT on the P1S bed** in **PETG-CF, PETG, or ASA** (`5 walls, 40% gyroid, tree supports`).
3. Bolt the 3 spine sections together at the two `32 mm` stepped lap joints using `8× M4 × 24` socket bolts + M4 hex nuts (`4` per joint). Seat the bottom of `Spine 1` into the gusseted socket of `Ballast Base Rear` and lock it with `2× M4 × 50` horizontal cross-bolts + hex nuts.
4. Assemble the four `Dock` quadrants, `8× Dock armor` panels (`16× M3 × 16`), seat `Lab port` on top, and lock both down to the printed ballast base using `4× Q20-Dock-Retainer-Clip` + `4× M4 × 28` bolts at `(±82, ±82)`.
5. Fit `Spine cloud 1–3` with `0.25 mm` nominal gaps and lightly engage the M3 nylon-tipped cloud retainers on the spine rear bars. Route the 12 V lamp lead down the left (`-X`) loops or the `8.4 × 8 mm` enclosed internal chase, snapped into the integral XT30 pocket on `Spine 3` (`Z = 327 mm`).

### Stage 3 — Lower Ball, Body, Head & Eye Stack
1. Print `Lower bowl`, `Seat deck`, and `Lower band` using the verified P1S brim rules in `Test-Print-Checklist.md` (**no 5 mm outer brim on `Lower band`!**).
2. Assemble `Camera plate`, `Button bezel`, `Button face`, `Ball foot` / `Ball pad` (preserving full exposure), `Ball arm`, and `Fixed cloud support` + `Seated body` (personal-use meshes).
3. Assemble the curved 4-layer eye stacks (`Eye-Rim`, `Eye-White`, `Eye-Blue`, `Eye-Glint`) onto `Face-shell` using `5 mm` filament guides. Dry-fit `Face-shell` + `Rear-shell` via the two internal head tabs (`8 mm` pins, `0.45 mm` seam). **Keep the head shells removable (tape/temporary clips — do NOT glue permanently)** until servo calibration and harness travel are fully verified!

### Stage 4 — Overhead Canopy Lamp, 72-Hour Creep Check & Bench Soak
1. Print `Q20-Printed-Upper-Saddle.stl` (`44.6 g`, `2.0 h`) in **heat-rated PETG, PETG-CF, or ASA** (`5 walls, 40% gyroid`).
2. Wire the 23 COB LED segments on the `1.5 mm` aluminium spreader per `Historical-Q15-Build-guide.md`. Check for shorts to the aluminium plate before applying 12 V.
3. Bolt `Q20-Printed-Upper-Saddle` to the top of the `1.5 mm` aluminium spreader using `4× M3 × 10` + nyloc nuts + **nylon insulating washers** at `(±40, -87)` and `(±18, -106)`.
4. Run a **60-minute bench thermal soak** of the lamp at 100% brightness off the robot (checking saddle & carrier temperature margin and IMX219 dimmer banding) AND a **72-hour 1.0 kg static hang creep check** on the bolted 3D-printed spine before mounting over Mew.
5. Slide `Q20-Printed-Upper-Saddle` into `Spine 3`'s top quick-detach lap seat (`4× M4 × 24` bolts + hex nuts), plug in the XT30 disconnect, attach the secondary safety tether to the saddle's `4.5 mm` lug, and run a gentle desk anti-tip test before display.

---

## Credits & Licensing

Independent fan prototype by Kelvin Chan. RinArtPoke-derived personal assets (`Seated body`, `Fixed cloud support`, `Lab port-1..4`) remain private for personal use only. The adapted neck fork and carrier (`08 neck_pitch.stl`, `09 yaw_roll_motion FT.stl`) build on [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by 机械行者Robo and Pollen Robotics under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
