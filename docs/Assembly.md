# Q20 Assembly & Cloud-Only Structural Guide

**Revision:** `Q20` (1 January 2027) — builds directly on `Q19` with **zero external rear spine** (pure white clouds + recessed wire channel at the back), preserving the front silhouette, 100% exposed pink feet, and single-colour (no-AMS) filament plan.

---

## 1. What Changed in Q20 (Pure Cloud-Only 3D-Printed Column — Zero External Spine, Zero 2020 Extrusion)

Q19 relied on three thin (`24 × 9 mm` web), upright-printed butt-jointed grey spine sections (`Rear spine-1..3`) pinned behind decorative clouds (`37.9 mm` calculated tip deflection and unsafe layer-line tension). Q20 **eliminates the external spine altogether** and turns the thick fluffy white cloud stack itself into a **100% 3D-printed structural column** reinforced internally by **dual concealed flat-printed PETG/PETG-CF spars**:

```
1.5 mm Aluminium Lamp Spreader (Z = 362..363.5)
   └─ 6× M3×10 + nyloc nuts + nylon insulating washers
Q20-Cloud-Upper-Hanger (130°-arc deep-ribbed cradle, 28 mm tall arch rib — 100% HIDDEN inside hollow pink canopy!)
   └─ 2× M4×35 vertical sandwich tie-bolts at (±42, -112) + 1× M4×24 rear neck lock bolt + safety tether lug
Q20-Cloud-Corbel-Bracket (Flat-printed PETG/PETG-CF — 100% HIDDEN inside Cloud 3's flared cloud corbel!)
   └─ Locks directly onto BOTH concealed Spar C bars (X = ±20) + cradles rear Poké Ball rim in compression!
3-Piece Solid White Cloud-Only Column (I = 423,176 mm⁴ — 290× Q19 stiffness)
   • Q20-Cloud-Column-3 (Z = 172..377.5 mm, 12×14 mm rear wire chase + hidden XT30 disconnect bay)
   • Q20-Cloud-Column-2 (Z = -36..172 mm, 12×14 mm rear wire chase)
   • Q20-Cloud-Column-1 (Z = -246..-36 mm, steps cleanly through the 92 mm Dock rear notch onto Ballast Base!)
   • Reinforced INSIDE by 2× (Spar A + Spar B + Spar C) — 10×10 mm PETG/PETG-CF bars
     printed FLAT on the P1S bed, staggered across BOTH seams (Z = -36 & Z = +172), AND
     anchored 10 mm deep inside molded sockets in Ballast Base Rear (Z = -256..-246)!
   └─ 2× M4×24 countersunk anchor bolts from underside of Ballast Base into Cloud 1 captive hex nuts
Flush 2-Piece 3D-Printed Weighted Ballast Base (14 mm thick — flush rear anchor tongue under Dock notch!)
   └─ 6 recessed pockets filled with ~1.35 kg wheel weights/coins/washers → 1.59 kg base
   └─ 6× Ø20 mm Silicone Anti-Slip Pads on desk (29.4°–44.1° static tip margin)
```

- **Zero external spine:** From every rear and side angle, you see **only fluffy white clouds** with a tidy `12 × 14 mm` vertical wire groove down the center back (`X = [-6, +6]`, `Y = [-190, -152]`).
- **Print orientation rule (CRITICAL):** Print `Q20-Cloud-Internal-Spar-A/B/C.stl` (`×2` each) **FLAT on the P1S bed** (`5 walls, 100% infill` in **PETG-CF, PETG, or ASA** — continuous fibers along the full length!) and print `Q20-Cloud-Column-1/2/3.stl` in **White PETG** (`4 walls, 20% gyroid` — avoid weak basic PLA under sustained cantilever load). All `10/10` cloud-only STLs passed real Bambu Studio P1S slicing with `0` warnings and `0` OOB/exclusion hits.
- **Exposed pink feet preserved:** `Q20-Printed-Ballast-Base-Front/Rear` sits `81.34 mm` clear below `Ball foot` / `Ball foot.001` (`248 mm` OD circle tucked flush inside the `366 mm` Dock).
- **Dock-to-Lab locking added:** Four `Q20-Dock-Retainer-Clip.stl` bridges bolt through the flush ballast base at `(±82, ±82)` via `4× M4 × 28` bolts, positively locking the Dock surround and Lab enclosure together.

---

## 2. Cable Routing & Removable Service Connection

1. **Physical circuit separation (mandatory):**
   - **12 V LED Lamp power lead (2-core flexible 22 AWG):** Exit the `1.5 mm` aluminium spreader through the bushed `6.5 mm` rear hole → drop into the **hidden XT30 quick-disconnect alcove** recessed inside the back of `Q20-Cloud-Column-3` (`Z = 312..340 mm`) → route cleanly straight down the **`12 × 14 mm` recessed rear cloud wire channel** (held in place with soft white wire-retention clips or white fabric tape if desired) to the external inline dimmer and regulated 12 V DC adapter.
   - **Robot bus & sensor cables (5 V / 7.4 V):** Keep entirely inside `Lab port`, `Fixed cloud support`, and the neck cavity. Never share ground or power between the 12 V lamp circuit and the Radxa ZERO 3W / Microduck Robot HAT.
2. **Removable overhead canopy servicing:**
   - Disconnect external 12 V lamp power at the wall/dimmer.
   - Unplug the **XT30 quick-disconnect** tucked in the rear Cloud 3 bay (`Z = 312..340 mm`).
   - Unhook the secondary safety tether from the `4.5 mm` lug on `Q20-Cloud-Upper-Hanger`.
   - Remove the `1× M4 × 24` horizontal lock bolt joining `Q20-Cloud-Upper-Hanger` to the top neck of `Q20-Cloud-Column-3`, and lift the Poké Ball canopy + LED lamp cleanly upward.

---

## 3. Step-by-Step Build Sequence

### Stage 0 — First Test-Print Kit (Do This First!)
Complete `cad/test-print-kit/Test-Print-Checklist.md` (`13` parts, `68.9 g`, `4.32 h`). Do **not** purchase hardware or print large shells until bearing fits, dowel tolerances, head tabs, and eye layers pass physical dry-fit.

### Stage 1 — Bench-Test Electronics & Neck Mechanism (Unpowered First)
1. Confirm actual supplier drawings for HD-1910 servos, Microduck HAT (Feetech revision), Radxa ZERO 3W, IMX219 camera, and VL53L5CX ToF (`docs/Hardware-BOM-Audit.md`).
2. Assemble `Mew pitch pedestal`, `08 neck_pitch`, `Pitch bridge` (`688-ZZ` bearing + `2× M3 × 16`), `09 yaw_roll_motion FT`, and `Mew roll cradle` (`3× 16 × 22 × 4` bearings) with **power OFF**. Verify smooth hand-driven sweep across all 3 axes and zero servo-cable pinching.
3. Run Companion hardware-free tests (`py -3 test_mew.py` in `software/`) and live sensor-only preview (`--live`, NO `--arm`). Keep `bench_verified: false` until physical stops, holding torque, cutoff switch, and calibration ticks are measured on a supported bench rig.

### Stage 2 — Flush Ballast Base, Dock & Cloud-Only Structural Column
1. Print `Q20-Printed-Ballast-Base-Front.stl` (`146.2 g`, `4.2 h`) and `Q20-Printed-Ballast-Base-Rear.stl` (`125.5 g`, `3.7 h` — includes flush rear anchor tongue with `2×` `10.4 × 10.4 × 10 mm` internal spar sockets and `2×` countersunk M4 anchor bores) in PETG (`4 walls, 25% gyroid`). Join front & rear halves with `2× M4 × 45` splice bolts at `X = ±88`, fill the 6 recessed ballast pockets with `~1.35 kg` of stick-on steel wheel weights, heavy washers, or coins (bonded cleanly with silicone/PVA so they never rattle), and attach `6×` silicone anti-slip pads to the underside.
2. Print `2× Q20-Cloud-Internal-Spar-A.stl` (`16.2 g` ea, `180 mm`), `2× Q20-Cloud-Internal-Spar-B.stl` (`18.9 g` ea, `210 mm`), and `2× Q20-Cloud-Internal-Spar-C.stl` (`20.2 g` ea, `225 mm`) **FLAT on the P1S bed** in **PETG-CF, PETG, or ASA** (`5 walls, 100% infill`).
3. Print `Q20-Cloud-Column-1.stl` (`352.5 g`, `11.5 h`), `Q20-Cloud-Column-2.stl` (`486.2 g`, `16.0 h`), and `Q20-Cloud-Column-3.stl` (`452.8 g`, `14.9 h`) in **White PETG** (`4 walls, 20% gyroid, Tree auto supports`).
4. Dry-fit the dual internal spars (`Spar A` dropping `10 mm` deep into `Ballast Base Rear`'s molded sockets, `Spar B` bridging the Cloud 1→2 seam at `Z = -36 mm`, `Spar C` bridging the Cloud 2→3 seam at `Z = +172 mm`) inside the two concealed `10.4 × 10.4 mm` internal channels (`X = ±20, Y = -162.5`). Once alignment is confirmed, structurally bond the spars inside the cloud channels and bond the Cloud 1→2 and Cloud 2→3 mating faces with two-part structural epoxy (clamped straight while curing).
5. Assemble the four `Dock` quadrants, `8× Dock armor` panels (`16× M3 × 16`), seat `Lab port` on top, and lock both down to the flush ballast base using `4× Q20-Dock-Retainer-Clip` + `4× M4 × 28` bolts at `(±82, ±82)`. Drop the bonded cloud column straight into the `92 mm` rear Dock bay (`0.80 mm` clear of Dock notch, `2.35 mm` clear of `Lab port`, `9.16 mm` clear of rear Dock armor), seat both internal `Spar A` tails `10 mm` deep into `Ballast Base Rear`, and clamp `Cloud Column 1` down from underneath with `2× M4 × 24` countersunk anchor bolts into the two captive M4 hex-nut slots at `(±30.5, -166)`.

### Stage 3 — Lower Ball, Body, Head & Eye Stack
1. Print `Lower bowl`, `Seat deck`, and `Lower band` using the verified P1S brim rules in `Test-Print-Checklist.md` (**no 5 mm outer brim on `Lower band`!**).
2. Assemble `Camera plate`, `Button bezel`, `Button face`, `Ball foot` / `Ball pad` (preserving 100% exposure), `Ball arm`, and `Fixed cloud support` + `Seated body` (personal-use meshes).
3. Assemble the curved 4-layer eye stacks (`Eye-Rim`, `Eye-White`, `Eye-Blue`, `Eye-Glint`) onto `Face-shell` using `5 mm` filament guides. Dry-fit `Face-shell` + `Rear-shell` via the two internal head tabs (`8 mm` pins, `0.45 mm` seam). **Keep the head shells removable (tape/temporary clips — do NOT glue permanently)** until servo calibration and harness travel are fully verified!

### Stage 4 — Triple-Reinforced Canopy Cradle, 72-Hour Creep Check & Bench Soak
1. Print `Q20-Cloud-Upper-Hanger.stl` (`88.6 g`, `2.96 h`) and `Q20-Cloud-Corbel-Bracket.stl` (`28.1 g`, `54.8 min`) **FLAT on the P1S bed** in **heat-rated PETG, PETG-CF, or ASA** (`5 walls, 40% gyroid`).
2. Wire the 23 COB LED segments on the `1.5 mm` aluminium spreader per `docs/Assembly-Q19.md`. Check for shorts to the aluminium plate before applying 12 V.
3. Bolt `Q20-Cloud-Upper-Hanger` (`130°`-arc deep-ribbed cradle) to the top of the `1.5 mm` aluminium spreader using `6× M3 × 10` + nyloc nuts + **nylon insulating washers** at `(±18, -106)`, `(±40, -87)`, and `(±82, -58)` — stays **100% hidden inside the hollow pink canopy** (`2.51 mm` clear of `Red canopy`).
4. Drop `Q20-Cloud-Corbel-Bracket` into its recessed seat inside the top of `Q20-Cloud-Column-3`'s flared cloud corbel so both `Spar C` bars (`X = ±20`) pass straight up through its `10.4 × 10.4 mm` locking sockets (epoxy-bonded).
5. Run a **60-minute bench thermal soak** of the lamp at 100% brightness off the robot (checking hanger, corbel & carrier temperature margin and IMX219 dimmer banding) AND a **72-hour 1.0 kg static hang creep check** on the bonded cloud-only column before mounting over Mew.
6. Seat the Poké Ball canopy assembly squarely onto the cloud corbel cradle, drive the `2× M4 × 35` vertical sandwich tie-bolts from underneath the corbel at `(±42, -112)` straight up into the captive hex pockets of `Q20-Cloud-Upper-Hanger` (passing `3.7 mm` outside the opal diffuser ring), lock the rear tongue with `1× M4 × 24`, plug in the XT30 quick-disconnect in the Cloud 3 rear bay, route the 12 V cable down the `12 × 14 mm` rear chase, attach the secondary safety tether to the arch-rib eye, and run a gentle desk anti-tip test before display.

---

## Credits & Licensing

Independent fan prototype by Kelvin Chan. RinArtPoke-derived personal assets (`Seated body`, `Fixed cloud support`, `Lab port-1..4`) remain private for personal use only. The adapted neck fork and carrier (`08 neck_pitch.stl`, `09 yaw_roll_motion FT.stl`) build on [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by 机械行者Robo and Pollen Robotics under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
