# Build log

Recorded 31 December 2026 – 1 January 2027. Entries follow revision order, newest first.

### Q19 · Motion study & single-colour print preparation (1 January 2027)

Organized all 60 STL file entries (90 printed pieces) into nine single-colour filament groups so the model can be printed on a Bambu P1S without an AMS. Published 54 shared entries (84 pieces) in `Q19-Print.zip` while keeping the six RinArtPoke-derived personal-use meshes (`Seated body`, `Fixed cloud support`, `Lab port-1..4`), private ZIP, and full assembly GLB offline. Added 2.15 mm registration sockets for 1.75 mm filament dowels (`Alignment.csv`), internal head locating tabs with a 0.45 mm seam, and separate curved 1.2 mm eye layers (`Rim`, `White`, `Blue`, `Glint`) with guide sockets. Built and deployed the interactive 10-second pitch/yaw/roll motion viewer (`Head-Q19.glb` and `Neck-Q19.glb`, GitHub Pages deployment #5). All 60 STLs passed zero non-manifold, zero degenerate, and zero non-adjacent self-intersection checks; real slicer clearance checks (especially on the 250.4 mm lower band) and physical fit-testing remain open.

### Q18 · Mechanical dock surround (1 January 2027)

Added a four-part interlocking outer mechanical dock base (`383.9 × 366.6 mm`, adding 10 mm beneath the lab enclosure) carrying eight removable armor panels (`16× M3 × 16` button-head screws from below), eight coral/cyan accent stripes, and 16 decorative silver hex caps. Kept the front VL53L5CX ToF window clear: optical proxy ray checks confirmed zero additionally blocked rays at ±20°, ±23°, ±25°, and ±30° half-angles (zero total blocked through ±23°). Exposed pink feet preserved.

### Q17 · Exposed rounded feet (1 January 2027)

Reshaped and repositioned the lower Poké Ball feet and coral paw pads so they remain fully exposed and clear of the dark lab enclosure underneath. Updated the lab port quarters to match.

### Q16 · Clearance review & STEP inspection package (1 January 2027)

Reviewed the full 103-solid assembly as a faceted STEP/3MF inspection package and tightened mechanical clearances on the Microduck-derived neck parts (`08 neck_pitch.stl` pitch bearing relief and `09 yaw_roll_motion FT.stl` yaw servo housing relief, retaining CC BY-NC-SA 4.0) plus a 0.2 mm ToF optical proxy adjustment. Verified `0.0 mm³` neutral Boolean overlap across 11 hardware/print pairs and `23.48 mm` minimum vertical separation between the moving head and canopy lamp across 125 combined poses (yaw ±25°, pitch ±8°, roll ±7°). Split the BOM into status-tagged order states (`Trial`, `Confirm`, `Hold`, `Measure`, `Design`).

### Q15 · Dimmable overhead canopy lamp (1 January 2027)

Integrated an overhead 12 V COB LED canopy light (`23 × 35.71 mm` straight segments, 4000 K, CRI >90, nominal `6.57 W` / `0.55 A`) mounted to a DXF-cut 1.5 mm aluminium heat spreader above a 1.5 mm opal polycarbonate diffuser, carried by heat-rated inner collar and outer carrier rings. Routed the separate 12 V lamp feed down the rear spine bore (Z 373 mm) and wire chase, electrically isolated from the robot/HAT rail. Flagged independent metal spine reinforcement, mechanical retention, safety tethering, and thermal soak testing as mandatory before overhead use.

### Q14 · Edge finishing & P1S bed splits (31 December 2026)

Applied chamfers and rounded edge profiles across 17 parts while preserving bearing seats, mounting lands, and sculpted head/cloud surfaces. Added initial P1S bed-split quarters for oversized rings, upper canopy, rear spine, and lab enclosure, and re-verified reimported STLs.

### Q13 · A bearing for the nod

Added a removable pitch bridge and an 8 × 16 × 5 mm bearing. Refined the cheeks, muzzle and eye contours. The first companion controller passed eight tests with simulated inputs.

### Q12 · Clouds around the spine

Split the rear cloud cover into three sections and kept the wiring channel open. Trimmed the bottom section where it met the bowl.

### Q11 · A softer gaze

Replaced the separate blue highlights with a gradient and a single reflection in each tapered eye.

### Q10 · A simpler shell

Returned to a dark lab base. Gave the pink ball ears, a curled tail and feet. Removed the surface ornaments.

### Q9 · Moving the camera

Moved the camera from the upper shell to the lower button. The camera now stays fixed while the head turns. Tried a scalloped base.

### Q8 · Making Mew float

Lifted the torso 74 mm above the deck on a fixed cloud support. Routed the wiring up through the cloud.

### Q7 · Room for electronics

Added a Radxa ZERO 3W tray, a Robot HAT envelope, a camera plate and a time-of-flight sensor cassette.

### Q6 · The open ball

Separated the upper canopy from the lower bowl and connected both to a rear support.

### Q5 · Three axes inside the head

Adapted the Microduck replica fork and carrier for the seated body. Each HD-1910 servo drives one axis.

### Q1–Q4 · From figure to robot

Explored a seated pose, a larger hollow head, separate shell pieces and an internal neck mechanism.

## Next bench checks (Q20 roadmap)

- [ ] Run actual Bambu Studio P1S slicing checks (including brim and bed exclusion clearance) on the 250.4 mm lower band, lamp carrier, lower bowl, and seat deck.
- [ ] Print the ordered first fit-test kit (pitch fork, bridge, pedestal, bearing seats, head tab coupons, and representative eye stack) and verify bearing/dowel tolerances without power.
- [ ] Engineer and fit-check the independent continuous metal rear spine reinforcement, weighted anti-tip base anchor, mechanical cloud/dock retention, and removable 12 V service disconnect.
- [ ] Confirm supplier drawings and connector clearances for the HD-1910 servos, horn kits, bearings, Radxa ZERO 3W, Microduck Robot HAT, IMX219 camera, VL53L5CX ToF, and 12 V COB strip before purchasing.
- [ ] Measure moving head mass, holding torque, lamp thermal stability, live camera/mic/ToF sensing, and physical cutoff on a supported bench rig before enabling powered actuation.
