# Q20 Assembly & Mechanical Reinforcement Guide

**Revision:** `Q20` (1 January 2027) — builds directly on `Q19` without altering the visual silhouette, exposed pink feet, or single-colour (no-AMS) filament plan.

---

## 1. What Changed in Q20 (Structural Priority)

Q19 relied on three butt-jointed plastic spine sections (`Rear spine-1..3`) registered with 1.75 mm filament pins — zero structural bending capacity for a cantilevered overhead Poké Ball lamp (~`0.65–1.0 kg` at `163.4 mm` forward lever arm). Q20 adds a **100% continuous metal-to-metal load path** hidden directly behind the plastic spine and beneath the dock:

```
1.5 mm Aluminium Lamp Spreader (Z = 362..363.5)
   └─ 4× M3×10 + nyloc nuts + nylon insulating washers
3 mm Bent Metal Upper Quick-Detach Bracket (Z = 342..379.5)
   └─ 2× M5×12 quick-detach socket bolts + T-nuts  ◄── 30-second mechanical disconnect
Continuous 2020 Aluminium T-Slot Extrusion (20 × 20 × 622 mm, Z = -246..+376, Y = -174..-154)
   └─ 2× 2020 Cast Corner Gussets + 1× M5×16 countersunk center bolt
4 mm Laser-Cut Steel Base Anchor & Ballast Plate (~1.63 kg, Z = -250..-246)
   └─ 6× Ø20 mm Silicone Anti-Slip Pads on desk
```

- **Exposed pink feet preserved:** `Q20 Steel Base Anchor Plate` sits `81.34 mm` clear below `Ball foot` / `Ball foot.001` and stays inside the `366 mm` Dock footprint (`270 mm` OD circle + `64 mm` rear tongue to `Y = -182 mm`).
- **Dock-to-Lab locking added:** Four `Q20-Dock-Retainer-Clip.stl` bridges bolt through the steel base plate at `(±82, ±82)` via `4× M4 × 18` countersunk screws, positively locking the Dock surround and Lab enclosure together so lifting the unit does not separate them.
- **Mechanical cloud & spine retention:** `Q20-Rear-spine-1/2/3-Reinforced.stl` bolt directly to the `2020` front T-slot (`5× M4 × 14` pan-head screws inside the wire chase), and three `Q20-Spine-Clamp.stl` saddles bolt to the `2020` rear T-slot at `Z = -85, +105, +265 mm` with `M3` cloud-retainer bosses (`4.64–4.68 mm` clear of `Spine cloud 1–3`).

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

### Stage 2 — Base Anchor, Dock & Continuous Metal Spine
1. Deburr and coat `Q20-Base-Anchor-Plate-4mm.dxf` (`4 mm` steel). Bond `6×` silicone anti-slip pads to the underside perimeter (ensuring underside countersunk M5/M4 screw heads stay recessed above the desk).
2. Bolt the `622 mm` `2020` aluminium extrusion vertically onto the rear tongue at `(0, -164)` using `1× M5 × 16` countersunk bolt into the tapped extrusion center bore + `2×` cast `2020` corner L-brackets (`X = ±20`).
3. Assemble the four `Dock` quadrants (`Dock quadrant` ×2, `Dock mirrored quadrant` ×2), bolt `8× Dock armor` panels (`16× M3 × 16` button-head from below), bond coral/cyan stripes and silver caps, seat `Lab port` on top, and lock both down to the steel base plate using `4× Q20-Dock-Retainer-Clip` + `4× M4 × 18` countersunk bolts at `(±82, ±82)`.
4. Stack `Q20-Rear-spine-1/2/3-Reinforced.stl` with `1.75 mm` registration pins (`Alignment-Q20.csv`) and bolt each section into the `2020` front T-slot (`5× M4 × 14` pan-head + T-nuts).
5. Install the `3× Q20-Spine-Clamp` saddles at `Z = -85, +105, +265 mm` and `Q20-Service-Disconnect-Clip` at `Z = 327 mm` onto the `2020` rear T-slot (`M5 × 10` + T-nuts). Fit `Spine cloud 1–3` with `0.25 mm` nominal gaps and lightly engage the M3 nylon-tipped cloud retainers.

### Stage 3 — Lower Ball, Body, Head & Eye Stack
1. Print `Lower bowl`, `Seat deck`, and `Lower band` using the verified P1S brim rules in `Test-Print-Checklist.md` (**no 5 mm outer brim on `Lower band`!**).
2. Assemble `Camera plate`, `Button bezel`, `Button face`, `Ball foot` / `Ball pad` (preserving full exposure), `Ball arm`, and `Fixed cloud support` + `Seated body` (personal-use meshes).
3. Assemble the curved 4-layer eye stacks (`Eye-Rim`, `Eye-White`, `Eye-Blue`, `Eye-Glint`) onto `Face-shell` using `5 mm` filament guides. Dry-fit `Face-shell` + `Rear-shell` via the two internal head tabs (`8 mm` pins, `0.45 mm` seam). **Keep the head shells removable (tape/temporary clips — do NOT glue permanently)** until servo calibration and harness travel are fully verified!

### Stage 4 — Overhead Canopy Lamp & Bench Soak Test
1. Wire the 23 COB LED segments on the `1.5 mm` aluminium spreader per `Docs/Historical-Q15-Build-guide.md`. Check for shorts to the aluminium plate before applying 12 V.
2. Bolt `Q20 Upper Lamp Bracket` (`3 mm` bent metal) to the top of the `1.5 mm` aluminium spreader using `4× M3 × 10` + nyloc nuts + **nylon insulating washers** at `(±40, -87)` and `(±18, -106)`.
3. Run a **60-minute bench thermal soak** of the lamp at 100% brightness off the robot before mounting. Check carrier/collar softening, dimmer camera banding, and diffuser expansion.
4. Mount the canopy onto the `2020` extrusion (`2× M5 × 12` quick-detach bolts), plug in the XT30 disconnect, attach the secondary safety tether, and perform a **gentle desk anti-tip test** before unattended display.

---

## Credits & Licensing

Independent fan prototype by Kelvin Chan. RinArtPoke-derived personal assets (`Seated body`, `Fixed cloud support`, `Lab port-1..4`) remain private for personal use only. The adapted neck fork and carrier (`08 neck_pitch.stl`, `09 yaw_roll_motion FT.stl`) build on [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by 机械行者Robo and Pollen Robotics under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
