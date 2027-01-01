<div align="center">

# Mew Companion — 3-DOF Desktop Companion Robot & Canopy Lamp

*Single-colour printable (no AMS) 3-DOF desktop companion robot and dimmable overhead Poké Ball lamp — featuring fixed lower-ball camera & ToF tracking and a 100% 3D-printed cloud-only rear column (zero external spine).*

[![LIVE 3D VIEWER](https://img.shields.io/badge/LIVE%203D%20VIEWER-GITHUB%20PAGES-0EA5E9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://kelvinchan324.github.io/mew-companion/)
[![DOWNLOAD Q20 STLs](https://img.shields.io/badge/DOWNLOAD%20Q20%20PRINT%20ZIP-59%20PUBLIC%20STLs-7C3AED?style=for-the-badge)](cad/releases/Q20-Print-Public.zip)
[![TEST PRINT KIT](https://img.shields.io/badge/START%20HERE%3A%20TEST--PRINT%20KIT-13%20PARTS%20%C2%B7%2068.9g-F59E0B?style=for-the-badge)](cad/releases/Q20-Test-Print-Kit.zip)
[![BOM & BUY LIST](https://img.shields.io/badge/BOM%20%26%20BUY%20LIST-Purchases.csv-10B981?style=for-the-badge)](bom/Purchases.csv)

</div>

| Live Full-Device Tracking (`System-Q20.glb`) | Pure Cloud-Only Back & Wire Chase (`Q20`) | Starter Test-Print Kit (`68.9 g · 4.3 h`) |
| :---: | :---: | :---: |
| <a href="https://kelvinchan324.github.io/mew-companion/"><img src="assets/images/System-Q20-Tracking.png" width="270" alt="Full Mew Companion tracking a moving user with fixed camera and ToF sensor" /></a> | <img src="assets/images/Q20-Reinforcement-Public.png" width="270" alt="Q20 pure cloud-only rear column with recessed wire chase and zero external spine" /> | <img src="assets/images/Q20-Test-Print-Kit.png" width="270" alt="Q20 13-part colour-organized First Test-Print Kit for Bambu P1S" /> |

---

## Newest Update — `Q20` (1 January 2027)

- **Zero External Rear Spine (100% 3D-Printed):** Replaced the old thin external spine with a **base-anchored 3-piece solid white cloud column** featuring only a neat `12 × 14 mm` rear wire chase, hidden XT30 disconnect bay, and **dual concealed flat-printed PETG/PETG-CF internal spars** anchored `10 mm` deep inside a flush 2-piece weighted ballast base.
- **Triple-Reinforced Upper Poké Ball Cradle:** Added a flared white cloud corbel under the rear Poké Ball rim, a concealed flat-printed `Q20-Cloud-Corbel-Bracket` locked onto both internal spars, and a `130°`-arc deep-ribbed interior canopy hanger (`6× M3` spreader bolts + `2× M4` vertical sandwich tie-bolts, zero cuts to `Pink canopy`).
- **Ready-to-Print P1S Bundles:** Packaged [`Q20-Test-Print-Kit.zip`](cad/releases/Q20-Test-Print-Kit.zip) (`13` parts, `68.9 g`) and [`Q20-Print-Public.zip`](cad/releases/Q20-Print-Public.zip) (`59` shared STLs across `9` spools). All `11/11` new Q20 structural STLs and all `13` test-kit STLs passed real Bambu Studio P1S G-code checks (`0` warnings, `0` OOB hits, `19/19` static pairs `0` overlap, `125` head poses `0` collisions).
- **Live Full-Device 3D Viewer:** [GitHub Pages](https://kelvinchan324.github.io/mew-companion/) now previews the entire robot tracking a moving user via its fixed lower-ball IMX219 camera and dock ToF sensor.

Full history (Q1–Q20): [`PROGRESS.md`](PROGRESS.md) · Full validation & P1S G-code data: [`docs/Validation-Report.md`](docs/Validation-Report.md)

---

## What Files to Print (No AMS Required)

### Step 1 — Print the Starter Test-Print Kit First (`68.9 g` · `4.32 h`)
Download **[`cad/releases/Q20-Test-Print-Kit.zip`](cad/releases/Q20-Test-Print-Kit.zip)** (or browse [`cad/test-print-kit/`](cad/test-print-kit/)) and follow **[`Test-Print-Checklist.md`](cad/test-print-kit/Test-Print-Checklist.md)** before printing large shells:

| Order | Spool | Files | Purpose |
| :---: | :--- | :--- | :--- |
| **1** | `03-Graphite` | `Q20-Fit-Gauge-Coupon.stl` (`9.1 g`) | Check `1.75 mm` dowel slip fit, `688-ZZ` & `16×22×4` bearings, M3/M2.5 pilots |
| **2** | `03-Graphite` | `Pitch bridge`, `08 neck_pitch`, `Mew pitch pedestal`, `09 yaw_roll_motion FT` (`31.3 g`) | Unpowered pitch joint & bearing seat dry-fit |
| **3** | `01-Pink` | `Q20-Head-Tab-Test-Front` + `Rear` (`4.0 g`) | Prove `0.45 mm` head seam before printing 15.5 h full shells |
| **4** | `Pink` / `Graphite` / `White` / `Blue` | `Q20-Eye-Socket-Coupon-Xminus` + 4-layer `Xminus` eye stack (`21.2 g`) | Prove curved eye layers (**use `0.12 mm Fine` + `Normal (auto)` supports**) |
| **5** | `03-Graphite` | `Q20-Dock-Retainer-Clip.stl` (`3.3 g`) | Check M4 clearance & captive hex-nut pocket |

### Step 2 — Print the Full Q20 Single-Colour Set (`59` Public STLs)
Download **[`cad/releases/Q20-Print-Public.zip`](cad/releases/Q20-Print-Public.zip)** (organized into `01-Pink` through `09-Cyan`, plus `DXF/` and guides) and reference **[`bom/Print-list.csv`](bom/Print-list.csv)** and **[`bom/Alignment.csv`](bom/Alignment.csv)** (`1.75 mm` filament dowel pin map). Individual Q20 structural STLs are also in [`cad/q20-reinforcement/`](cad/q20-reinforcement/).

**Critical Bambu Lab P1S Slicing Rules (G-Code Verified):**
- **`Lower band.stl` (`250.4 mm`) & `Lamp outer carrier.stl` (`246.0 mm`):** Do **NOT** use a `5 mm` outer brim (goes out of bed at `Y < 0`). Use **inner brim only (`5 mm`)** or **≤ `2 mm` outer brim**.
- **Curved Eye Layers:** Slice at **`0.12 mm Fine`** with **`Normal (auto)` (`35°`) supports** — not Tree supports.
- **Load-Bearing Q20 Parts:** Print `Q20-Cloud-Internal-Spar-A/B/C` (`×2` each), `Q20-Cloud-Corbel-Bracket`, and `Q20-Cloud-Upper-Hanger` **FLAT on the bed** in **PETG-CF, PETG, or ASA** (`5 walls`); print `Q20-Cloud-Column-1/2/3` in **White PETG** (not weak basic PLA).

> **Public vs. Personal-Use Files:** Six licensed RinArtPoke-derived personal-use meshes (`Seated body.stl`, `Fixed cloud support.stl`, `Lab port-1..4.stl`) are excluded from this public repository.

---

## Where to Find the BOM & What to Buy

- **Complete shopping & status list:** **[`bom/Purchases.csv`](bom/Purchases.csv)**
- **Detailed dimensions, connector clearances & traps:** **[`docs/Hardware-BOM-Audit.md`](docs/Hardware-BOM-Audit.md)**

> **HOLD BEFORE BUYING:** Print the `68.9 g` test kit first and confirm vendor drawings for the **Microduck Robot HAT** (Feetech TTL revision & `3.3 mm` bottom connector clearance), **HD-1910 AMP 2.0 cable exit**, and **tabless `15.8 × 10 mm` VL53L5CX** depth before ordering electronics.

| Category | What to Buy (Key Items from [`bom/Purchases.csv`](bom/Purchases.csv)) | Important Spec / Ordering Trap |
| :--- | :--- | :--- |
| **3-DOF Neck & Bearings** | `3×` Feetech `HD-1910-C001` servos + `4` circular 16 mm horn positions · `1× 688-ZZ/2RS` (`8×16×5 mm`) · `3× 16×22×4 mm` thin-section bearings · `2× M3×16` | Buy **`688-ZZ/2RS` (`5 mm` wide)** — *not* 4 mm open `688`. **`16×22×4 mm` is non-ISO** (*not* `6702`/`6703`). |
| **Compute & Sensors** | `1×` Radxa ZERO 3W (`2 GB`) + `64 GB` microSD · `1×` Microduck Robot HAT *(HOLD)* · `1×` IMX219 Camera v2 + 22-to-15 pin CSI FFC (`250–300 mm`) · `1×` VL53L5CX (`VL53L5X V2`) ToF | Confirm **Feetech TTL** HAT revision, fixed-focus camera (*no M12 lens*), and **tabless `15.8 × 10 mm`** ToF board. |
| **Power & Isolation** | `1×` Regulated robot supply (`6.0–7.4 V`, `≥ 6 A` peak) + inline DC fuse + physical servo cutoff switch · AMP 2.0 3-pin harness | Keep completely electrically isolated from the `12 V` lamp circuit. |
| **Overhead 12 V Lamp** | `1 m` `12 V` 4000 K COB strip (`336 LED/m`, `8 mm`, `35.71 mm` cut) · Laser-cut `1.5 mm` Al spreader & `1.5 mm` opal PC diffuser ([`cad/dxf/`](cad/dxf/)) · Certified `12 V ≥ 1.5 A` adapter + inline dimmer | Dimmer must be **`≥ 2 kHz` PWM or constant-current** to avoid camera banding. |
| **Q20 Structure & Assembly** | `3× M4×24`, `2× M4×35`, `2× M4×45`, `4× M4×28` + `11× M4` nuts · `6× M3×10` + nylocs + nylon washers · `16× M3×16` (Dock) · 2-part epoxy · `~1.35 kg` stick-on wheel weights/coins/washers · `1` pair **XT30** · `6× Ø20 mm` silicone pads · safety tether · `1.75 mm` filament offcuts | Zero `2020` extrusion or metal cutting needed — all structural brackets are 3D-printed. |

---

## Where to Find Everything in This Repo

| Folder / File | What's Inside |
| :--- | :--- |
| **[`cad/releases/`](cad/releases/)** | One-click **`Q20-Test-Print-Kit.zip`** (`13` STLs) and **`Q20-Print-Public.zip`** (`59` shared STLs) |
| **[`cad/test-print-kit/`](cad/test-print-kit/)** | Individual starter kit STLs + [`Test-Print-Checklist.md`](cad/test-print-kit/Test-Print-Checklist.md) |
| **[`cad/q20-reinforcement/`](cad/q20-reinforcement/)** | All `11` new Q20 cloud-column, internal spar, corbel, canopy hanger & ballast base STLs |
| **[`cad/dxf/`](cad/dxf/)** | Laser-cut DXFs for the `1.5 mm` aluminium lamp spreader & `1.5 mm` opal diffuser |
| **[`bom/`](bom/)** | [`Purchases.csv`](bom/Purchases.csv) (buy list), [`Print-list.csv`](bom/Print-list.csv) (spool manifest), [`Alignment.csv`](bom/Alignment.csv) (dowel map) |
| **[`docs/`](docs/)** | [`Assembly.md`](docs/Assembly.md), [`Hardware-BOM-Audit.md`](docs/Hardware-BOM-Audit.md), [`Validation-Report.md`](docs/Validation-Report.md), raw P1S/CAD logs |
| **[`software/`](software/)** | Companion controller (`mew.py`), safety-gated driver (`drive.py`), `8/8` hardware-free tests (`test_mew.py`, `bench_verified: false`) |

---

### Credits, Licensing & Safety Notice

- **Author & Original CAD/Code/Docs:** Independent fan prototype by **Kelvin Chan** ([`LICENSE`](LICENSE), MIT).
- **Microduck Mechanism (`CC BY-NC-SA 4.0`):** `08 neck_pitch.stl` and `09 yaw_roll_motion FT.stl` adapted from [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by **机械行者Robo** and **Pollen Robotics** ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).
- **Private Meshes:** Seated figure, fixed cloud support, and lab base adapted from **RinArtPoke** (personal use only; excluded from this repo).
- **Safety:** Physical fit, 72-hour polymer creep, 60-minute lamp thermal soak, anti-tip stability, and powered servo motion remain **untested on hardware**. Keep the overhead canopy bench-supported with a secondary safety tether until creep and thermal tests pass, keep the `12 V` lamp isolated from the robot power rail, install a physical DC servo cutoff, and leave `bench_verified: false` until physical fit and calibration are verified.
