# Industrial Bottle Labeling Machine — Engineering RFQ Specification Template

> **Template Version:** 1.0  
> **Source:** [U-Packer Open Engineering Templates](https://github.com/U-Packer/bottle-labeling-rfq-fat-templates) (`CC BY 4.0`)  
> **Usage:** Replace bracketed `[...]` fields before distributing to equipment manufacturers or turnkey filling-line integrators. Do not omit container tolerances or future SKU growth — format change parts and frame pitch depend directly on them.

---

## 1. Project & Contact Information

| Field | Specification |
|---|---|
| **Project / Line Name** | `[e.g., Line 3 — 500 ml & 1.5 L Bottled Water Expansion]` |
| **Company Name** | `[Legal entity name]` |
| **Plant Location (City, Country)** | `[City, Country]` |
| **Technical Contact & Title** | `[Name, Plant Director / Project Engineer]` |
| **Email & Phone / WhatsApp** | `[Work email / Phone]` |
| **Target Delivery Window (Incoterms)** | `[e.g., Q3 2026, FOB / CIF destination port]` |
| **Project Type** | `[ ] New Turnkey Line` · `[ ] Retrofit into Existing Line` · `[ ] Standalone Replacement` |

---

## 2. Production Speed & Throughput Requirements

| Parameter | Value | Notes |
|---|---|---|
| **Upstream Filler Rated Speed** | `[e.g., 15,000 BPH]` | Per primary SKU |
| **Required Labeler Rated Speed** | `[e.g., 18,000 BPH]` | Best practice: size 15%–25% above filler speed to clear upstream accumulation |
| **Operating Schedule** | `[e.g., 16 hours/day, 300 days/year]` | Determines heavy-duty wear & continuous-duty sizing |
| **Target Labeling Accuracy** | `[e.g., ±0.5 mm round / ±1.0 mm contoured]` | Vertical height variance & seam alignment |
| **Changeover Frequency** | `[e.g., 2 SKU changeovers/week]` | Influences quick-release starwheels & recipe memory |

---

## 3. Labeling Technology Selection

Select the required labeling process(es):

- `[ ]` **Rotary OPP / BOPP Roll-Fed Hot-Melt Wrap-Around** (no heat-shrink tunnel; typical hot-melt operating range 120–160 °C)
- `[ ]` **Rotary Self-Adhesive (Pressure-Sensitive)** (single station, front + back, or front + back + neck)
- `[ ]` **Modular Dual-Process Combination Platform** (single rotary frame supporting quick swap or simultaneous hot-melt + self-adhesive stations)

**Special Process Options (check all required):**

- `[ ]` Mechanical or camera/optical container orientation (for handled bottles, embossed logos, or seam alignment)
- `[ ]` Dual-reel automatic / semi-automatic non-stop label splicing
- `[ ]` Inline date/lot coding printer integration (CIJ / TTO / laser — specify brand/interface if owner-supplied)
- `[ ]` Post-labeling vision inspection & automatic rejection (missing label, skew, seam defect, code verification)
- `[ ]` Pressurized empty-bottle labeling kit (for lightweight thin-wall PET labeled prior to filling)
- `[ ]` Wet-bottle / condensation air-knife drying tunnel ahead of labeling (cold-filled beer, chilled beverages)

---

## 4. Container & SKU Matrix

List **all current SKUs** plus any planned containers within the next 24 months.

| SKU # | Product / Industry | Material (PET/HDPE/Glass/Tin) | Shape (Round/Square/Oval/Handled) | Volume (ml/L) | Diameter or L×W (mm) | Height (mm) | Neck / Finish | Condition at Labeler (Empty / Pressurized / Filled & Capped) | Target Speed (BPH) |
|---|---|---|---|---|---|---|---|---|---|
| SKU-1 | `[e.g., Still Water]` | `[PET]` | `[Round]` | `[500 ml]` | `[64 mm]` | `[205 mm]` | `[28 mm PCO 1881]` | `[Filled & Capped]` | `[18,000]` |
| SKU-2 | `[e.g., Still Water]` | `[PET]` | `[Round]` | `[1500 ml]` | `[88 mm]` | `[315 mm]` | `[28 mm PCO 1881]` | `[Filled & Capped]` | `[12,000]` |
| SKU-3 | `[Optional future SKU]` | `[...]` | `[...]` | `[...]` | `[...]` | `[...]` | `[...]` | `[...]` | `[...]` |

> **Engineering Note:** Attach 2D CAD bottle drawings (`.dxf` / `.pdf`) showing exact label-panel zone height, taper angle (if any), base stability diameter, and embossing/handle position.

---

## 5. Label Material & Roll Specifications

| Parameter | Primary Label (Body / Wrap) | Secondary Label (Back / Neck, if any) |
|---|---|---|
| **Label Type** | `[OPP / BOPP / Pearl Film / Paper-Plastic Composite / Self-Adhesive Film or Paper]` | `[None / Self-Adhesive]` |
| **Label Dimensions (L × H, mm)** | `[e.g., 213 mm × 60 mm]` | `[e.g., N/A]` |
| **Film / Total Thickness (µm)** | `[e.g., 35–45 µm OPP]` | `[e.g., 60 µm face + liner]` |
| **Overlap Seam (Wrap-Around)** | `[e.g., 10–15 mm]` | `[N/A]` |
| **Clear / Transparent Label?** | `[ ] Yes (requires capacitive/ultrasonic sensor)` · `[ ] No (opaque)` | `[ ] Yes` · `[ ] No` |
| **Roll Core Inner Diameter** | `[e.g., 76 mm (3") or 152 mm (6")]` | `[e.g., 76 mm]` |
| **Max Roll Outer Diameter** | `[e.g., 350–400 mm]` | `[e.g., 300–350 mm]` |
| **Roll Wind Direction (1–8)** | `[Specify per chart in 04-bottle-sample-shipping-guide.md]` | `[Specify]` |
| **Recyclability / Glue Requirement** | `[e.g., Standard EVA/polyolefin or EPBP alkali-washable PET recycling hot-melt]` | `[N/A]` |

---

## 6. Line Layout, Conveyor & Plant Utilities

| Parameter | Requirement |
|---|---|
| **Container Flow Direction (facing HMI)** | `[ ] Left-to-Right (L → R)` · `[ ] Right-to-Left (R → L)` |
| **Conveyor Elevation (Floor to Top of Chain)** | `[e.g., 1,050 mm ± 50 mm]` |
| **Infeed / Outfeed Conveyor Width & Type** | `[e.g., 82.5 mm stainless / acetal slat chain]` |
| **Maximum Floor Footprint Available (L × W × H)** | `[e.g., 4,500 × 2,800 × 2,500 mm]` |
| **Plant Electrical Supply** | `[e.g., 380 V / 3-Phase / 50 Hz + N + PE]` or `[480 V / 3-Phase / 60 Hz]` |
| **Compressed Air Supply** | `[e.g., 0.6–0.8 MPa (6–8 bar), clean, dry, oil-free]` |
| **Ambient Environment** | `[Temperature °C, Relative Humidity %, Washdown level IP rating]` |
| **Controls / Integration Interface** | `[e.g., Standard dry-contact upstream/downstream handshake, Ethernet/IP, PROFINET, or OPC UA]` |
| **HMI Language(s)** | `[e.g., English + local operator language]` |

---

## 7. Compliance, Documentation, FAT & Commercial Scope

Please confirm inclusion in your quotation:

1. **Safety & Compliance**: EU CE Machinery Directive (`2006/42/EC`) compliance, safety interlock doors, emergency-stop circuit, and ISO 9001 quality management traceability.
2. **Pre-Shipment Factory Acceptance Test (FAT)**: Mandatory run using the buyer's actual containers and label reels at rated speed, verified against [`03-32-point-fat-checklist.md`](03-32-point-fat-checklist.md) with HD video & photo inspection report (in-person or live video witness supported).
3. **Change Parts Scope**: Clearly itemize how many complete sets of format change parts (infeed screw, starwheels, center guides, bottle platforms) are included and changeover time between SKUs.
4. **Spare Parts Kit**: Itemized 2-year wear-parts list (cutting blades, vacuum pads, O-rings, belts, glue-roller seals, sensors).
5. **Documentation Package**: English operation & maintenance manual, electrical schematics, pneumatic diagram, spare-parts exploded list, and 2D floor layout with utility connection points.
6. **Commissioning & Support**: Lead time (days), on-site installation/training scope (days), warranty duration, and remote engineering support response SLA.

---

*Need quick online validation of bottle dimensions or line throughput before issuing this RFQ? Try the free [Bottle Label Size Checker](https://www.u-packer.com/tools/bottle-label-size-checker/) and [Labeling Capacity Calculator](https://www.u-packer.com/tools/labeling-capacity-calculator/) on [u-packer.com](https://www.u-packer.com/).*
