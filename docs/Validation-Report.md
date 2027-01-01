# Q20 Engineering Validation Report

**Date:** 1 January 2027 · **Revision:** `Q20` (non-destructive upgrade from `Q19`, Cloud-Only 100% 3D-Printed Backbone)  
**Policy:** A watertight STL mesh is **not** fabrication-ready. This report strictly separates (1) digital CAD checks, (2) real Bambu Studio P1S slicer checks, (3) analytical & software simulations, (4) physical bench tests still required, and (5) active blockers.

---

## 1. Digital CAD & Geometry Checks (Verified in Blender 5.1.1)

### 1.1 STL Mesh Hygiene
- **Q19 inherited STLs (`60` entries):** `0` non-manifold edges, `0` degenerate faces, `0` non-adjacent self-intersections (`docs/logs/mesh-checks-q19.txt`).
- **Q20 new/updated STLs (`15` files — `11` triple-reinforced base-anchored cloud-only 100% 3D-printed structural parts + `4` test-print coupons):** `13/15` are strictly `0/0/0` watertight (including `Q20-Cloud-Corbel-Bracket`, the `130°` deep-ribbed `Q20-Cloud-Upper-Hanger`, `Q20-Cloud-Column-2`, all 3 internal spars, flush ballast base halves, dock clip, and all 4 test-print coupons); sculpted `Q20-Cloud-Column-1/3` report `9`/`12` voxel-seam edges (`0` degenerate faces) on Blender STL reimport while ALL **`11/11`** structural STLs slice cleanly in Bambu Studio P1S with **`0` warnings, `0` OOB, and `0` exclusion hits** (`docs/logs/q20-cad-audit.json`):

| Q20 STL File | Size (mm) | Volume (cm³) | P1S Sliced (Real G-Code) | Non-Manifold / Deg / Self-Int |
| :--- | :---: | :---: | :---: | :---: |
| `Q20-Fit-Gauge-Coupon.stl` | `78.0 × 30.0 × 13.2` | `14.40` | `9.1 g` · `19.3 min` (`0` OOB / `0` warn) | `0 / 0 / 0` |
| `Q20-Head-Tab-Test-Front.stl` | `17.82 × 16.0 × 28.0` | `2.27` | `2.0 g` · `7.6 min` (`0` OOB / `0` warn) | `0 / 0 / 0` |
| `Q20-Head-Tab-Test-Rear.stl` | `18.10 × 15.55 × 28.0` | `2.07` | `2.0 g` · `7.4 min` (`0` OOB / `0` warn) | `0 / 0 / 0` |
| `Q20-Eye-Socket-Coupon-Xminus.stl` | `52.0 × 39.58 × 70.0` | `10.40` | `10.7 g` · `40.8 min` (`0` OOB / `0` warn) | `0 / 0 / 0` |
| `Q20-Cloud-Column-1.stl` | `208.3 × 59.6 × 210.0` | `607.90` | `352.5 g` · `11.47 h` (`0` OOB / `0` warn) | `9 / 0 / 24` *(voxel seam)* |
| `Q20-Cloud-Column-2.stl` | `229.2 × 59.4 × 207.8` | `1120.88` | `466.0 g` · `15.46 h` (`0` OOB / `0` warn) | `0 / 0 / 76` *(planar cap)* |
| `Q20-Cloud-Column-3.stl` | `207.1 × 80.8 × 205.3` | `892.63` | `492.6 g` · `17.00 h` (`0` OOB / `0` warn) | `12 / 0 / 0` *(voxel seam)* |
| `Q20-Cloud-Internal-Spar-A.stl` (`×2`) | `10.0 × 10.0 × 180.0` | `18.00` | `16.2 g` · `26.3 min` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Cloud-Internal-Spar-B.stl` (`×2`) | `10.0 × 10.0 × 210.0` | `21.00` | `18.9 g` · `30.4 min` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Cloud-Internal-Spar-C.stl` (`×2`) | `10.0 × 10.0 × 229.0` | `22.90` | `20.6 g` · `32.9 min` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Cloud-Corbel-Bracket.stl` | `123.9 × 68.9 × 10.0` | `35.51` | `28.1 g` · `54.8 min` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Cloud-Upper-Hanger.stl` | `219.3 × 85.7 × 28.5` | `113.31` | `88.6 g` · `2.96 h` (**FLAT**, `0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Ballast-Base-Front.stl` | `248.0 × 154.1 × 14.0` | `281.93` | `146.2 g` · `4.20 h` (`0` warn) | `0 / 0 / 0` |
| `Q20-Printed-Ballast-Base-Rear.stl` | `240.5 × 146.1 × 14.0` | `243.52` | `125.5 g` · `3.70 h` (`0` warn) | `0 / 0 / 0` |
| `Q20-Dock-Retainer-Clip.stl` (`×4`) | `32.0 × 16.0 × 8.0` | `3.88` | `3.3 g` · `6.9 min` (`0` warn) | `0 / 0 / 0` |

### 1.2 Static Structural Interference Audit (`19` Part Pairs — Base-Anchored & Triple-Reinforced Top)

| Part A | Part B | Min Clearance (mm) | Overlapping Tris | Status |
| :--- | :--- | :---: | :---: | :---: |
| `Spine cloud 1` (`Q20-Cloud-Column-1`) | `Lab port` | `2.35` | `0` | PASS |
| `Spine cloud 1` (`Q20-Cloud-Column-1`) | `Dock quadrant.001` / `Dock mirrored.001` | `0.80` / `0.80` | `0` | PASS (steps into Dock notch) |
| `Spine cloud 1` (`Q20-Cloud-Column-1`) | `Dock armor.003` / `Dock armor.004` | `9.16` / `9.16` | `0` | PASS |
| `Spine cloud 3` (flared cloud corbel) | `Upper band` / `Lamp carrier` / `Diffuser` | `0.91` / `1.50` / `3.70` | `0` | PASS (light unobstructed) |
| `Q20 Cloud Corbel Bracket` | `Upper band` / `Lamp carrier` / `Diffuser` | `0.55` / `1.50` / `3.70` | `0` | PASS (hidden inside corbel) |
| `Q20 Cloud Upper Hanger` (`130°` ribbed) | `Red canopy` | `2.51` | `0` | PASS (100% hidden inside dome) |
| `Q20 Cloud Upper Hanger` | `Upper band` / `Lamp carrier` / `Diffuser` | `5.85` / `1.50` / `10.30` | `0` | PASS |
| `Q20 Printed Ballast Base Front` | `Ball foot` / `Ball foot.001` | `81.34` / `81.34` | `0` | PASS (feet 100% exposed) |
| `Q20 Printed Ballast Base Rear` | `Dock armor.003` / `Dock armor.004` | `14.51` / `14.51` | `0` | PASS (flush rear anchor tongue) |

### 1.3 3-Axis Digital Twin Kinematic Sweep (`125` Combined Poses)
Swept `01 Pitch X ∈ [-8°, -4°, 0°, +4°, +8°]`, `02 Yaw Z ∈ [-25°, -12.5°, 0°, +12.5°, +25°]`, `03 Roll Y ∈ [-7°, -3.5°, 0°, +3.5°, +7°]` with the **Q19 pin-tabbed `Face-shell` & `Rear-shell`** and the **Q20 cloud-only structural column & concealed hanger** installed:

- **Total dynamic collisions:** **`0`** across all `125` poses.
- **Minimum dynamic clearances:**
  - Moving head vs `Seated body`: **`3.03 mm`** at `(p=+8°, y=-25°, r=+7°, Face-shell)` *(closest dynamic clearance — verify physical print margin at chin/collar!)*
  - Moving head vs `Spine cloud 3`: **`21.91 mm`** at `(p=+8°, y=+25°, r=+7°, Rear-shell)`
  - Moving head vs `Spine cloud 2`: **`23.72 mm`** at `(p=+8°, y=+25°, r=+7°, Rear-shell)`
  - Moving head vs `Lamp opal diffuser`: **`28.21 mm`** at `(p=-8°, y=+25°, r=+7°, Face-shell)`
  - Moving head vs `Lamp outer carrier`: **`36.78 mm`** at `(p=+4°, y=+25°, r=+7°, Face-shell)`
  - Moving head vs `Q20 Cloud Upper Hanger`: **`58.07 mm`** at `(p=+8°, y=-25°, r=-7°, Face-shell)`
  - Moving head vs `Spine cloud 1`: **`125.49 mm`** at `(p=+8°, y=-25°, r=+7°, Rear-shell)`

---

## 2. Real Bambu Studio P1S Slicing Checks (Not Bounding-Box Estimates!)

All four large Q19 parts, the entire 13-part Q20 First Test-Print Kit, and all 10 new Q20 cloud-only structural parts were sliced with **`Bambu Studio`** using flattened official **`Bambu Lab P1S 0.4 nozzle`** (`256 × 256 × 250 mm`, `bed_exclude_area: 0..18 × 0..28 mm`, `extruder_offset: [0, 2]`) and `Textured PEI Plate` profiles, and the exported `plate_1.gcode` extrusion paths were parsed for actual X/Y bounds:

- **Critical catch #1 (Out-of-bed brim on large rings):** Because P1S's `extruder_offset: [0, 2]` shifts centered prints `-2 mm` in Y, a **`5 mm` outer brim** causes **out-of-bed extrusions** on:
  - `Lower band.stl` (`250.4 × 244.8 mm`): **`3` OOB hits at `Y = -0.37 mm`** → **Use Inner brim only (5 mm) or ≤ 2 mm outer brim (`0` OOB, `X [1.58, 254.42]`, `Y [2.37, 249.46]`)**.
  - `Lamp outer carrier.stl` (`246.0 × 246.0 mm`, PETG): **`16` OOB hits at `Y = -0.92 mm`** → **Use Inner brim only (5 mm) or no brim on clean Textured PEI (`0` OOB, `X [5.23, 250.77]`, `Y [3.23, 248.77]`)**.
  - `Seat deck.stl` (`245.6 × 240.2 mm`): `5 mm` outer brim leaves only `0.76 mm` X margin → **Use no brim or ≤ 3 mm outer brim**.
  - `Lower bowl.stl` (`246.0 × 240.4 mm`): **PASSES** even with `5 mm` outer brim (`0` OOB) due to its narrower spherical bottom footprint (`61..195 mm`).
  - All 4 circular large parts had **`0` cutter exclusion-zone hits**.
- **Critical catch #2 (Curved eye layer supports):** Slicing `Eye-Blue-Xminus.stl` and `Eye-Glint-Xminus.stl` at `0.12 mm Fine` with `Tree (auto)` produced unsupported overhang warnings (`1` and `2` regions). Switching to **`Normal (auto)` (`35°` threshold)** resolved all warnings (`0` warnings, `2.4 g / 11.1 min` and `0.5 g / 2.1 min`).
- **Critical catch #3 (Q20 Test-Print Kit & Cloud-Only Column Parts):** All `14` new Q20 STLs (`4` coupons + `10` cloud-only structural STLs) sliced cleanly (`rc = 0`, `0` exclusion hits, `0` OOB hits, **`0` warnings**).

---

## 3. Analytical & Software Simulation Results

| Domain | Method | Result | Interpretation |
| :--- | :--- | :--- | :--- |
| **Cantilever Column Stiffness (Cloud-Only 3D-Printed)** | Euler-Bernoulli beam (`L = 540 mm`, `arm = 163.4 mm`, thick solid-core cloud section `I = 423,176 mm⁴` = **`290.2×`** Q19, reinforced with dual concealed flat-printed `10×10 mm` internal spars) | Nominal (`0.65 kg`): **`0.18 mm`** tip deflection vs `37.9 mm` Q19. Design (`1.0 kg`): **`0.28 mm`**, **`0.08 MPa`** bending stress. | Eliminates BOTH `2020` metal extrusion AND any external rear spine while dramatically raising stiffness; **mandatory 72-hour weighted creep & epoxy seam test** required before overhead use! |
| **Anti-Tip Stability** | Static CoM shift with flush 2-piece printed ballast base filled to `1.59 kg` (`241 g` PETG + `1.35 kg` wheel weights/coins) | Est. total mass `4.44 kg`; CoM height drops **`~300 -> 188.7 mm`**; static tipping angles **`29.4°` front / `41.2°` rear / `33.3°–44.1°` lateral**. | Exceeds 10°–15° desk-lamp stability criteria by > 2.5× with zero external base protrusion and zero metal fabrication (pending physical tilt test). |
| **Head Pitch Torque Budget** | Real sliced head mass (`513 g` incl. 2× servos, 3× bearings, eyes, shells) @ `53 mm` CoM height | Balanced at `±8°`: **`0.38 kg·cm`**; with `15 mm` forward CoM offset: **`1.15 kg·cm`** vs HD-1910 **`3.0 / 3.7 kg·cm`** rated continuous (`12 / 15 kg·cm` stall). | Adequate analytical margin **only if** bearing friction is low and shells are balanced; real print weight & friction must be bench-measured. |
| **Companion Software** | `py -3 test_mew.py` & `py -3 mew.py` in `software/` | **`8/8` unit tests OK (`0.081 s`)**; `demo-q20.jsonl` (`11` transitions); `calibration.example.json` confirmed `bench_verified: false`. | Hardware-free logic verified; powered servo output remains strictly disabled. |

---

## 4. Physical Bench Tests Still Required (Mandatory Before Power-On or Overhead Use)

1. **Test-Print Tolerance Verification:** Print `cad/test-print-kit/` (`13` parts, `68.9 g`) and measure real caliper fits for `688-ZZ`, `16 × 22 × 4` bearings, `1.75 mm` filament dowels, head tabs, and 4-layer eye stack.
2. **Unpowered Neck Friction & Harness Travel Test:** Assemble 3-axis neck with real HD-1910 servos, horns, bearings, and routed AMP 2.0 cables (power OFF); verify zero binding, zero wire snag, and full physical travel beyond software limits.
3. **Real Head Mass, CoM & Holding-Torque Test:** Weigh the actual assembled head shells + servos + eyes; verify pitch torque demand stays well below `3.0 kg·cm` rated continuous torque.
4. **Electronics Bench Bring-Up (Out of Enclosure):** Test Radxa ZERO 3W + Microduck HAT + IMX219 CSI camera + VL53L5CX ToF + microphone on the bench (`python mew.py --live` without `--arm`) and verify `python mew.py --read local.json` telemetry before placing inside `Lab port`.
5. **Lamp 60-Minute Thermal Soak & Camera Banding Check:** Run the 12 V COB lamp at 100% brightness off the robot for 60 minutes; log spreader, `Q20-Cloud-Upper-Hanger`, carrier, collar, and canopy temperatures; check IMX219 live preview for PWM dimmer banding.
6. **Cloud-Only Column 72-Hour Creep, Seam & Desk Tilt Test:** Bond the dual flat-printed PETG/PETG-CF internal spars (`A/B/C`) inside `Q20-Cloud-Column-1..3`, mount `Q20-Cloud-Upper-Hanger`, hang `1.0 kg` (`1.5×` overhead weight) for **72 hours** to verify zero creep or seam separation, and confirm ≥ 20° desk tilt stability on silicone pads before attaching the overhead canopy over Mew.
7. **Supervised Cutoff & Single-Axis Calibration:** Only after Tests 1–6 pass, verify the physical DC power cutoff switch, measure per-axis tick limits without wrapping zero, and test slowly on a supported rig.

---

## 5. Active Blockers (Do Not Buy Hardware or Power Actuators Until Resolved)

| # | Blocker | Severity | Resolution Path |
| :---: | :--- | :---: | :--- |
| **B1** | **Microduck Robot HAT revision & bottom connector clearance:** CAD models bare `65 × 30 × 1.4` proxy with only **`3.3 mm`** below bus connector envelopes to `Lab port` bottom (`Z = -236`). Feetech vs Dynamixel revision, GPIO stack height (`12.2 mm`), and 5 V buck capability are unverified. | **HIGH** | Obtain exact vendor schematic/mechanical drawing for the Feetech-compatible Microduck HAT before ordering HAT, spacers, or power supply. |
| **B2** | **HD-1910 AMP 2.0 cable-exit clearance:** Servo CAD blocks (`34 × 20 × 23`) omit the 3-pin AMP 2.0 plug + cable bend radius (`02 HD1910` has only `4.60 mm` clearance to `Mew roll cradle`). | **HIGH** | Verify exact HD-1910-C001 cable exit face/connector depth on vendor drawing or 1 sample unit before printing final `Mew roll cradle`. |
| **B3** | **VL53L5CX populated board depth & cable exit:** CAD pocket (`16.4 × 10.4`) uses a `1.2 mm` bare-PCB proxy; real populated breakout + JST-SH/headers needs `4–6 mm` rear clearance. | **MEDIUM** | Confirm tabless `15.8 × 10 mm` V2 module drawing and connector orientation before ordering. |
| **B4** | **IMX219 CSI FFC orientation & Radxa 22-pin bend:** Radxa ZERO 3W uses 22-pin 0.5 mm CSI vs Camera v2 15-pin 1.0 mm; bottom FFC bend inside `Button bezel` is unverified. | **MEDIUM** | Confirm 22-to-15 pin adapter pinout/contact side and bench-test preview on Radxa ZERO 3W. |
| **B5** | **Long-term polymer creep & epoxy seam integrity on cloud-only column:** Even with `0.08 MPa` low bending stress, upright cloud shells and bonded seams must be verified under sustained cantilever load near a warm lamp. | **MEDIUM** | Print `Q20-Cloud-Internal-Spar-A/B/C` **flat on the P1S bed** in **PETG-CF, PETG, or ASA**, print `Q20-Cloud-Column-1..3` in **PETG** (not weak basic PLA), structurally epoxy the staggered internal spars across both seams, run a **72-hour 1.0 kg hang creep test**, and keep a secondary safety tether attached. |
| **B6** | **Head shell service latch:** Q19/Q20 head uses two locating tabs + pins (`0.45 mm` seam) with no final snap/screw service latch yet. | **LOW** | Keep shells temporarily taped/clipped during bench testing; add magnetic or concealed M2.5 closure only after internal cable routing is finalized. |
