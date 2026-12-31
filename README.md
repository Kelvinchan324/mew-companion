<div align="center">

# Mew Companion — 3-DOF Desktop Companion Robot

*Desktop companion robot inspired by Mew, featuring a three-axis HD-1910 neck drive, fixed lower-ball camera, and reactive behaviour.*

[![PROJECT SHOWCASE](https://img.shields.io/badge/LIVE%20SHOWCASE-GITHUB%20PAGES-0EA5E9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://kelvinchan324.github.io/mew-companion/)
[![BUILD LOG](https://img.shields.io/badge/BUILD%20LOG-Q6%20%E2%86%92%20Q13-7C3AED?style=for-the-badge&logo=markdown&logoColor=white)](PROGRESS.md)
[![PARTS BOM](https://img.shields.io/badge/PARTS%20BOM-MEW--Q13%20CSV-10B981?style=for-the-badge)](Mew-Q13-purchases.csv)
<br/>
[![HARDWARE](https://img.shields.io/badge/HARDWARE-RADXA%20ZERO%203W%20%C2%B7%20HD--1910-F59E0B?style=for-the-badge&logo=raspberrypi&logoColor=white)](#details-and-logs)
[![VERIFICATION](https://img.shields.io/badge/BLENDER%205.1%20%26%20TESTS-8%2F8%20PASSING-EF4444?style=for-the-badge&logo=blender&logoColor=white)](checks.txt)

</div>

---

**Hardware:** Radxa ZERO 3W (2 GB) · Microduck Robot HAT · 3× Feetech HD-1910 bus servos (pitch / yaw / roll) · IMX219 MIPI CSI camera · VL53L5CX ToF sensor.

## Assembly and mechanism gallery

| Full Q13 assembly | Q13 face & shell contours | Q13 three-axis head drive |
| :---: | :---: | :---: |
| <img src="Mew-Q13.png" width="260" alt="Full Q13 assembly render" /> | <img src="Face-Q13.png" width="260" alt="Q13 face contours" /> | <img src="Drive-Q13.png" width="260" alt="Q13 three-axis drive" /> |
| Floating torso on rear cloud spine with lower camera ball | Refined cheeks, muzzle, and tapered eye contours | Three HD-1910 servos for pitch, yaw, and roll |

| Q13 removable pitch bridge & bearing | Q12 fixed lower-ball camera | Q12 three-section cloud spine |
| :---: | :---: | :---: |
| <img src="Bearing-Q13.png" width="260" alt="Q13 pitch bridge and 688 bearing" /> | <img src="Camera-Q12.png" width="260" alt="Q12 fixed lower-ball camera" /> | <img src="Spine-Q12.png" width="260" alt="Q12 three-section cloud spine" /> |
| Removable pitch bridge with 688 (8 x 16 x 5 mm) fourth bearing | Camera mounted in lower button so view stays fixed during head turns | Split rear cloud cover keeping the internal wiring channel open |

## Layout

| Path | Role |
| --- | --- |
| [`index.html`](index.html) | Project showcase page published via GitHub Pages |
| [`PROGRESS.md`](PROGRESS.md) | Full chronological build log (`Q6` through `Q13`) |
| [`Mew-Q13-purchases.csv`](Mew-Q13-purchases.csv) | Complete BOM, verification notes, and reference links |
| [`checks.txt`](checks.txt) | Blender 5.1.1 geometry, manifold, bridge pose (27), and cloud gap (125) checks |
| [`tests.txt`](tests.txt) | Simulated companion controller unit test output (`8/8` passing) |
| [`cad/`](cad/) | Reserved for source CAD and 3D-printable STL/STEP exports (upcoming) |
| [`software/`](software/) | Reserved for controller code, servo drivers, and calibration files (upcoming) |
| `*-Q12.png`, `*-Q13.png` | Assembly and sub-mechanism renders (kept at root for GitHub Pages) |

## Verification summary (Q13 · 31 December 2026)

| Check | Scope | Result | Artifact |
| --- | --- | --- | --- |
| Mesh & STL hygiene | `neck_pitch`, `Pitch bridge`, `Mew pitch pedestal`, `Face-shell`, `Spine cloud 1-3` | `0` non-manifold, `0` bad edges | [checks.txt](checks.txt) |
| Bridge pose clearance | 27 sampled pitch / yaw / roll combinations | Pass (mating faces included) | [checks.txt](checks.txt) |
| Rear cloud separation | 125 sampled poses, front-to-back Y gap | Min separation `16.76 mm` | [checks.txt](checks.txt) |
| Companion controller | 8 unit tests (`adaptation`, `events`, `lead`, `limits`, `mock`, `reject`, `rest`, `sounds`) | `8/8` OK (`0.091 s`) | [tests.txt](tests.txt) |

## Details and logs

<details open>
<summary><strong>Core hardware BOM (highlights from Mew-Q13-purchases.csv)</strong></summary>

| Status | Qty | Component | Notes |
| --- | ---: | --- | --- |
| Core | 3 | Feetech HD-1910 bus servos | Pitch, yaw, roll (4 horn positions incl. support side) |
| Core | 1 | Radxa ZERO 3W (2 GB, no eMMC) + 64 GB microSD | 65 x 30 mm tray reference |
| Verify | 1 | Assembled Microduck Robot HAT | HD-1910 bus, power path, onboard mic & amp |
| Fit test | 3 | 16 x 22 x 4 mm bearings | Main fork and carrier seats |
| Fit test | 1 | 688 bearing (8 x 16 x 5 mm) | Q13 removable pitch bridge fourth bearing |
| Fit test | 1 | IMX219 MIPI CSI Camera v2 + 22-pin ribbon | Fixed lower-ball mount (25 x 24 mm) |
| Fit test | 1 | VL53L5CX ToF module | 15.8 x 10 mm body in sensor cassette |

See the full checklist and fastener notes in [Mew-Q13-purchases.csv](Mew-Q13-purchases.csv).

</details>

<details>
<summary><strong>Build log summary (Q6 – Q13)</strong></summary>

- **Q13 — A bearing for the nod:** Added removable pitch bridge and 688 (8 x 16 x 5 mm) bearing; refined cheeks, muzzle, and eye contours; first simulated companion controller passed 8/8 tests.
- **Q12 — Clouds around the spine:** Split rear cloud cover into 3 sections with an open wiring channel; trimmed lower section against the bowl.
- **Q11 — A softer gaze:** Replaced separate eye highlights with gradient and single reflection in each tapered eye.
- **Q10 — A simpler shell:** Returned to dark lab base; added ears, curled tail, and feet; removed surface ornaments.
- **Q9 — Moving the camera:** Moved camera from upper shell to lower button so the camera stays fixed while the head turns.
- **Q8 — Making Mew float:** Lifted torso 74 mm above the deck on a fixed cloud support with internal wiring route.
- **Q7 — Room for electronics:** Added Radxa ZERO 3W tray, Robot HAT envelope, camera plate, and ToF cassette.
- **Q6 — The open ball:** Separated upper canopy from lower bowl and connected both to a rear support.

Full entries: [PROGRESS.md](PROGRESS.md).

</details>

<details>
<summary><strong>Credits and license</strong></summary>

Independent fan project. Figure and base adapted from RinArtPoke. The modified fork and carrier build on [Microduck replica CAD](https://github.com/fanhao375/microduck-replica-cad) by 机械行者Robo and Pollen Robotics, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Q13 additions include a journal, removable pitch bridge, and shell supports.

</details>

## Safety and status

Live sensing, load capacity, physical fit, and powered servo motion still require bench testing. Sampled CAD angles in `checks.txt` are geometric checks, not validated operating limits. Always use a regulated supply with a physical servo cutoff and confirm a separate 5 V path to the Radxa ZERO 3W before powering the servo bus.
