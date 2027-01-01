<div align="center">

# Mew Companion — 3-DOF Desktop Companion Robot & Lamp

*Desktop companion robot and dimmable canopy lamp inspired by Mew, featuring a three-axis HD-1910 neck drive, fixed lower-ball camera, and single-colour printable kit.*

[![PROJECT SHOWCASE](https://img.shields.io/badge/LIVE%20MOTION%20VIEWER-GITHUB%20PAGES-0EA5E9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://kelvinchan324.github.io/mew-companion/)
[![BUILD LOG](https://img.shields.io/badge/BUILD%20LOG-Q1%20%E2%86%92%20Q19-7C3AED?style=for-the-badge&logo=markdown&logoColor=white)](PROGRESS.md)
[![PARTS BOM](https://img.shields.io/badge/PARTS%20BOM-Q19%20PURCHASES%20CSV-10B981?style=for-the-badge)](Purchases.csv)
<br/>
[![PRINT KIT](https://img.shields.io/badge/PUBLIC%20PRINT%20KIT-54%20STLS%20%C2%B7%20NO%20AMS-F59E0B?style=for-the-badge)](Q19-Print.zip)
[![VERIFICATION](https://img.shields.io/badge/BLENDER%205.1%20%26%20TESTS-8%2F8%20PASSING-EF4444?style=for-the-badge&logo=blender&logoColor=white)](tests.txt)

</div>

---

**Current published revision:** `Q19` (1 January 2027) — interactive 10-second pitch/yaw/roll motion study ([live viewer](https://kelvinchan324.github.io/mew-companion/)), single-colour printable kit (`54` public STL entries / `84` printed pieces across `9` filament groups; `60` entries / `90` pieces including the `6` private personal-use meshes), `1.75 mm` filament dowel registration map, curved four-layer eye stack, and head locating tabs.

**Hardware target:** Radxa ZERO 3W (2 GB, no eMMC) · Microduck Robot HAT (Feetech revision) · 3× Feetech HD-1910 bus servos (pitch / yaw / roll) · 1× 688 (8 × 16 × 5 mm) + 3× 16 × 22 × 4 mm bearings · IMX219 MIPI CSI camera · VL53L5CX ToF sensor · 12 V 4000 K COB canopy lamp on separate external dimmer/supply.

## Assembly and mechanism gallery

| Q18 mechanical dock & exposed feet | Full Q13 assembly | Q13 face & shell contours |
| :---: | :---: | :---: |
| <img src="Dock-Q18.png" width="260" alt="Q18 mechanical dock surround with exposed pink feet" /> | <img src="Mew-Q13.png" width="260" alt="Full Q13 assembly render" /> | <img src="Face-Q13.png" width="260" alt="Q13 face contours" /> |
| Four-part mechanical dock with eight removable panels, ToF window, and exposed rounded feet | Floating torso on rear cloud spine with lower camera ball | Refined cheeks, muzzle, and tapered eye contours |

| Q13 three-axis head drive | Q13 removable pitch bridge & bearing | Q12 fixed camera & cloud spine |
| :---: | :---: | :---: |
| <img src="Drive-Q13.png" width="260" alt="Q13 three-axis drive" /> | <img src="Bearing-Q13.png" width="260" alt="Q13 pitch bridge and 688 bearing" /> | <img src="Camera-Q12.png" width="260" alt="Q12 fixed lower-ball camera" /> |
| Three HD-1910 servos for pitch, yaw, and roll | Removable pitch bridge with 688 (8 × 16 × 5 mm) fourth bearing | Camera mounted in lower button so view stays fixed during head turns ([Spine-Q12.png](Spine-Q12.png)) |

## Layout

| Path | Role |
| --- | --- |
| [`index.html`](index.html) | Live GitHub Pages Q19 motion viewer (`Head-Q19.glb` / `Neck-Q19.glb` + local GLB preview) |
| [`Head-Q19.glb`](Head-Q19.glb), [`Neck-Q19.glb`](Neck-Q19.glb) | Public 10-second animated 3-axis CAD motion studies (no private source meshes embedded) |
| [`Q19-Print.zip`](Q19-Print.zip) | Public single-colour print package (`54` shared STL entries, `84` pieces, docs, DXFs, Companion software) |
| [`Assembly.md`](Assembly.md) | Q19 single-colour printing, `1.75 mm` dowel registration, eye layering, and assembly guide |
| [`Print-list.csv`](Print-list.csv) | Complete Q19 60-entry / 90-piece filament manifest (`54` shared, `6` marked personal only) |
| [`Alignment.csv`](Alignment.csv) | World-coordinate `1.75 mm` registration pin and eye-guide socket map |
| [`Purchases.csv`](Purchases.csv) | Current Q19 hardware, fastener, electronics, lamp, and structure BOM (replaces historical [`Mew-Q13-purchases.csv`](Mew-Q13-purchases.csv)) |
| [`PROGRESS.md`](PROGRESS.md) | Full chronological build log (`Q1` through `Q19`) |
| [`checks.txt`](checks.txt) | Q13 Blender 5.1.1 geometry, manifold, 27-pose bridge, and 125-pose rear cloud clearance checks |
| [`tests.txt`](tests.txt) | Hardware-free companion controller unit test output (`8/8` passing) |
| [`cad/`](cad/) | Reserved for parametric/bench-verified CAD updates |
| [`software/`](software/) | Reserved for bench-verified controller releases (current prototype scripts bundled inside `Q19-Print.zip`) |
| `Dock-Q18.png`, `*-Q12.png`, `*-Q13.png` | Assembly and sub-mechanism renders (kept at root for GitHub Pages) |

> **Public vs. personal assets:** The six licensed RinArtPoke-derived personal-use meshes (`Seated body.stl`, `Fixed cloud support.stl`, and `Lab port-1..4.stl`), the full private assembly GLB, and the private package ZIP are intentionally excluded from this public repository.

## Verification summary (through Q19 · 1 January 2027)

| Check | Scope | Result | Reference |
| --- | --- | --- | --- |
| Q19 STL mesh hygiene | All `60` exported STLs (`54` public + `6` private) | `0` non-manifold edges, `0` degenerate faces, `0` non-adjacent intersections | `Docs/Mesh-checks.txt` in [`Q19-Print.zip`](Q19-Print.zip) |
| Q19 animated GLB | `Head-Q19.glb` & `Neck-Q19.glb` (10 s, 24 fps, 3 axes) | Verified in GitHub Pages deployment #5; no private meshes | [Live viewer](https://kelvinchan324.github.io/mew-companion/) |
| Q18 dock & ToF optical rays | Four-part mechanical dock + 8 armor panels, ±20°/±23°/±25°/±30° | `0` additionally blocked rays at all tested half-angles (`0` total blocked through ±23°) | `Docs/Q18-Checks.txt` in [`Q19-Print.zip`](Q19-Print.zip) |
| Q16 neutral fit & lamp sweep | 11 hardware/print pairs; 125-pose lamp clearance (±25° yaw, ±8° pitch, ±7° roll) | `0.0 mm³` neutral Boolean overlap; `23.48 mm` min vertical lamp clearance | `Docs/Review-Checks.txt` in [`Q19-Print.zip`](Q19-Print.zip) |
| Q13 bridge & cloud separation | 27-pose pitch bridge; 125-pose rear cloud Y separation | Pass; `16.76 mm` min rear cloud gap | [`checks.txt`](checks.txt) |
| Companion controller | 8 hardware-free unit tests (`adaptation`, `events`, `lead`, `limits`, `mock`, `reject`, `rest`, `sounds`) | `8/8` OK (`0.08–0.09 s`), powered output disabled by default | [`tests.txt`](tests.txt) |

*Note: Watertight STL checks and sampled CAD sweeps do not certify printability, brim clearance, structural strength, thermal margin, or powered motion. Slicer checks on large parts (especially the `250.4 mm` lower band) and physical bench fit-testing are required before fabrication or power-on.*

## Details and logs

<details open>
<summary><strong>Core hardware BOM highlights (from Purchases.csv)</strong></summary>

| Status | Qty | Component | Notes |
| --- | ---: | --- | --- |
| Confirm variant | 3 | Feetech HD-1910 bus servos + 4 horn positions | `34 × 20 × 23 mm` envelope; verify exact suffix, cable exit, and peak current before ordering |
| Confirm header | 1 | Radxa ZERO 3W (2 GB, no eMMC) + 64 GB microSD | `65 × 30 × 1.6 mm` board; verify CSI ribbon bend and plug access |
| Hold | 1 | Assembled Microduck Robot HAT | Verify Feetech-compatible populated revision, GPIO stack height, power path, and bus plugs |
| Trial | 3 | `16 × 22 × 4 mm` thin-section bearings | Main fork and carrier seats; physical horn/race fit check required |
| Trial | 1 | `688` series bearing (`8 × 16 × 5 mm`) | Q13 removable pitch bridge fourth bearing (`688-ZZ` / `688-2RS` 5 mm width) |
| Confirm drawing | 1 | IMX219 MIPI CSI Camera v2 + 22-pin ribbon | Fixed lower-ball mount (`25 × 24 mm`); verify 22-pin to 15-pin FFC orientation |
| Confirm drawing | 1 | VL53L5CX ToF module (`VL53L5X V2`) | `15.8 × 10 mm` PCB in lower cassette; verify populated thickness and cable exit |
| Confirm pitch / Cut | 1 set | 12 V 4000 K COB LED strip (`336 LED/m`, 8 mm) + 1.5 mm Al spreader & opal PC diffuser | Separate external regulated 12 V DC adapter + inline dimmer (`6.57 W` nominal); never tie to HAT/servo rail |
| Design | 1 set | Independent metal spine reinforcement, end brackets, safety tether & base ballast | Required before any overhead canopy mounting |

See the complete status-tagged checklist in [`Purchases.csv`](Purchases.csv).

</details>

<details>
<summary><strong>Build log summary (Q1 – Q19)</strong></summary>

- **Q19 — Motion viewer & single-colour print kit:** Organized `60` STL entries (`54` public / `6` private) into `9` single-colour filament groups (no AMS); added `1.75 mm` filament dowel sockets (`Alignment.csv`), internal head locating tabs, curved 4-layer eye STLs, and published the interactive 10-second `Head-Q19.glb` / `Neck-Q19.glb` motion viewer.
- **Q18 — Mechanical dock surround:** Added four-part interlocking outer dock base (`383.9 × 366.6 mm`) with eight removable bolted armor panels, cyan/coral stripes, silver hex caps, and verified zero added ToF obstruction through ±23°.
- **Q17 — Exposed rounded feet:** Reshaped and lifted the lower Poké Ball feet and coral pads to stay fully exposed and clear of the lower lab enclosure.
- **Q16 — Fit review & STEP export:** Resolved pitch bearing and yaw case clearances on the neck fork and carrier, verified `0.0 mm³` neutral Boolean overlaps across 11 hardware pairs, and verified `23.48 mm` minimum vertical lamp clearance across 125 poses.
- **Q15 — Dimmable canopy lamp:** Added overhead 12 V COB LED canopy lighting (`23 × 35.71 mm` segments on a `1.5 mm` aluminium spreader behind an opal polycarbonate diffuser) with heat-rated carrier/collar and external dimmer guide.
- **Q14 — Edge finishing & P1S splits:** Chamfered/filleted 17 parts while preserving bearing seats and mounting lands; added initial P1S bed-split sections for oversized rings, dome, spine, and lab port.
- **Q13 — A bearing for the nod:** Added removable pitch bridge and 688 (`8 × 16 × 5 mm`) fourth bearing; refined cheeks, muzzle, and eye contours; first simulated companion controller passed `8/8` tests.
- **Q12 — Clouds around the spine:** Split rear cloud cover into 3 sections with an open wiring channel; trimmed lower section against the bowl.
- **Q11 — A softer gaze:** Replaced separate eye highlights with gradient and single reflection in each tapered eye.
- **Q10 — A simpler shell:** Returned to dark lab base; added ears, curled tail, and feet; removed surface ornaments.
- **Q9 — Moving the camera:** Moved camera from upper shell to lower button so the camera stays fixed while the head turns.
- **Q8 — Making Mew float:** Lifted torso 74 mm above the deck on a fixed cloud support with internal wiring route.
- **Q7 — Room for electronics:** Added Radxa ZERO 3W tray, Robot HAT envelope, camera plate, and ToF cassette.
- **Q6 — The open ball:** Separated upper canopy from lower bowl and connected both to a rear support.
- **Q1–Q5 — From figure to 3-axis head:** Explored seated pose, hollow head shells, and adapted the Microduck replica fork and carrier for three HD-1910 servos.

Full entries: [`PROGRESS.md`](PROGRESS.md).

</details>

<details>
<summary><strong>Credits and license</strong></summary>

Independent fan prototype by Kelvin Chan. Figure, seated body, fixed cloud support, and lab enclosure adapted from RinArtPoke (retained for personal use only and excluded from public uploads). The modified neck fork and carrier (`08 neck_pitch.stl`, `09 yaw_roll_motion FT.stl`, including the Q13 journal and Q16 clearance reliefs) build on [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by 机械行者Robo and Pollen Robotics, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Repository documentation and original code are under [`LICENSE`](LICENSE).

</details>

## Safety and status

Live sensing, load capacity, thermal performance, anti-tip stability, physical fit, and powered servo motion remain **untested on hardware**. Sampled CAD angles and the 10-second GLB motion study are geometric visualizations, not validated operating limits. Keep the overhead canopy lamp bench-supported until an independent continuous metal spine reinforcement, mechanical retention, and weighted anti-tip base are engineered and tested. Always use a regulated supply with a physical servo power cutoff, keep the 12 V lamp circuit electrically isolated from the robot/HAT rail, and leave powered actuation disabled until mechanical fit, calibration, retention, and electrical safety are verified.
