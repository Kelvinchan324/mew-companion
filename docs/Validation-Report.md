# Q20 Engineering Validation Report

**Date:** 1 January 2027 · **Revision:** `Q20` (non-destructive upgrade from `Q19`)  
**Policy:** A watertight STL mesh is **not** fabrication-ready. This report strictly separates (1) digital CAD checks, (2) real Bambu Studio P1S slicer checks, (3) analytical & software simulations, (4) physical bench tests still required, and (5) active blockers.

---

## 1. Digital CAD & Geometry Checks (Verified in Blender 5.1.1)

### 1.1 STL Mesh Hygiene
- **Q19 inherited STLs (`60` entries):** `0` non-manifold edges, `0` degenerate faces, `0` non-adjacent self-intersections (`Docs/Historical-Mesh-checks.txt`).
- **Q20 new/updated STLs (`11` files — `7` 100% 3D-printed structural parts + `4` test-print coupons):** All `11/11` passed reimport verification with `0` non-manifold edges, `0` degenerate faces, and `0` non-adjacent self-intersections (`Q20/q20_cad_audit.json`):

| Q20 STL File | Size (mm) | Volume (cm³) | P1S Sliced (Flat PETG 5w/40%) | Non-Manifold / Deg / Self-Int |
| :--- | :---: | :---: | :---: | :---: |
| `Q20-Fit-Gauge-Coupon.stl` | `78.0 × 30.0 × 13.2` | `14.40` | `9.1 g` · `19.3 min` (`0` OOB) | `0 / 0 / 0` |
| `Q20-Head-Tab-Test-Front.stl` | `17.82 × 16.0 × 28.0` | `2.27` | `2.0 g` · `7.6 min` (`0` OOB) | `0 / 0 / 0` |
| `Q20-Head-Tab-Test-Rear.stl` | `18.10 × 15.55 × 28.0` | `2.07` | `2.0 g` · `7.4 min` (`0` OOB) | `0 / 0 / 0` |
| `Q20-Eye-Socket-Coupon-Xminus.stl` | `52.0 × 39.58 × 70.0` | `10.40` | `10.7 g` · `40.8 min` (`0` OOB) | `0 / 0 / 0` |
| `Q20-Printed-Spine-1.stl` | `63.0 × 43.5 × 238.0` | `129.02` | `111.4 g` · `4.03 h` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Spine-2.stl` | `63.0 × 43.5 × 232.0` | `141.02` | `117.3 g` · `4.06 h` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Spine-3.stl` | `63.0 × 52.0 × 226.0` | `142.45` | `121.7 g` · `4.42 h` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Upper-Saddle.stl` | `92.0 × 73.9 × 36.2` | `43.63` | `44.6 g` · `2.00 h` (`0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Ballast-Base-Front.stl` | `248.0 × 154.1 × 14.0` | `281.93` | `146.2 g` · `4.20 h` (`0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Ballast-Base-Rear.stl` | `240.5 × 152.1 × 36.0` | `251.38` | `135.7 g` · `3.93 h` (`0` warn) | `0 / 0 / 0` |
| `Q20-Dock-Retainer-Clip.stl` | `32.0 × 16.0 × 8.0` | `3.88` | `3.3 g` · `6.9 min` (`0` warn) | `0 / 0 / 0` |

### 1.2 Static Structural Interference Audit (12 Part Pairs — 100% 3D-Printed Spine)

| Part A | Part B | Min Clearance (mm) | Overlapping Tris | Status |
| :--- | :--- | :---: | :---: | :---: |
| `Q20 Printed Spine 1 / 2 / 3` | `Spine cloud 1 / 2 / 3` | `2.60` / `2.60` / `2.60` | `0` | PASS |
| `Q20 Printed Spine 1` | `Lab port` | `6.56` | `0` | PASS |
| `Q20 Printed Upper Saddle` | `Red canopy` | `1.70` | `0` | PASS |
| `Q20 Printed Upper Saddle` | `Upper band` / `Lamp outer carrier` / `Diffuser` | `5.72` / `1.50` / `10.30` | `0` | PASS |
| `Q20 Printed Ballast Base Front` | `Ball foot` / `Ball foot.001` | `81.34` / `81.34` | `0` | PASS (feet 100% exposed) |
| `Q20 Printed Ballast Base Rear` | `Dock armor.003` / `Dock armor.004` | `22.60` / `22.60` | `0` | PASS |

### 1.3 3-Axis Digital Twin Kinematic Sweep (`125` Combined Poses)
Swept `01 Pitch X ∈ [-8°, -4°, 0°, +4°, +8°]`, `02 Yaw Z ∈ [-25°, -12.5°, 0°, +12.5°, +25°]`, `03 Roll Y ∈ [-7°, -3.5°, 0°, +3.5°, +7°]` with the **Q19 pin-tabbed `Face-shell` & `Rear-shell`** and **full Q20 reinforcement hardware** installed:

- **Total dynamic collisions:** **`0`** across all `125` poses.
- **Minimum dynamic clearances:**
  - Moving head vs `Seated body`: **`3.03 mm`** at `(p=+8°, y=-25°, r=+7°, Face-shell)` *(closest dynamic clearance — verify physical print margin at chin/collar!)*
  - Moving head vs `Spine cloud 3`: **`21.91 mm`** at `(p=+8°, y=+25°, r=+7°, Rear-shell)`
  - Moving head vs `Spine cloud 2`: **`23.72 mm`** at `(p=+8°, y=+25°, r=+7°, Rear-shell)`
  - Moving head vs `Lamp opal diffuser`: **`28.21 mm`** at `(p=-8°, y=+25°, r=+7°, Face-shell)`
  - Moving head vs `Lamp outer carrier`: **`36.78 mm`** at `(p=+4°, y=+25°, r=+7°, Face-shell)`
  - Moving head vs `Q20 2020 Spine Extrusion`: **`54.89 mm`** at `(p=+8°, y=+25°, r=+7°, Rear-shell)`
  - Moving head vs `Q20 Upper Lamp Bracket`: **`57.97 mm`** at `(p=+8°, y=+25°, r=+7°, Face-shell)`
  - Moving head (incl. Q19 internal locating tabs) vs neck internals (`01 HD1910`, `08 neck_pitch`, `Pitch bridge`, 27 corner poses): **`18.08 mm`** (`Pitch bridge`).

---

## 2. Real Bambu Studio P1S Slicing Checks (Not Bounding-Box Estimates!)

All four large Q19 parts, the entire 13-part Q20 First Test-Print Kit, and all 6 new Q20 reinforcement parts were sliced with **`Bambu Studio`** using flattened official **`Bambu Lab P1S 0.4 nozzle`** (`256 × 256 × 250 mm`, `bed_exclude_area: 0..18 × 0..28 mm`, `extruder_offset: [0, 2]`) and `Textured PEI Plate` profiles, and the exported `plate_1.gcode` extrusion paths were parsed for actual X/Y bounds:

- **Critical catch #1 (Out-of-bed brim on large rings):** Because P1S's `extruder_offset: [0, 2]` shifts centered prints `-2 mm` in Y, a **`5 mm` outer brim** causes **out-of-bed extrusions** on:
  - `Lower band.stl` (`250.4 × 244.8 mm`): **`3` OOB hits at `Y = -0.37 mm`** → **Use Inner brim only (5 mm) or ≤ 2 mm outer brim (`0` OOB, `X [1.58, 254.42]`, `Y [2.37, 249.46]`)**.
  - `Lamp outer carrier.stl` (`246.0 × 246.0 mm`, PETG): **`16` OOB hits at `Y = -0.92 mm`** → **Use Inner brim only (5 mm) or no brim on clean Textured PEI (`0` OOB, `X [5.23, 250.77]`, `Y [3.23, 248.77]`)**.
  - `Seat deck.stl` (`245.6 × 240.2 mm`): `5 mm` outer brim leaves only `0.76 mm` X margin → **Use no brim or ≤ 3 mm outer brim**.
  - `Lower bowl.stl` (`246.0 × 240.4 mm`): **PASSES** even with `5 mm` outer brim (`0` OOB) due to its narrower spherical bottom footprint (`61..195 mm`).
  - All 4 circular large parts had **`0` cutter exclusion-zone hits**.
- **Critical catch #2 (Curved eye layer supports):** Slicing `Eye-Blue-Xminus.stl` and `Eye-Glint-Xminus.stl` at `0.12 mm Fine` with `Tree (auto)` produced unsupported overhang warnings (`1` and `2` regions). Switching to **`Normal (auto)` (`35°` threshold)** resolved all warnings (`0` warnings, `2.4 g / 11.1 min` and `0.5 g / 2.1 min`).
- **Critical catch #3 (Q20 Test-Print Kit & Reinforcement Parts):** All `10` new Q20 STLs sliced cleanly (`rc = 0`, `0` exclusion hits, `0` OOB hits). `Q20-Rear-spine-3-Reinforced.stl` and `Q20-Spine-Clamp.stl` require supports enabled (`Tree`/`Normal`) as expected for their overhanging lip/cable loops.

---

## 3. Analytical & Software Simulation Results

| Domain | Method | Result | Interpretation |
| :--- | :--- | :--- | :--- |
| **Cantilever Spine Stiffness (100% 3D-Printed)** | Euler-Bernoulli beam (`L = 622 mm`, `arm = 163.4 mm`, `20×38 mm` box-spar `I = 91,095 mm⁴` = `62.5×` Q19, printed **flat on bed**) | Nominal (`0.65 kg`): **`0.38 mm`** in PETG-CF (`99×` stiffer) or **`1.01 mm`** in PETG (`38×` stiffer) vs `37.9 mm` Q19. Design (`1.0 kg`): `0.59–1.55 mm`, `0.33 MPa` stress. | Eliminates `2020` metal extrusion while preserving high stiffness; **mandatory 72-hour weighted creep test** required because polymers creep under sustained load! |
| **Anti-Tip Stability** | Static CoM shift with 2-piece printed ballast base filled to `1.63 kg` (`282 g` PETG + `1.35 kg` wheel weights/coins) | Est. total mass `4.63 kg`; CoM height drops **`~300 -> 197.6 mm`**; static tipping angles **`26.5°` front / `38.4°` rear / `32.1°–42.8°` lateral**. | Exceeds 10°–15° desk-lamp stability criteria by > 2× with zero metal fabrication (pending physical tilt test). |
| **Head Pitch Torque Budget** | Real sliced head mass (`513 g` incl. 2× servos, 3× bearings, eyes, shells) @ `53 mm` CoM height | Balanced at `±8°`: **`0.38 kg·cm`**; with `15 mm` forward CoM offset: **`1.15 kg·cm`** vs HD-1910 **`3.0 / 3.7 kg·cm`** rated continuous (`12 / 15 kg·cm` stall). | Adequate analytical margin **only if** bearing friction is low and shells are balanced; real print weight & friction must be bench-measured. |
| **Companion Software** | `py -3 test_mew.py` & `py -3 mew.py` in `Factory20/Companion/` | **`8/8` unit tests OK (`0.081 s`)**; `demo-q20.jsonl` (`11` transitions); `calibration.example.json` confirmed `bench_verified: false`. | Hardware-free logic verified; powered servo output remains strictly disabled. |

---

## 4. Physical Bench Tests Still Required (Mandatory Before Power-On or Overhead Use)

1. **Test-Print Tolerance Verification:** Print `Factory20/Test-Print-Kit/` (`13` parts, `70.1 g`) and measure real caliper fits for `688-ZZ`, `16 × 22 × 4` bearings, `1.75 mm` filament dowels, head tabs, and 4-layer eye stack.
2. **Unpowered Neck Friction & Harness Travel Test:** Assemble 3-axis neck with real HD-1910 servos, horns, bearings, and routed AMP 2.0 cables (power OFF); verify zero binding, zero wire snag, and full physical travel beyond software limits.
3. **Real Head Mass, CoM & Holding-Torque Test:** Weigh the actual assembled head shells + servos + eyes; verify pitch torque demand stays well below `3.0 kg·cm` rated continuous torque.
4. **Electronics Bench Bring-Up (Out of Enclosure):** Test Radxa ZERO 3W + Microduck HAT + IMX219 CSI camera + VL53L5CX ToF + microphone on the bench (`python mew.py --live` without `--arm`) and verify `python mew.py --read local.json` telemetry before placing inside `Lab port`.
5. **Lamp 60-Minute Thermal Soak & Camera Banding Check:** Run the 12 V COB lamp at 100% brightness off the robot for 60 minutes; log spreader, carrier, collar, and canopy temperatures; check IMX219 live preview for PWM dimmer banding.
6. **Structural Load, Deflection & Desk Tilt Test:** Assemble the `2020` spine + `4 mm` steel plate + `3 mm` upper bracket; verify actual tip deflection under 1.5× overhead weight and confirm ≥ 20° desk tilt stability on silicone pads before attaching the overhead canopy over Mew.
7. **Supervised Cutoff & Single-Axis Calibration:** Only after Tests 1–6 pass, verify the physical DC power cutoff switch, measure per-axis tick limits without wrapping zero, and test slowly on a supported rig.

---

## 5. Active Blockers (Do Not Buy Hardware or Power Actuators Until Resolved)

| # | Blocker | Severity | Resolution Path |
| :---: | :--- | :---: | :--- |
| **B1** | **Microduck Robot HAT revision & bottom connector clearance:** CAD models bare `65 × 30 × 1.4` proxy with only **`3.3 mm`** below bus connector envelopes to `Lab port` bottom (`Z = -236`). Feetech vs Dynamixel revision, GPIO stack height (`12.2 mm`), and 5 V buck capability are unverified. | **HIGH** | Obtain exact vendor schematic/mechanical drawing for the Feetech-compatible Microduck HAT before ordering HAT, spacers, or power supply. |
| **B2** | **HD-1910 AMP 2.0 cable-exit clearance:** Servo CAD blocks (`34 × 20 × 23`) omit the 3-pin AMP 2.0 plug + cable bend radius (`02 HD1910` has only `4.60 mm` clearance to `Mew roll cradle`). | **HIGH** | Verify exact HD-1910-C001 cable exit face/connector depth on vendor drawing or 1 sample unit before printing final `Mew roll cradle`. |
| **B3** | **VL53L5CX populated board depth & cable exit:** CAD pocket (`16.4 × 10.4`) uses a `1.2 mm` bare-PCB proxy; real populated breakout + JST-SH/headers needs `4–6 mm` rear clearance. | **MEDIUM** | Confirm tabless `15.8 × 10 mm` V2 module drawing and connector orientation before ordering. |
| **B4** | **IMX219 CSI FFC orientation & Radxa 22-pin bend:** Radxa ZERO 3W uses 22-pin 0.5 mm CSI vs Camera v2 15-pin 1.0 mm; bottom FFC bend inside `Button bezel` is unverified. | **MEDIUM** | Confirm 22-to-15 pin adapter pinout/contact side and bench-test preview on Radxa ZERO 3W. |
| **B5** | **Long-term polymer creep on 3D-printed cantilever spine:** Even with `0.33 MPa` low bending stress, basic PLA creeps over months near a warm lamp. | **MEDIUM** | Print `Q20-Printed-Spine-1..3` & `Q20-Printed-Upper-Saddle` **flat on the P1S bed** in **PETG-CF, PETG, or ASA** (`5 walls, 40% gyroid`), run a **72-hour 1.0 kg hang creep test**, and keep a secondary safety tether attached. |
| **B6** | **Head shell service latch:** Q19/Q20 head uses two locating tabs + pins (`0.45 mm` seam) with no final snap/screw service latch yet. | **LOW** | Keep shells temporarily taped/clipped during bench testing; add magnetic or concealed M2.5 closure only after internal cable routing is finalized. |
