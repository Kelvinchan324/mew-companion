<div align="center">

# Mew Companion — 3-DOF Desktop Companion Robot & Canopy Lamp

*An open-documented, single-colour printable desktop companion robot and dimmable canopy lamp inspired by Mew — featuring a three-axis HD-1910 neck mechanism, fixed lower-ball camera & ToF sensor, and a 100% 3D-printed cloud-only rear column (zero external spine).*

[![LIVE 3D VIEWER](https://img.shields.io/badge/LIVE%203D%20MOTION%20VIEWER-GITHUB%20PAGES-0EA5E9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://kelvinchan324.github.io/mew-companion/)
[![Q20 PRINT ZIP](https://img.shields.io/badge/DOWNLOAD%20Q20%20PRINT%20ZIP-59%20PUBLIC%20STLs-7C3AED?style=for-the-badge)](cad/releases/Q20-Print-Public.zip)
[![TEST PRINT KIT](https://img.shields.io/badge/FIRST%20TEST--PRINT%20KIT-13%20PARTS%20%C2%B7%2068.9g-F59E0B?style=for-the-badge)](cad/releases/Q20-Test-Print-Kit.zip)
<br/>
[![P1S SLICER AUDIT](https://img.shields.io/badge/BAMBU%20P1S%20G--CODE-AUDITED-10B981?style=for-the-badge)](docs/Validation-Report.md)
[![COMPANION TESTS](https://img.shields.io/badge/COMPANION%20TESTS-8%2F8%20PASSING%20%C2%B7%20MOTORS%20OFF-EF4444?style=for-the-badge&logo=python&logoColor=white)](docs/logs/tests.txt)
[![LICENSE](https://img.shields.io/badge/LICENSE-MIT%20%2B%20CC%20BY--NC--SA%204.0-64748B?style=for-the-badge)](#credits-and-licensing)

<br/>

<img src="assets/images/Q20-Engineering-Dashboard.svg" alt="Q20 Engineering Verification Dashboard: Bambu Studio P1S G-Code Bed Audit, Cantilever Stiffness, Anti-Tip Stability, and Digital Twin Checks" width="100%" />

</div>

---

## Project Snapshot

| Dimension | Current Specification (`Q20` · 1 January 2027) |
| :--- | :--- |
| **3-DOF Neck Actuation** | `3×` Feetech `HD-1910-C001` dual-axis TTL bus servos (`01 Pitch X` ±8° · `02 Yaw Z` ±25° · `03 Roll Y` ±7°), `1× 688-ZZ` (`8×16×5`) + `3× 16×22×4` thin-section bearings |
| **Compute & Fixed Sensing** | Radxa ZERO 3W (`2 GB`) + Microduck Robot HAT (Feetech revision, **Hold pending drawing**) · fixed lower-ball `IMX219` CSI camera (`25×24 mm`) · `VL53L5CX` 8×8 ToF sensor (`±23°` unobstructed) |
| **Overhead Canopy Lamp** | `23×` `35.71 mm` `12 V` 4000 K COB LED segments (`6.57 W` / `0.55 A`) on a `1.5 mm` aluminium spreader + `1.5 mm` opal polycarbonate diffuser, electrically isolated on an external dimmer/supply |
| **Q20 Cloud-Only 3D-Printed Column** | **Zero external rear spine!** Base-anchored 3-piece solid white cloud column (`I = 423,176 mm⁴` — **290×** Q19 section stiffness) with a neat `12 × 14 mm` recessed rear wire chase + hidden XT30 bay, **dual concealed flat-printed `10 × 10 mm` internal PETG/PETG-CF spars** socketed `10 mm` deep into the flush ballast base and locking straight into a **triple-reinforced upper Poké Ball cradle** (flared cloud corbel + concealed flat-printed Corbel Bracket + `130°`-arc deep-ribbed interior Canopy Hanger sandwich-clamped via `2× M4` tie-bolts + `6× M3` spreader bolts) |
| **Printing Strategy (No AMS)** | Single-colour filament groups (`9` spools; `54` shared Q19 STLs + `11` new Q20 cloud-only structural STLs; `13`-part `68.9 g` First Test-Print Kit ready for Bambu Lab P1S) |
| **Bench Readiness Status** | **Digital & slicer checks complete; hardware purchase & powered motion HELD** pending physical test-print fit check and vendor drawing confirmation ([see Blockers](#verification-status--active-blockers)) |

---

## Visual Gallery — Full-Device Tracking, Structure & Print Prep

| Q20 Full-Device User Capture & 3-DOF Tracking | Q20 Cloud-Only Rear Column & Wire Chase | Q20 First Test-Print Kit (`13` Parts · `68.9 g`) |
| :---: | :---: | :---: |
| <a href="https://kelvinchan324.github.io/mew-companion/"><img src="assets/images/System-Q20-Tracking.png" width="270" alt="Full Mew Companion device capturing a moving user via its fixed lower-ball IMX219 camera and dock ToF sensor and turning its 3-axis head" /></a> | <img src="assets/images/Q20-Reinforcement-Public.png" width="270" alt="Q20 pure cloud-only 3D-printed rear column with 12x14 mm recessed wire chase, hidden internal spars, hidden interior canopy hanger, and flush 2-piece ballast base" /> | <img src="assets/images/Q20-Test-Print-Kit.png" width="270" alt="Q20 13-part colour-organized First Test-Print Kit for Bambu Lab P1S" /> |
| **Interactive on [GitHub Pages](https://kelvinchan324.github.io/mew-companion/):** Fixed lower-ball IMX219 camera cone + dock ToF cone track the moving user → 3-axis head follows, tilts & nods back (`System-Q20.glb`) | **Pure clouds & wire space only — zero external spine:** 3-piece solid white cloud column with `12 × 14 mm` rear wire groove, hidden XT30 bay, dual concealed flat-printed internal spars, hidden canopy hanger & flush ballast base *(100% 3D-printed)* | Tolerance gauge coupon, pitch rig, yaw/roll carrier, head-tab seam coupons, curved eye-socket patch, 4-layer eye stack & dock retainer clip (`4.32 h` total) |

| Q18 Mechanical Dock & Exposed Feet | Q13 Three-Axis Head Drive | Q13 Removable Pitch Bridge & `688` Bearing |
| :---: | :---: | :---: |
| <img src="assets/images/Dock-Q18.png" width="270" alt="Q18 mechanical dock surround with exposed pink feet and ToF window" /> | <img src="assets/images/Drive-Q13.png" width="270" alt="Three HD-1910 servos for pitch, yaw, and roll" /> | <img src="assets/images/Bearing-Q13.png" width="270" alt="Q13 removable pitch bridge with 688 bearing" /> |
| Four-part outer dock (`383.9 × 366.6 mm`), eight removable panels, unobstructed ToF window, and `100%` exposed pink feet (`81.3 mm` clear of ballast base) | Stacked `01 Pitch X → 02 Yaw Z → 03 Roll Y` servos adapted from Microduck CAD ([Camera-Q12](assets/images/Camera-Q12.png)) | Removable bridge with `688-ZZ` (`8 × 16 × 5 mm`) fourth bearing & `2× M3×16` bolts ([Spine-Q12](assets/images/Spine-Q12.png) · [Mew-Q13](assets/images/Mew-Q13.png)) |

---

## System Architecture & Mechanical Load Path

### Electrical Isolation & Sensing Architecture
The **12 V canopy lamp circuit** (routed exclusively down the recessed `12 × 14 mm` rear cloud wire channel) and the **5 V / 7.4 V robot control bus** (kept entirely inside the lower Lab enclosure and torso/neck cavity) are strictly separated physically and electrically.

```mermaid
flowchart LR
    subgraph LAMP["12 V Canopy Lamp Circuit (Isolated)"]
        direction TB
        PSU12["Certified 12 V DC Adapter\n(>= 1.5 A regulated)"] --> DIM["Inline Dimmer\n(PWM >= 2 kHz)"]
        DIM --> XT30["XT30 Quick-Disconnect\n(Hidden Cloud 3 Bay @ Z = 327 mm)"]
        XT30 --> COB["23× 4000 K COB LEDs\n(6.57 W · 0.55 A on 1.5 mm Al)"]
    end

    subgraph ROBOT["Robot Compute, Sensing & 3-DOF Bus (Isolated)"]
        direction TB
        PSUR["Regulated Robot Supply\n(6.0–7.4 V · >= 6 A peak)"] --> FUSE["DC Fuse + Physical\nServo Power Cutoff"]
        FUSE --> HAT["Microduck Robot HAT\n(Feetech TTL · HOLD)"]
        RADXA["Radxa ZERO 3W\n(2 GB · Companion OS)"] <--> HAT
        CAM["IMX219 CSI Camera\n(Fixed Lower Button)"] --> RADXA
        TOF["VL53L5CX 8×8 ToF\n(Lower Dock Window)"] --> HAT
        HAT --> S1["01 Pitch X\nHD-1910"]
        S1 --> S2["02 Yaw Z\nHD-1910"]
        S2 --> S3["03 Roll Y\nHD-1910"]
    end

    LAMP -.-x|"ZERO shared ground or power"| ROBOT
```

### Mechanical Load Path vs. 3-Axis Kinematic Chain
With **no external spine at the back**, overhead lamp loads travel straight through the **thick solid-core white cloud column** (`I = 423,176 mm⁴` — `290×` Q19) reinforced internally by **dual concealed flat-printed PETG/PETG-CF `10 × 10 mm` spars** that bridge every cloud-to-cloud seam invisibly — zero load relies on glued butt joints or `1.75 mm` registration pins.

```mermaid
flowchart TB
    subgraph LOAD["Q20 Cloud-Only 3D-Printed Structural Load Path (0.18 mm nominal deflection)"]
        direction TB
        SPREAD["1.5 mm Al Lamp Spreader\n+ Pink Canopy (~0.65 kg nom)"] -->|"4× M3 + nylon washers"| UBR["Concealed Interior Canopy Hanger\n(100% hidden inside canopy · PETG/ASA)"]
        UBR -->|"Keyed Neck + M4 Lock\n& Safety Tether"| SP3["3-Piece Cloud-Only Structural Column\n(Solid White Clouds + 12×14 mm Wire Chase\n+ Dual Hidden Flat-Printed Internal Spars)"]
        SP3 -->|"Flush Rear Seating +\nDock Retainer Clips"| BASE["Flush 2-Piece Printed Ballast Base\n(Hidden under Dock · ~1.59 kg · CoM = 188.7 mm)"]
        BASE -->|"6× Ø20 mm Silicone Pads"| DESK["Desk Surface\n(29.4°–44.1° Static Tip Margin)"]
    end

    subgraph KIN["3-DOF Head Kinematic Chain (125 Poses · 0 Collisions)"]
        direction TB
        PED["Mew Pitch Pedestal\n+ Pitch Bridge (688-ZZ)"] -->|"01 Pitch X (±8°)"| FORK["08 neck_pitch Fork\n(CC BY-NC-SA 4.0)"]
        FORK -->|"02 Yaw Z (±25°)"| CARR["09 yaw_roll_motion FT\n(3× 16×22×4 Bearings)"]
        CARR -->|"03 Roll Y (±7°)"| HEAD["Mew Roll Cradle +\nFace/Rear Shells & 4-Layer Eyes"]
    end
```

---

## Repository Structure

```text
mew-companion/
├── index.html                        # Live GitHub Pages 3D Motion Viewer (System-Q20, Head-Q19, Neck-Q19)
├── README.md                         # Project overview, architecture, slicer audit & visual gallery
├── PROGRESS.md                       # Complete chronological build log (Q1 → Q20)
├── LICENSE                           # MIT License (docs & original code)
│
├── assets/
│   ├── images/                       # Q12–Q20 renders, System-Q20-Tracking.png & Dashboard SVG
│   └── models/                       # Public animated GLBs (System-Q20.glb, Head-Q19.glb, Neck-Q19.glb)
│
├── bom/
│   ├── Purchases.csv                 # Current Q20 supplier-audited BOM (Hold / Trial / Confirm)
│   ├── Print-list.csv                # Full 71-entry filament manifest (65 shared + 6 personal-only)
│   ├── Alignment.csv                 # World-coordinate 1.75 mm dowel & eye-guide map
│   └── archive/                      # Historical Q13 & Q19 BOM/print-list snapshots
│
├── cad/
│   ├── README.md                     # Public CAD overview & license split
│   ├── test-print-kit/               # ★ START HERE: 13-part P1S kit (68.9 g, 4.32 h) + checklist
│   ├── q20-reinforcement/            # 11 original 100% 3D-printed Q20 cloud-column, spar, corbel, hanger & ballast STLs
│   ├── dxf/                          # Laser-cut Q15 lamp spreader/diffuser DXFs + LED layout SVG
│   └── releases/                     # Ready-to-print Q20-Print-Public.zip (59 STLs), Q20-Test-Print-Kit.zip & Q19 archive
│
├── docs/
│   ├── Assembly.md                   # Q20 reinforcement, cable routing, quick-detach & build guide
│   ├── Assembly-Q19.md               # Preserved Q19 single-colour assembly reference
│   ├── Validation-Report.md          # Strict separation of CAD, P1S slicer, sim, bench & blockers
│   ├── Hardware-BOM-Audit.md         # Component-by-component supplier drawing & clearance audit
│   └── logs/                         # Raw JSON/TXT CAD, P1S G-code, ToF, mesh & unit test logs
│
└── software/
    ├── README.md                     # Live sensor-only setup & HD-1910 commissioning safety guide
    ├── mew.py                        # Reactive 3-DOF companion controller (motors OFF by default)
    ├── drive.py                      # Experimental HD-1910 bus driver (bench_verified safety gate)
    ├── test_mew.py                   # 8 hardware-free regression tests (8/8 passing)
    ├── calibration.example.json      # Template calibration (bench_verified: false)
    ├── requirements.txt              # Optional desktop/Radxa live-mode packages
    └── demo-q20.jsonl                # Verified accelerated sensor simulation trace
```

> **Public vs. Personal-Use Boundary:** The six licensed RinArtPoke-derived personal-use meshes (`Seated body.stl`, `Fixed cloud support.stl`, `Lab port-1..4.stl`), source `.blend` assemblies, full private GLBs, and private archive ZIPs are intentionally excluded from this public repository.

---

## First Prototype Workflow — Start with the `68.9 g` Test-Print Kit

Before buying electronics or printing 40+ hours of shells, download [`Q20-Test-Print-Kit.zip`](cad/releases/Q20-Test-Print-Kit.zip) (or browse [`cad/test-print-kit/`](cad/test-print-kit/)) and follow [`Test-Print-Checklist.md`](cad/test-print-kit/Test-Print-Checklist.md). Once dry-fit passes, the full colour-organized Q20 shared print bundle is packaged in [`Q20-Print-Public.zip`](cad/releases/Q20-Print-Public.zip) (`59` STLs across `9` single-colour spools, no AMS):

| Phase | Filament Spool | Parts Included | P1S Profile / Support | Sliced Mass | Sliced Time | Physical Check Gate |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | `03-Graphite` | `Q20-Fit-Gauge-Coupon.stl` | `0.20 mm` · No support | `9.1 g` | `19.3 min` | `688` & `16×22×4` bores, `2.05/2.15/2.25` dowels, M3/M2.5 pilots |
| **2** | `03-Graphite` | `Pitch bridge`, `08 neck_pitch`, `Mew pitch pedestal`, `09 yaw_roll_motion FT` | `0.20 mm` · Tree (auto) | `31.3 g` | `88.1 min` | Unpowered pitch joint & bearing seat dry-fit |
| **3** | `01-Pink` | `Q20-Head-Tab-Test-Front` + `Rear` | `0.20 mm` · Tree (auto) | `4.0 g` | `15.0 min` | `0.45 mm` head seam & `2.15 mm` pin slip fit (saves 15.5 h!) |
| **4** | `Pink` / `Graphite` / `White` / `Blue` | `Q20-Eye-Socket-Coupon-Xminus` + full 4-layer `Xminus` eye stack | `0.12 mm Fine` · **Normal (auto)** | `21.2 g` | `129.9 min` | Curved eye curvature & `5 mm` guide fit (`0` overhang warnings) |
| **5** | `03-Graphite` | `Q20-Dock-Retainer-Clip.stl` *(optional)* | `0.20 mm` · No support | `3.3 g` | `6.9 min` | M4 captive hex-nut pocket & clearance bore fit check |
| **Total** | **4 spools (No AMS)** | **13 STLs** | **Verified P1S G-code** | **`68.9 g`** | **`4.32 h`** | **Zero bed-exclusion or out-of-bed extrusions** |

### Large-Part Bambu Lab P1S Brim Rules (G-Code Verified)

| Oversized Part | Dimensions (mm) | 5 mm Outer Brim Result | Verified Safe P1S Setting |
| :--- | :---: | :---: | :--- |
| **`Lower band.stl`** | `250.4 × 244.8 × 7.3` | **FAIL** (`3` OOB hits @ `Y = -0.37 mm`) | **Inner brim only (5 mm)** or **≤ 2 mm outer brim** (`0` OOB) |
| **`Lamp outer carrier.stl`** | `246.0 × 246.0 × 12.5` | **FAIL** (`16` OOB hits @ `Y = -0.92 mm`) | **Inner brim only (5 mm)** or **no brim** on clean Textured PEI (`0` OOB) |
| **`Seat deck.stl`** | `245.6 × 240.2 × 11.5` | **MARGINAL** (`0.76 mm` X margin) | **No brim** or **≤ 3 mm outer brim** |
| **`Lower bowl.stl`** | `246.0 × 240.4 × 106.0` | **PASS** (narrow base footprint `61..195 mm`) | **5 mm outer brim** safe |

---

## Verification Status & Active Blockers

> **Engineering policy:** A watertight STL mesh is **not** fabrication-ready. Below is the strict boundary between completed digital checks and physical verification still required ([full Validation Report](docs/Validation-Report.md)).

### Completed Digital, Slicer & Analytical Checks
| Verification Layer | Scope | Result | Evidence |
| :--- | :--- | :--- | :--- |
| **STL Mesh Hygiene** | `60` Q19 STLs + `15` new Q20 STLs (`75` total) | `13/15` Q20 STLs `0/0/0` (incl. Corbel Bracket & `130°` Upper Hanger); sculpted `Cloud 1/3` have `9/12` voxel-seam edges (`0` deg, slice with `0` warnings) | [`mesh-checks-q19.txt`](docs/logs/mesh-checks-q19.txt) · [`q20-cad-audit.json`](docs/logs/q20-cad-audit.json) |
| **Static Interference** | `19` Q20 base-anchored cloud / corbel / `130°` hanger / Dock / ballast pairs | `0` overlapping triangles (`81.34 mm` pink feet; `2.35 mm` Lab port; `0.55 mm` corbel; `2.51 mm` canopy) | [`q20-cad-audit.json`](docs/logs/q20-cad-audit.json) |
| **3-Axis Kinematic Sweep** | `125` combined poses (`±25°` yaw, `±8°` pitch, `±7°` roll) | **`0` dynamic collisions** (`3.03 mm` torso; `21.98 mm` Cloud 3; `45.58 mm` Corbel Bracket; `39.78 mm` Upper Hanger) | [`q20-cad-audit.json`](docs/logs/q20-cad-audit.json) |
| **Real P1S G-Code Slicing** | `4` large rings + `13`-part test kit + `11` cloud-only Q20 STLs | `0` exclusion hits; **`11/11`** cloud-only STLs pass real P1S slicing with **`0` warnings** | [`q20-p1s-slice-results.json`](docs/logs/q20-p1s-slice-results.json) |
| **Beam & Anti-Tip Analysis** | Solid cloud column (`I = 423,176 mm⁴` = `290×` Q19) + `1.59 kg` flush ballast base | **`0.18 mm`** nominal deflection (`0.08 MPa` @ 1 kg); CoM `188.7 mm`; `29.4°–44.1°` static tip margin | [`q20-engineering-calcs.json`](docs/logs/q20-engineering-calcs.json) |
| **Companion Unit Tests** | `8` hardware-free tests (`mew.py` + `drive.py`) | **`8/8` OK (`0.081 s`)**, `bench_verified: false` (motors OFF) | [`docs/logs/tests.txt`](docs/logs/tests.txt) |

### Active Blockers & Mandatory Bench Tests (Do Not Order Hardware or Power Servos Yet)
- [ ] **B1 — Microduck Robot HAT drawing & bottom clearance (`HIGH`):** Only `3.3 mm` clearance exists below modelled bus connectors to the `Lab port` bottom (`Z = -236`). Confirm Feetech AMP 2.0 revision (not Dynamixel), mated GPIO height (`12.2 mm`), and 5 V buck capability.
- [ ] **B2 — HD-1910 AMP 2.0 cable-exit clearance (`HIGH`):** Servo CAD blocks omit the 3-pin AMP 2.0 plug/bend radius (`02 HD1910` sits `4.60 mm` from `Mew roll cradle`).
- [ ] **B3 — VL53L5CX populated depth & IMX219 FFC (`MEDIUM`):** Verify tabless `15.8 × 10 mm` module thickness with JST-SH/headers (`4–6 mm`) and 22-pin to 15-pin CSI FFC contact orientation.
- [ ] **B4 — Polymer creep under sustained cantilever load (`MEDIUM`):** Print `Q20-Cloud-Internal-Spar-A/B/C` **flat on the P1S bed** in **PETG-CF, PETG, or ASA** (`5 walls, 100% infill`) and bond them inside `Q20-Cloud-Column-1..3` (`PETG`, `4 walls, 20% gyroid` — never weak upright butt joints in basic PLA), then pass a **72-hour weighted hang creep test** + **60-min lamp thermal soak** before permanent overhead use.
- [ ] **Physical bench gates required:** Test-print caliper check → unpowered neck friction & cable travel → real head mass & holding torque → out-of-enclosure Radxa/camera/ToF bring-up → 60-min 12 V lamp thermal soak & camera banding check → desk anti-tip test → physical DC cutoff verification before any powered servo motion.

---

## Hardware BOM, Build History & Credits

<details>
<summary><strong>Core hardware & Q20 reinforcement BOM highlights (from bom/Purchases.csv — ALL ON HOLD)</strong></summary>

| Status | Qty | Component | Key Dimensions & Notes |
| :--- | :---: | :--- | :--- |
| **Hold** | `3` | Feetech `HD-1910-C001` bus servos + 4 horn positions | `34 × 20 × 23 mm`, dual 16 mm horns, `4.8–6.0 A` combined stall peak — verify AMP 2.0 cable exit |
| **Hold** | `1` + `3` | `1× 688-ZZ/2RS` (`8×16×5`) + `3× 16×22×4` bearings | **Avoid** 4 mm open `688` and ISO `6702`/`6703` (`16×22×4` is non-ISO thin-section) |
| **Hold** | `1` | Radxa ZERO 3W (`2 GB`) + `64 GB` microSD | `65 × 30 × 1.6 mm`, `58 × 23 mm` holes, 22-pin 0.5 mm CSI |
| **Hold (Blocker)** | `1` | Assembled Microduck Robot HAT (Feetech revision) | Confirm Feetech TTL bus, GPIO stack height, 5 V buck, and bottom connector clearance |
| **Hold** | `1` + `1` | `IMX219` Camera v2 + `VL53L5CX` (`VL53L5X V2`) ToF | `25×24 mm` fixed-focus camera (22-to-15 FFC) + tabless `15.8×10 mm` ToF |
| **Hold** | `1 set` | `12 V` 4000 K COB strip (`336 LED/m`, 8 mm) + sheets + dimmer | `35.71 mm` cut (`6.57 W`), `1.5 mm` Al & opal PC DXFs, dimmer PWM `≥ 2 kHz`, isolated `12 V` supply |
| **Hold (Q20)** | `1 set` | **Cloud-only 3D-printed column & flush ballast hardware:** `4× M3×10` + nylocs + nylon washers (hidden hanger to Al spreader), `1× M4×24` hanger lock bolt, `2× M4×45` ballast base splice bolts, `4× M4×28` Dock retainer bolts + `7× M4` hex nuts, `~1.35 kg` stick-on wheel weights/coins/washers (ballast fill), XT30 disconnect, silicone pads & safety tether | Zero external spine, zero `2020` extrusion, zero metal cutting — pure white clouds with `12×14 mm` rear wire chase + dual concealed flat-printed internal PETG/PETG-CF spars |

Full status-tagged CSV: [`bom/Purchases.csv`](bom/Purchases.csv) · Detailed supplier audit: [`docs/Hardware-BOM-Audit.md`](docs/Hardware-BOM-Audit.md).

</details>

<details>
<summary><strong>Chronological revision summary (Q1 – Q20)</strong></summary>

- **Q20 (1 Jan 2027):** Full-device user-capture & head-tracking 3D simulation (`System-Q20.glb` with original sculpted public body/cloud/base), real Bambu Studio P1S G-code bed/brim audit, 13-part `68.9 g` First Test-Print Kit + 4 calibration coupons, **100% 3D-printed cloud-only rear column (zero external spine!)** with `12 × 14 mm` recessed wire chase + hidden XT30 bay + dual concealed flat-printed internal spars + hidden interior canopy hanger + flush 2-piece weighted ballast base, supplier BOM audit, `125`-pose `0`-collision sweep, and reorganized repository.
- **Q19 (1 Jan 2027):** `60` STLs organized into `9` single-colour filament groups (no AMS), `1.75 mm` dowel sockets (`Alignment.csv`), internal head locating tabs, curved 4-layer eye STLs, and live 10-second `Head-Q19.glb` / `Neck-Q19.glb` GitHub Pages viewer.
- **Q18 (1 Jan 2027):** Four-part interlocking mechanical dock surround (`383.9 × 366.6 mm`), 8 removable armor panels, and zero added ToF obstruction through `±23°`.
- **Q17 (1 Jan 2027):** Reshaped and lifted lower Poké Ball feet and coral paw pads so feet stay fully exposed above the dark lab enclosure.
- **Q16 (1 Jan 2027):** Tightened bearing & yaw case clearances (`0.0 mm³` neutral overlap across 11 pairs; `23.48 mm` min lamp clearance across 125 poses).
- **Q15 (1 Jan 2027):** Overhead dimmable 12 V COB LED canopy lamp (`6.57 W`) on DXF-cut aluminium spreader & opal diffuser.
- **Q14 (31 Dec 2026):** Chamfered/filleted 17 parts and added initial P1S bed splits.
- **Q13 (31 Dec 2026):** Added removable pitch bridge & `688` (`8×16×5`) fourth bearing; first Companion controller passed `8/8` tests.
- **Q1–Q12 (31 Dec 2026):** Seated pose, hollow head, Microduck 3-axis HD-1910 neck, open Poké Ball canopy/bowl, Radxa ZERO 3W / HAT tray, fixed lower-ball camera, ToF cassette, floating cloud support, and 3-section rear cloud spine.

Complete build log: [`PROGRESS.md`](PROGRESS.md).

</details>

<a id="credits-and-licensing"></a>

### Credits and Licensing

- **Author:** Independent fan prototype by **Kelvin Chan**.
- **Microduck Mechanism (`CC BY-NC-SA 4.0`):** The adapted neck fork and carrier (`08 neck_pitch.stl`, `09 yaw_roll_motion FT.stl`, including the Q13 journal and Q16 clearance reliefs) build on [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by **机械行者Robo** and **Pollen Robotics**, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- **Private Figure & Enclosure Attribution:** Seated figure, fixed cloud support, and lab enclosure adapted from **RinArtPoke** (retained strictly for personal use and excluded from all public repository files and GLBs).
- **Original Documentation, Q15–Q20 CAD & Software:** Licensed under [`LICENSE`](LICENSE) (MIT).

---

### Safety Notice
Live sensing, physical fit, structural deflection, thermal stability, anti-tip performance, and powered servo motion remain **untested on hardware**. Sampled CAD sweeps and the 10-second web GLB simulation are geometric visualizations, not validated operating limits. Keep the overhead canopy bench-supported until the cloud-only column, concealed flat-printed PETG/PETG-CF internal spars, hidden interior canopy hanger, safety tether, 72-hour creep test, and flush weighted ballast base are physically tested. Keep the `12 V` lamp circuit electrically isolated from the robot rail, install a physical servo power cutoff, and keep powered actuation disabled (`bench_verified: false`) until mechanical fit, calibration, and electrical safety are verified.
