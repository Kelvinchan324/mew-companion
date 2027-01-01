# Q20 First Test-Print Kit & Ordered P1S Print Checklist

**Goal:** Prove mechanical fits, bearing seats, 1.75 mm filament dowel tolerances, head alignment tabs, and the curved 4-layer eye stack on your **Bambu Lab P1S (0.4 mm nozzle, Textured PEI Plate)** using **only 70.1 g of filament (~4.4 hours total)** before committing 40+ hours to full shells and large rings.

> **Slicer verification note:** Every file in this kit (plus all four large Q19 parts) was actually sliced in **Bambu Studio (`Bambu Lab P1S 0.4 nozzle`)** with real G-code X/Y bounds verified against the `256 × 256 mm` bed and the `0..18 × 0..28 mm` front-left cutter exclusion zone.

---

## Kit Totals (Colour-Organized — No AMS Required)

| Filament Group | Folder | Files | Total Sliced Mass | Total Sliced Time |
| :--- | :--- | :---: | :---: | :---: |
| **03-Graphite** | `Test-Print-Kit/03-Graphite/` | 7 | `48.9 g` | `157.8 min` (`2.63 h`) |
| **01-Pink** | `Test-Print-Kit/01-Pink/` | 3 | `14.7 g` | `55.8 min` (`0.93 h`) |
| **02-White** | `Test-Print-Kit/02-White/` | 2 | `4.1 g` | `38.8 min` (`0.65 h`) |
| **04-Ocean-blue** | `Test-Print-Kit/04-Ocean-blue/` | 1 | `2.4 g` | `11.1 min` (`0.19 h`) |
| **Total Kit** | **4 colour spools** | **13 files** | **`70.1 g`** | **`262.9 min` (`4.38 h`)** |

---

## Ordered Print & Physical Dry-Fit Checklist

Print in strict phase order. Stop and tune XY hole compensation (`X-Y hole compensation` in Bambu Studio) if Phase 1 fails before moving to Phase 2!

### Phase 1 — Bearing, Dowel & Tap Tolerance Gauge (`03-Graphite`)
- [ ] **1. `03-Graphite/Q20-Fit-Gauge-Coupon.stl`** — `0.20 mm Standard`, **no support**, **no brim**, `9.1 g`, `19.3 min`.
  - **Physical check A (Dowels):** Test a straightened `1.75 mm` filament offcut in the three labeled test holes (`2.05 mm`, `2.15 mm` Q19 nominal, `2.25 mm`). Target a smooth thumb-push slip fit without forcing.
  - **Physical check B (688 Bearing `8 × 16 × 5 mm`):** Check the `16.08 mm` bore (outer race) and `7.92 mm` raised journal boss (inner race). Outer race should seat snug without creeping; inner race should slide on without excessive rock. Record actual caliper measurements.
  - **Physical check C (`16 × 22 × 4 mm` Bearing):** Test outer race fit in the `22.08 mm` bore.
  - **Physical check D (Fastener pilots):** Tap `2.50 mm` pilot with an M3 screw and `2.08 mm` pilot with an M2.5 screw; verify clean threads without layer splitting; verify M3/M2.5 clearance holes (`3.30 mm`, `2.90 mm`).

### Phase 2 — Pitch Axis Rig & Bearing Seats (`03-Graphite`)
- [ ] **2. `03-Graphite/Pitch bridge.stl`** — `0.20 mm Standard`, **no support**, **no brim**, `3.0 g`, `15.4 min`.
- [ ] **3. `03-Graphite/08 neck_pitch.stl`** — `0.20 mm Standard`, **Tree (auto)**, **5 mm outer brim**, `4.8 g`, `21.4 min`.
- [ ] **4. `03-Graphite/Mew pitch pedestal.stl`** — `0.20 mm Standard`, **Tree (auto)**, **5 mm outer brim**, `18.2 g`, `31.5 min`.
- [ ] **5. `03-Graphite/09 yaw_roll_motion FT.stl`** — `0.20 mm Standard`, **Tree (auto)**, **5 mm outer brim**, `5.3 g`, `19.8 min`.
  - **Physical check E (Unpowered pitch joint):** Dry-fit `Pitch bridge` + `08 neck_pitch` + `Mew pitch pedestal` with the `688-ZZ` bearing and two `M3 × 16` socket screws from below (`X = 22, Y = -18 / -6`). Confirm zero binding, zero forced preload, and clean tool access.
  - **Physical check F (Servo & horn check when hardware arrives):** Verify HD-1910 body, 16 mm circular horns, `16 × 22 × 4 mm` bearings, and **AMP 2.0 3-pin cable exit clearance** inside `Mew pitch pedestal` and `09 yaw_roll_motion FT`.

### Phase 3 — Head Alignment Tab & Seam Coupons (`01-Pink`)
- [ ] **6. `01-Pink/Q20-Head-Tab-Test-Front.stl`** — `0.20 mm Standard`, **Tree (auto)**, **5 mm outer brim**, `2.0 g`, `7.6 min`.
- [ ] **7. `01-Pink/Q20-Head-Tab-Test-Rear.stl`** — `0.20 mm Standard`, **Tree (auto)**, **5 mm outer brim**, `2.0 g`, `7.4 min`.
  - **Physical check G:** Insert one `8 mm` length of `1.75 mm` filament into the `2.15 mm` tab socket and mate Front + Rear coupons. Verify clean `0.45 mm` nominal seam alignment and outer curvature continuity **before** printing the 9.7-hour `Face-shell.stl` or 5.8-hour `Rear-shell.stl`.

### Phase 4 — Representative 4-Layer Curved Eye Stack (`01-Pink`, `03-Graphite`, `02-White`, `04-Ocean-blue`)
> **Important Bambu Studio Slicer Finding:** Use **`0.12 mm Fine`** with **`Normal (auto)` supports** (`35°` threshold, **NOT** Tree supports!) on the curved eye layers. Real P1S slicing proved `Tree (auto)` leaves unsupported overhang warnings on `Eye-Blue-Xminus.stl` (1 region) and `Eye-Glint-Xminus.stl` (2 regions), while **`Normal (auto)` produces 0 warnings**.
- [ ] **8. `01-Pink/Q20-Eye-Socket-Coupon-Xminus.stl`** — `0.12 mm Fine`, **Normal (auto)**, **4 mm outer brim**, `10.7 g`, `40.8 min`.
- [ ] **9. `03-Graphite/Eye-Rim-Xminus.stl`** — `0.12 mm Fine`, **Normal (auto)**, **4 mm outer brim**, `4.0 g`, `39.2 min`.
- [ ] **10. `02-White/Eye-White-Xminus.stl`** — `0.12 mm Fine`, **Normal (auto)**, **4 mm outer brim**, `3.6 g`, `36.7 min`.
- [ ] **11. `04-Ocean-blue/Eye-Blue-Xminus.stl`** — `0.12 mm Fine`, **Normal (auto)**, **4 mm outer brim**, `2.4 g`, `11.1 min`.
- [ ] **12. `02-White/Eye-Glint-Xminus.stl`** — `0.12 mm Fine`, **Normal (auto)**, **4 mm outer brim**, `0.5 g`, `2.1 min`.
  - **Physical check H:** Remove rear supports carefully, insert two `5 mm` filament guides through `Eye-Rim-Xminus` + `Eye-White-Xminus` into `Q20-Eye-Socket-Coupon-Xminus`, trim guides flush with the white surface, and dry-fit `Eye-Blue-Xminus` + `Eye-Glint-Xminus`. Check layer stepping and curvature seating.

### Phase 5 — Q20 Metal Spine Clamp Sample (`03-Graphite`, Optional Before Metal Order)
- [ ] **13. `03-Graphite/Q20-Spine-Clamp.stl`** — `0.20 mm Standard`, **Normal (auto)** (flat rear face down), **no brim**, `4.5 g`, `10.6 min`.
  - **Physical check I:** Verify the `5.6 mm` anti-rotation key slides cleanly into a standard EU `2020` T-slot (`6 mm` nominal), M5 center bolt fits, and a 2-core 22 AWG lamp wire snaps cleanly into the left (`-X`) routing loop.

---

## Real Bambu Studio P1S Slicing Clearances — Four Large Q19 Parts

Do **not** blindly apply a 5 mm outer brim to the four largest rings! Real P1S G-code verification (`extruder_offset: [0, 2]`, `bed_exclude_area: 0..18 × 0..28 mm`, `256 × 256 mm` Textured PEI Plate) proved the following:

| Part | Size (mm) | Filament | No Brim G-Code X / Y Bounds | 5 mm Outer Brim Result | Recommended Safe P1S Setting | Sliced Mass / Time |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **`Lower band.stl`** | `250.4 × 244.8 × 7.3` | PLA (Graphite) | `X [3.01, 252.99]` · `Y [3.80, 248.11]` · `0` excl / `0` OOB | **FAIL (`3` OOB hits at `Y = -0.37 mm`)** | **Inner brim only (5 mm)** or **2 mm outer brim** (`X [1.58, 254.42]`, `Y [2.37, 249.46]`, `0` OOB) | `12.6–13.2 g` / `13–15 min` |
| **`Lamp outer carrier.stl`** | `246.0 × 246.0 × 12.5` | Heat-rated PETG/ASA | `X [5.23, 250.77]` · `Y [3.23, 248.77]` · `0` excl / `0` OOB | **FAIL (`16` OOB hits at `Y = -0.92 mm`)** | **Inner brim only (5 mm)** or **no brim** on clean Textured PEI (`70 °C` PETG / `100 °C` ASA) | `39.5 g` / `66.6 min` |
| **`Lower bowl.stl`** | `246.0 × 240.4 × 106.0` | PLA (Pink) | `X [5.22, 250.78]` · `Y [6.03, 245.89]` · `0` excl / `0` OOB | **PASS** (tapered base brim only spans `61..195 mm`, `0` OOB) | **5 mm outer brim** OK | `250.3 g` / `363.3 min` |
| **`Seat deck.stl`** | `245.6 × 240.2 × 11.5` | PLA (Pink) | `X [5.41, 250.59]` · `Y [6.13, 245.78]` · `0` excl / `0` OOB | **MARGINAL** (`X [0.76, 255.24]`, only `0.76 mm` margin) | **No brim** or **3 mm outer brim** for `≥ 2.5 mm` edge margin | `121.8 g` / `134.1 min` |

*All four circular/open-ring parts cleared the `0..18 × 0..28 mm` P1S front-left cutter exclusion zone with `0` hits because their curved outer walls pass inside the corner.*
