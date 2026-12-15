# 32-Point Rotary Bottle Labeling Machine — Factory Acceptance Test (FAT) Checklist

> **Checklist Version:** 1.0  
> **Source:** [U-Packer Open Engineering Templates](https://github.com/U-Packer/bottle-labeling-rfq-fat-templates) (`CC BY 4.0`)  
> **Purpose:** Structured pre-shipment acceptance verification for rotary OPP hot-melt, rotary self-adhesive, and modular combination bottle labeling machines. Every checkpoint is verified using the buyer's actual containers and production label reels before crating.

---

## Test Header & Equipment Identification

| Field | Record |
|---|---|
| **Buyer / Plant** | `[Company & Plant Name]` |
| **Machine Model & Serial No.** | `[Model / S/N]` |
| **Labeling Process** | `[ ] Rotary OPP Hot-Melt` · `[ ] Rotary Self-Adhesive` · `[ ] Modular Dual-Process` |
| **Test Container SKU(s)** | `[e.g., 500 ml PET Round Water Bottle, OD 64 mm]` |
| **Contract Rated Speed** | `[e.g., 18,000 BPH]` |
| **Witness Mode** | `[ ] On-Site Buyer Engineer` · `[ ] Live Video Call` · `[ ] Recorded FAT Video + Photo Report` |
| **Test Date** | `[YYYY-MM-DD]` |

---

## Section A — Structural Integrity, Hygiene & Safety Compliance (6 Points)

| # | Checkpoint | Verification Method & Acceptance Criterion | Result | Remarks |
|---|---|---|---|---|
| 01 | **Frame & Stainless Construction** | Verify stainless steel base frame, weld finish, leveling feet, and corrosion-resistant contact surfaces match contract specification; no sharp burrs or oil leaks. | `[ ] Pass` `[ ] Fail` | |
| 02 | **Machine Footprint & Flow Direction** | Measure overall L×W×H and verify container flow direction (`L → R` or `R → L`) and conveyor elevation (`1,050 ± 50 mm` or contracted height) against approved 2D layout drawing. | `[ ] Pass` `[ ] Fail` | |
| 03 | **Safety Guarding & Door Interlocks** | Open each perimeter safety door during dry run; machine must execute controlled stop immediately and display door-open alarm on HMI. Restart prohibited until closed & reset. | `[ ] Pass` `[ ] Fail` | |
| 04 | **Emergency Stop (E-Stop) Circuit** | Press every E-Stop button (HMI console, operator side, rear access) during operation; verify immediate cut of drive motion and safe state per EU CE `2006/42/EC`. | `[ ] Pass` `[ ] Fail` | |
| 05 | **Electrical Cabinet & Wiring Identification** | Inspect control panel cleanliness, wire ferrules/labels matching electrical schematics, proper grounding (PE), cooling fan/AC operation, and supply voltage/frequency match. | `[ ] Pass` `[ ] Fail` | |
| 06 | **Pneumatic Circuit & Guarding Labels** | Verify FRL unit (filter-regulator-lubricator), pressure gauge range (`0.6–0.8 MPa`), clean routing, low-air-pressure interlock alarm, and multilingual hazard/hot-surface signage. | `[ ] Pass` `[ ] Fail` | |

---

## Section B — Container Feeding, Handling & Orientation (5 Points)

| # | Checkpoint | Verification Method & Acceptance Criterion | Result | Remarks |
|---|---|---|---|---|
| 07 | **Infeed Conveyor & Screw Timing** | Run actual bottles through infeed conveyor and timing screw at 50% and 100% rated speed; verify smooth pitch separation with zero tipping, wedging, or scuffing. | `[ ] Pass` `[ ] Fail` | |
| 08 | **Starwheel & Guide Rail Alignment** | Inspect transfer across infeed starwheel → central carousel → outfeed starwheel; zero bottle jamming, neck collision, or excessive impact noise. | `[ ] Pass` `[ ] Fail` | |
| 09 | **Bottle Platform & Centering Bell Stability** | Verify overhead centering bells and lower bottle plates hold empty/filled/pressurized containers concentrically without crushing thin-wall PET or slipping during rotation. | `[ ] Pass` `[ ] Fail` | |
| 10 | **Container Orientation Accuracy (If Equipped)** | For handled, embossed, or contoured bottles, verify mechanical or optical/camera orientation aligns every container to the target angular reference before labeling. | `[ ] Pass` `[ ] N/A` | |
| 11 | **Bottle Jam & Back-Pressure Protection** | Simulate an infeed jam and downstream outfeed full-conveyor condition; verify overload clutch / torque limit or sensor stops/modulates feed cleanly without container damage. | `[ ] Pass` `[ ] Fail` | |

---

## Section C — Labeling Station, Precision & Adhesion Quality (7 Points)

| # | Checkpoint | Verification Method & Acceptance Criterion | Result | Remarks |
|---|---|---|---|---|
| 12 | **Vertical Height Placement Accuracy** | Sample 20 consecutive labeled bottles at rated speed; measure vertical offset from bottle base/datum with calibrated gauge. Must meet `±0.5 mm` (round) or `±1.0 mm` (special-shaped). | `[ ] Pass` `[ ] Fail` | |
| 13 | **Horizontal & Seam Alignment** | Inspect wrap-around overlap seam (or front/back centering); seam must close cleanly with zero skew, flagging, or stepped edges beyond contract tolerance. | `[ ] Pass` `[ ] Fail` | |
| 14 | **Visual Defect Check (Wrinkles / Bubbles / Tears)** | Visually inspect 50 random bottles from rated-speed run; zero bubbling, creasing, torn edges, or scuffed ink across the label panel. | `[ ] Pass` `[ ] Fail` | |
| 15 | **OPP Hot-Melt Glue Temperature & Pattern (Hot-Melt)** | Verify glue tank/roller stabilizes within target operating window (typically `120–160 °C`); verify clean leading- and trailing-edge glue strips with zero stringing, bleed-out, or contamination of bottle body. | `[ ] Pass` `[ ] N/A` | |
| 16 | **Rotary Cutter & Vacuum Drum Transfer (Hot-Melt)** | Inspect label cut edges under magnification and verify vacuum drum transfers every cut label cleanly without double-feeds, slippage, or missed transfer at rated speed. | `[ ] Pass` `[ ] N/A` | |
| 17 | **Web Tension, Peel Plate & Backing Rewind (Self-Adhesive)** | Verify steady web tension across acceleration/deceleration, zero liner breaks, crisp peel-plate dispensing, and even waste-liner rewind. | `[ ] Pass` `[ ] N/A` | |
| 18 | **Label Adhesion & Bond Verification** | Perform peel/rub check on labeled bottles after cooling/setting (and chilled/condensation check if contracted); trailing edge must remain firmly bonded with zero lift. | `[ ] Pass` `[ ] Fail` | |

---

## Section D — Rated Speed Endurance & Format Changeover (5 Points)

| # | Checkpoint | Verification Method & Acceptance Criterion | Result | Remarks |
|---|---|---|---|---|
| 19 | **Variable Speed Ramp Test** | Ramp smoothly from minimum jog/crawl speed → 50% → 75% → 100% contracted rated speed (`BPH`); verify zero mis-labels during acceleration and deceleration ramps. | `[ ] Pass` `[ ] Fail` | |
| 20 | **Continuous Rated-Speed Endurance Run** | Run continuously at 100% contracted rated speed for agreed FAT batch/duration using real bottles; record actual throughput (`BPH`), reject count, and efficiency (`%`). | `[ ] Pass` `[ ] Fail` | |
| 21 | **No-Bottle / No-Label Interlock** | Create intentional gaps in the bottle stream at speed; verify labeling head/vacuum drum skips missing pockets cleanly with zero wasted labels or adhesive on empty bottle plates. | `[ ] Pass` `[ ] Fail` | |
| 22 | **Multi-SKU Format Changeover Verification** | If multiple SKU change parts are contracted, execute a timed changeover between SKU-1 and SKU-2 (and modular station swap if applicable); verify quick-release parts fit without re-machining and recipe recall works. | `[ ] Pass` `[ ] N/A` | |
| 23 | **Dual-Reel Splice / Low-Label Alarm** | Trigger low-label roll sensor and verify HMI pre-warning alarm (and automatic/semi-auto reel changeover if dual-reel option is contracted). | `[ ] Pass` `[ ] N/A` | |

---

## Section E — Controls, Vision Inspection & Fault Handling (5 Points)

| # | Checkpoint | Verification Method & Acceptance Criterion | Result | Remarks |
|---|---|---|---|---|
| 24 | **HMI Navigation, Language & Recipes** | Verify contracted HMI language(s), clean menu layout, user access levels (Operator / Maintenance / Admin), recipe save/load, and production counters. | `[ ] Pass` `[ ] Fail` | |
| 25 | **Alarm Logging & Fault Recovery** | Trigger representative faults (low air, door open, label break, missing label); verify clear English alarm message, timestamped alarm history, and clean reset without losing sync. | `[ ] Pass` `[ ] Fail` | |
| 26 | **Post-Label Inspection & Auto-Rejection (If Equipped)** | Introduce deliberate defects (missing label, skewed label, missing print code); verify vision/sensor detects 100% of test defects and pneumatic/servo rejector diverts them cleanly off-line. | `[ ] Pass` `[ ] N/A` | |
| 27 | **Date / Lot Coder Synchronization (If Equipped)** | Verify encoder/trigger signal produces crisp, properly positioned code prints across speed changes from 50% to 100% rated speed. | `[ ] Pass` `[ ] N/A` | |
| 28 | **Upstream / Downstream Handshake Signals** | Test dry-contact or fieldbus line-control signals (Machine Ready, Running, Fault, Infeed Starved, Outfeed Full) with test switches/simulator per integration spec. | `[ ] Pass` `[ ] Fail` | |

---

## Section F — Deliverables, Documentation & Export Packing (4 Points)

| # | Checkpoint | Verification Method & Acceptance Criterion | Result | Remarks |
|---|---|---|---|---|
| 29 | **Change Parts & Tooling Inventory** | Count and verify engraved SKU markings on all contracted format change parts (screws, starwheels, guides, pads) and standard maintenance tools. | `[ ] Pass` `[ ] Fail` | |
| 30 | **Spare Parts Kit Verification** | Physically verify itemized spare parts against packing list (cutting blades, O-rings, vacuum pads, belts, sensors, wear strips). | `[ ] Pass` `[ ] Fail` | |
| 31 | **Technical Documentation Package** | Verify delivery of English Operation & Maintenance Manual, electrical/pneumatic schematics, CE Declaration of Conformity (`2006/42/EC`), spare-parts catalog, and PLC/HMI backup media (where contracted). | `[ ] Pass` `[ ] Fail` | |
| 32 | **FAT Evidence Archive & Export Crating Plan** | Confirm high-definition FAT video (full-line + close-up labeling zone + HMI speed readout), close-up labeled bottle photo report, punch-list closure, and seaworthy ISPM-15 export crating with moisture barrier. | `[ ] Pass` `[ ] Fail` | |

---

## FAT Punch List & Final Sign-Off

| Punch # | Related Check # | Issue Description | Corrective Action Required | Closure Verified By |
|---|---|---|---|---|
| P-01 | | | | |
| P-02 | | | | |

**Overall FAT Decision:**
- `[ ]` **APPROVED FOR SHIPMENT** (All critical checks passed)
- `[ ]` **CONDITIONALLY APPROVED** (Minor punch-list items to be closed with photo/video verification prior to crating)
- `[ ]` **RE-TEST REQUIRED** (Critical performance/accuracy defect unresolved)

| Role | Printed Name | Signature | Date |
|---|---|---|---|
| **Buyer / Witness Representative** | | | |
| **Manufacturer QA / FAT Lead** | | | |

---

*See how real-bottle Factory Acceptance Testing is executed across 1,200–58,000 BPH machines at [U-Packer FAT Overview](https://www.u-packer.com/news/2026/factory-acceptance-test-labeling-machine/).*
