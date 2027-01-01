# Mew Companion — Progress Log (Q1 – Q20)

Recorded 31 December 2026 – 1 January 2027. Entries follow revision order, newest first.

### Q20 · First Prototype Readiness, Real P1S Slicing & Cloud-Only 3D-Printed Backbone (1 January 2027)

- **GitHub documentation updated & live-verified:** Updated `README.md` and `PROGRESS.md` on `Kelvinchan324/mew-companion` from Q13 through Q19 (commit `e2b6d3a`), preserving full Q1–Q13 history, credits, and the live Q19 Head/Neck motion viewer (`https://kelvinchan324.github.io/mew-companion/` verified with 0 console errors and 0 broken models/images; no private meshes uploaded).
- **Real Bambu Studio P1S slicing checks:** Flattened official `Bambu Lab P1S 0.4 nozzle` + `Textured PEI Plate` profiles (`256 × 256 × 250 mm`, `0..18 × 0..28 mm` exclusion zone, `extruder_offset: [0, 2]`) and audited actual `plate_1.gcode` extrusion bounds. Caught out-of-bed `5 mm` outer-brim collisions on `Lower band.stl` (`Y = -0.37 mm`) and `Lamp outer carrier.stl` (`Y = -0.92 mm`), and eliminated curved-eye overhang warnings (`Eye-Blue-Xminus`, `Eye-Glint-Xminus`) by switching from `Tree` to `Normal (auto)` supports at `0.12 mm Fine`.
- **First Test-Print Kit (`Factory20/Test-Print-Kit/`):** Assembled a colour-organized 13-part kit (`68.9 g`, `4.32 h` total) including four new compact Q20 calibration coupons (`Q20-Fit-Gauge-Coupon`, `Q20-Head-Tab-Test-Front/Rear`, `Q20-Eye-Socket-Coupon-Xminus`) alongside the pitch fork, bridge, pedestal, yaw/roll carrier, representative 4-layer eye stack, and a Q20 Dock retainer clip sample.
- **Pure Cloud-Only 100% 3D-Printed Backbone — zero external spine (`Q20/` & `Factory20/`):** Eliminated the external rear spine entirely (with zero `2020` metal extrusion and zero visible structural brackets behind Mew). Replaced `Rear spine-1..3` + `Spine cloud 1..3` with three solid sculpted white cloud column sections (`Q20-Cloud-Column-1..3.stl`, `I = 423,176 mm⁴` — `290.2×` Q19 section stiffness) featuring ONLY a neat `12 × 14 mm` recessed rear wire chase (`X = [-6, +6]`), a hidden XT30 disconnect bay (`Z = 312..340 mm`), and dual completely concealed internal `10.4 × 10.4 mm` vertical channels housing staggered **flat-printed** `10 × 10 mm` PETG/PETG-CF internal spars (`Q20-Cloud-Internal-Spar-A/B/C.stl`, ×2 each) that invisibly bridge every cloud-to-cloud seam. Added a 100% hidden interior canopy hanger (`Q20-Cloud-Upper-Hanger.stl`, `1.84 mm` clear of `Red canopy`, `4× M3` to the `1.5 mm` Al spreader + safety tether lug) and a flush 2-piece 3D-printed weighted ballast base (`Q20-Printed-Ballast-Base-Front/Rear.stl`, zero rear protrusion, `~1.35 kg` wheel weights/coins/washers → `1.59 kg` base mass, CoM `188.7 mm`, `29.4°–44.1°` static tip angles, `81.34 mm` clear of exposed pink feet). All `10/10` cloud-only structural STLs passed real Bambu Studio P1S G-code slicing with `0` warnings and `0` OOB/exclusion hits (`0.18 mm` nominal deflection, `0.08 MPa` @ `1.0 kg`; 72-hour creep test required before permanent overhead use).
- **Full-device interactive user-tracking viewer (`System-Q20.glb`):** Upgraded live GitHub Pages (`index.html`) to open directly on the full desktop companion lamp (using a 100% original sculpted public seated body, lower cloud cushion, and dark base so restricted RinArtPoke meshes stay offline) with animated cyan IMX219 camera cone/tracking ray, rose dock ToF cone, moving user orb, synchronized 3-DOF head gaze, and real-time telemetry HUD. Also exported a local-only `Q20/System-Q20-Private.glb` for offline `Open local GLB` preview.
- **Hardware/BOM audit (`Purchases-Q20.csv`):** Cross-checked supplier specs for HD-1910-C001, `688-ZZ` vs open `688`, non-ISO `16 × 22 × 4` bearings, Radxa ZERO 3W, Microduck Robot HAT, IMX219 v2, VL53L5CX V2, and 12 V 336-LED/m COB strip; flagged active connector/height blockers (`3.3 mm` bottom HAT connector clearance, HD-1910 AMP 2.0 exit, VL53L5CX populated depth, 22-to-15 pin CSI adapter). Nothing purchased yet.
- **Digital twin & Companion tests:** Verified `0` static overlaps across `10` cloud-only pairs, `0` dynamic collisions across all `125` combined head poses (`±25°` yaw, `±8°` pitch, `±7°` roll, min `3.03 mm` to torso, `21.91 mm` to Cloud 3, `58.07 mm` to hidden canopy hanger), exported `Q20/Mew-Q20.blend` & `Q20/Mew-Q20.glb`, and confirmed `8/8` Companion hardware-free tests passing with powered actuation strictly disabled (`bench_verified: false`).

### Q19 · Motion study & single-colour print preparation (1 January 2027)
Organized 60 STL entries (90 pieces) into nine single-colour filament groups (54 shared / 6 personal-use private), added 1.75 mm filament dowel registration sockets (`Alignment.csv`), internal head locating tabs (`0.45 mm` seam), curved 4-layer eye STLs, and deployed the 10-second `Head-Q19.glb` / `Neck-Q19.glb` motion viewer on GitHub Pages.

### Q18 · Mechanical dock surround (1 January 2027)
Added four-part interlocking outer dock (`383.9 × 366.6 mm`) with eight removable bolted armor panels, cyan/coral stripes, silver hex caps, and verified zero added ToF obstruction through ±23°.

### Q17 · Exposed rounded feet (1 January 2027)
Reshaped and lifted lower Poké Ball feet and coral pads to stay fully exposed and clear of the lower lab enclosure.

### Q16 · Clearance review & STEP inspection package (1 January 2027)
Resolved pitch bearing and yaw case reliefs on `08 neck_pitch.stl` and `09 yaw_roll_motion FT.stl`, verified `0.0 mm³` neutral Boolean overlaps across 11 pairs, and verified `23.48 mm` minimum vertical lamp clearance across 125 poses.

### Q15 · Dimmable overhead canopy lamp (1 January 2027)
Integrated 12 V 4000 K COB canopy light (`23 × 35.71 mm` segments, `6.57 W`) on a DXF-cut `1.5 mm` aluminium spreader and opal polycarbonate diffuser with separate isolated external dimmer/supply.

### Q14 · Edge finishing & P1S bed splits (31 December 2026)
Chamfered/filleted 17 parts while preserving bearing seats and mounting lands; added initial P1S bed splits.

### Q13 · A bearing for the nod (31 December 2026)
Added removable pitch bridge and `688` (`8 × 16 × 5 mm`) fourth bearing; refined face/eye contours; first Companion controller passed 8/8 hardware-free tests.

### Q1–Q12 · Concept to 3-axis companion (31 December 2026)
Seated figure, hollow 2-piece head, Microduck-derived 3-axis HD-1910 neck, open Poké Ball canopy/bowl, Radxa ZERO 3W & Robot HAT tray, fixed lower-ball IMX219 camera, VL53L5CX ToF cassette, floating cloud support, and 3-section rear cloud spine.
