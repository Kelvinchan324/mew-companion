# Q20 Hardware & BOM Verification Audit

**Status:** Pre-purchase verification pass — **DO NOT BUY ANYTHING YET.**  
Every core hardware item was checked against published supplier/manufacturer specifications and compared against the actual Q18/Q19/Q20 CAD envelopes (`Mew-Q18.blend` / `Mew-Q20.blend`).

---

## Component-by-Component Audit

### 1. Feetech HD-1910 Bus Servos (`3×`) & Horn Kits (`4` positions)
- **Supplier spec (`HD-1910-C001`):** Dual-axis coreless metal-gear TTL serial bus servo (1 Mbps half-duplex, 12-bit 4096-tick magnetic encoder, IDs 1–253). Body **`34 × 20 × 23 mm`**, ~`29–30 mm` across dual 16 mm circular horns (25T, `4.95 mm` spline OD), `21 ± 2 g`.
- **Electrical ratings:** `4.0–8.4 V`. At `6.0 V`: `12 kg·cm` stall / `3.0 kg·cm` rated (`690 mA`) / `1.6 A` stall. At `7.4 V`: `15 kg·cm` stall / `3.7 kg·cm` rated (`900 mA`) / `2.0 A` stall. **Combined 3-servo worst-case stall current = `4.8 A @ 6.0 V` / `6.0 A @ 7.4 V`.**
- **CAD match:** Body (`34 × 20 × 23 mm`) and horns (`16 OD × 3 mm`, `29 mm` across) match Q19/Q20 CAD.
- **PROVISIONAL / UNVERIFIED FLAGS:**
  - **Connector clearance (HIGH):** Uses **3-pin 2.0 mm pitch (AMP 2.0 / JST-PH spacing)** dual daisy-chain connectors. CAD models bare rectangular servo blocks with **zero plug or cable bend keepout**. `02 HD1910` has only **`4.60 mm`** to `Mew roll cradle`, and `01`/`03` are seated flush (`0.00 mm`) against `Mew pitch pedestal` / `Mew roll cradle`. Confirm exact cable exit face and plug depth before finalizing prints.
  - Confirm exact vendor suffix (`HD-1910-C001`), mounting pattern (`30 × 16 mm` vs flange tabs), included horn hardware, and fastener thread sizes.

### 2. Bearings (`1× 688` + `3× 16 × 22 × 4 mm`)
- **`688-ZZ` / `688-2RS` (`1×`, pitch bridge):** Confirmed standard ISO **`8 ID × 16 OD × 5 mm`**. Matches Q19 `Pitch bridge` (`16.08 mm` bore) and `08 neck_pitch` (`7.92 mm` journal) with `0.04 mm` nominal radial play per interface.
  - **Ordering trap:** Do **NOT** order an open `688` (which is `4 mm` wide) or a `608` (`8 × 22 × 7 mm`). Specify **`688-ZZ` or `688-2RS` (5 mm width)**.
- **`16 × 22 × 4 mm` (`3×`, pitch fork & yaw/roll carrier):** Confirmed Microduck-replica thin-section size (`16 ID × 22 OD × 4 mm`).
  - **Ordering trap:** This is a **NON-ISO** thin-section size (ISO `6702` is `15 × 21 × 4 mm`; ISO `6703` is `17 × 23 × 4 mm`). Order strictly by exact metric dimensions `16 × 22 × 4 mm` (often listed as `16224` / `MR2216-4` / Microduck bearing kit).
  - **PROVISIONAL:** Nominal `16.0 mm` ID against `16.0 mm` horn OD is line-to-line; verify actual horn OD and printed `22.08 mm` seat on `Q20-Fit-Gauge-Coupon.stl` first.

### 3. Radxa ZERO 3W (`2 GB, no eMMC`)
- **Supplier spec:** Raspberry Pi Zero mechanical footprint **`65 × 30 × 1.6 mm`**, `58 × 23 mm` corner mounting pitch (`~2.5–2.75 mm` holes), **22-pin 0.5 mm pitch MIPI CSI** connector (~`1.2–2.0 mm` mated height).
- **CAD match:** `Radxa ZERO 3W` (`65 × 30 × 1.6 mm`, `58 × 23 mm` bores `2.8 mm`) sits under `Radxa tray` (`Z = -207.5..-199.5`).
- **PROVISIONAL / UNVERIFIED FLAGS:**
  - Confirm **USB-C / micro-HDMI plug body length** and **microSD card extraction space** inside `Lab port` (`Port keepout` envelopes extend to `Y = -13.0 mm`, `Z = -212.9 mm`, but plug strain-relief boots add `15–25 mm`).
  - Confirm **22-pin CSI FFC bend radius** (`≥ 8–10 mm`) clear of `Lab port` internal walls.

### 4. Microduck Robot HAT (`1×`)
- **Supplier spec:** Community Feetech-compatible derivative of Pollen Robotics' RPI Robot HAT (`65 × 30 mm` Pi Zero footprint, 40-pin GPIO header, half-duplex TTL bus routing, power regulation, optional I2S mic/amp).
- **CAD match:** Provisional proxy `65 × 30 × 1.4 mm` at `Z = -222.7..-221.3` (`12.2 mm` clear gap below Radxa ZERO 3W).
- **PROVISIONAL / UNVERIFIED FLAGS (ACTIVE BLOCKER):**
  - **Bottom bus connector clearance:** `Bus connector envelope` extends down to `Z = -232.7 mm`, leaving only **`3.3 mm`** above `Lab port` bottom (`Z = -236.0 mm`) — not enough for straight vertical 3-pin plugs unless right-angle connectors or an open bottom cutout are used!
  - Verify **Feetech AMP 2.0 TTL revision** (do NOT buy a Dynamixel XL330 HAT unless confirmed compatible).
  - Verify actual **mated GPIO header height** (`8.5 mm` vs `11 mm` vs `12.2 mm`) before buying M2.5 spacers.
  - Verify whether the HAT provides a regulated **5 V feed for Radxa ZERO 3W** (and avoid double-powering via USB-C + GPIO 5 V).

### 5. IMX219 MIPI CSI Camera Module v2 (`1×`) + Ribbon
- **Supplier spec:** Official RPi Camera v2 PCB **`25 × 24 mm`**, mounting pitch **`21 × 12.5 mm`** (`2.2 mm` holes), fixed-focus board+lens height **`~9.0–9.4 mm`**.
- **CAD match:** `IMX219 v2` (`25 × 24 × 1.2 mm`, `2.24 mm` holes) + lens envelope fits within `10.8 mm` pocket behind `Button face` (`Y = 128.2..139.0`). Standard fixed-focus lens clears; **M12 lens holders (`18–22 mm`) will NOT clear**.
- **PROVISIONAL / UNVERIFIED FLAGS:**
  - Requires a **22-pin (0.5 mm) to 15-pin (1.0 mm) MIPI CSI FFC adapter cable** (`250–300 mm`); confirm contact side (same-side vs opposite-side) and bottom FFC bend clearance inside `Button bezel`.

### 6. VL53L5CX Time-of-Flight Module (`VL53L5X V2`, `1×`)
- **Supplier spec:** ST VL53L5CX 8×8 multizone ToF (`63°` diagonal / `~45°` H×V FoV = `±22.5°` half-angle) on compact **`15.8 × 10 mm`** V2 breakout PCB (`~24.7 mm` if tabbed variant!).
- **CAD match:** `ToF cassette` pocket `16.4 × 10.4 mm` matches tabless `15.8 × 10 mm` PCB; Q18 ray audit confirmed `0` blocked rays through `±23°`.
- **PROVISIONAL / UNVERIFIED FLAGS:**
  - CAD models a `1.2 mm` bare-PCB proxy only. Populated board + VL53L5CX package (`1.56 mm`) + rear **JST-SH 1.0 4-pin** or pin headers requires **`4–6 mm`** total depth. Confirm tabless outline and rear cable exit inside `ToF cassette` / `Lab port`.

### 7. 12 V COB LED Canopy Lamp (`1 m` strip + sheets + external dimmer/supply)
- **Supplier spec:** Confirmed `12 V DC`, `336 LED/m`, `8 mm` PCB width, **`35.71 mm`** cut interval (`23` segments = `821.33 mm`), typical `8 W/m` → **`6.57 W` (`0.55 A @ 12 V`)**, phosphor height `1.6–2.0 mm` (CAD proxy `1.8 mm`).
- **PROVISIONAL / UNVERIFIED FLAGS:**
  - Confirm **dimmer PWM frequency (`≥ 2 kHz` or constant-current)** so the IMX219 rolling-shutter camera does not suffer dark banding under dimmed lighting.
  - Keep completely electrically isolated from the robot/HAT DC supply.

### 8. Q20 Cloud-Only 100% 3D-Printed Column & Flush Ballast Base (Zero External Spine, Zero 2020 Extrusion)
- **3D-Printed Parts (`~1.49 kg` total — replaces both `Rear spine-1..3` and `Spine cloud 1..3`):** `Q20-Cloud-Column-1/2/3.stl` (`1,114 g` White PETG, solid cloud back + `12 × 14 mm` recessed wire chase + hidden XT30 bay + dual internal spar channels), `2× Q20-Cloud-Internal-Spar-A/B/C.stl` (`95 g` PETG/PETG-CF printed **FLAT on P1S bed** so continuous fibers bridge both cloud seams invisibly), `Q20-Cloud-Upper-Hanger.stl` (`24 g` heat-rated PETG/ASA, 100% hidden inside pink canopy), `Q20-Printed-Ballast-Base-Front/Rear.stl` (`241 g` PETG, flush under Dock with zero rear protrusion), and `4× Q20-Dock-Retainer-Clip.stl` (`13 g`).
- **Off-the-Shelf Fasteners, Epoxy & Ballast Fill:** `4× M3×10` + nylocs + nylon insulating washers (hidden hanger to Al spreader); `1× M4×24` lock bolt (hanger to Cloud 3 neck), `2× M4×45` (ballast base splice), `4× M4×28` (Dock-to-Base retainers) + `7× M4` hex nuts; two-part structural epoxy for concealed internal spars; `~1.35 kg` stick-on steel wheel weights/washers/coins for flush ballast pockets; `1` pair polarized **XT30** quick-disconnect; `6×` silicone anti-slip pads; `1×` secondary coated-steel safety tether.
