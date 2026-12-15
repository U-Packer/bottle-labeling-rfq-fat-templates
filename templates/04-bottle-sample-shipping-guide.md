# Pre-FAT Bottle & Label Roll Sample Preparation & Shipping Guide

> **Guide Version:** 1.0  
> **Source:** [U-Packer Open Engineering Templates](https://github.com/U-Packer/bottle-labeling-rfq-fat-templates) (`CC BY 4.0`)  
> **Why This Matters:** Real production bottles vary slightly from CAD models (mold parting lines, PET wall flexibility, slight base wobble, ink slip coefficient on OPP film). Sending representative bottles and production label rolls lets the manufacturer tune starwheels, vacuum drums, glue temperature, and vision triggers **before** the machine leaves the workshop.

---

## 1. Recommended Sample Quantities (Per SKU)

| Machine Rated Speed Tier | Minimum Production Bottles (Per SKU) | Caps / Closures | Printed Label Rolls (Per Label Position) |
|---|---|---|---|
| **Up to 6,000 BPH** | 150 – 200 bottles | Matching caps for all bottles | 2 production rolls (≥ 2,000 labels total) |
| **6,000 – 18,000 BPH** | 300 – 500 bottles | Matching caps for all bottles | 2 – 3 production rolls (≥ 5,000 labels total) |
| **18,000 – 36,000 BPH** | 500 – 800 bottles | Matching caps for all bottles | 3 – 4 production rolls (≥ 10,000 labels total) |
| **36,000 – 58,000 BPH** | 800 – 1,200 bottles | Matching caps for all bottles | 4 – 5 production rolls (≥ 15,000 labels total) |

> **Tip for Multi-SKU Lines:** Send samples for **every** SKU covered by contracted format change parts, clearly segregated and labeled by SKU code on each outer carton.

---

## 2. Bottle Condition Rules

1. **Always Include Caps:** Even if you label filled and capped bottles on your line, ship empty production bottles **with their actual caps** so the factory can fill them with water (or pressurize thin-wall PET) to match real production weight and rigidity during FAT.
2. **Same Mold Cavity / Production Grade:** Do not send 3D-printed prototypes for final FAT (3D prints are helpful for early layout checks only). Final FAT must use blow-molded / injection-molded production containers from your actual supplier.
3. **Avoid Shipping Deformation:** Pack lightweight PET bottles upright in rigid double-wall corrugated cartons with internal dividers. Crushed or ovalized PET bottles cannot be used for precision `±0.5 mm` accuracy testing.
4. **Glass & Metal Cans:** Include layer pads and edge protectors to avoid chipped glass finishes or dented tin-can chimes.
5. **Pre-Liner / Surface Coating Notes:** Inform the engineering team if glass bottles carry hot-end/cold-end surface coatings, or if bottles will enter the labeler cold/wet (condensation) on your production floor.

---

## 3. Label Roll Specifications & Wind Direction Chart

Verify these four details with your label converter **before** printing FAT rolls:

1. **Core Inner Diameter (ID):** Confirm exact core size (`76 mm / 3"` standard; `152 mm / 6"` for certain high-speed roll-fed OPP reels).
2. **Maximum Roll Outer Diameter (OD):** Confirm compatibility with the machine's unwind spindle (typically `350–400 mm` max OD unless oversized reels are contracted).
3. **Eye-Mark / Registration Mark (Roll-Fed OPP):** Confirm print registration eye-mark dimensions, contrast against background, and repeat pitch match the cut length.
4. **Wind Direction (Positions 1–8):** Confirm exact unwind orientation against the machine's flow direction (`L → R` or `R → L`):

```text
Standard Roll Unwind Orientation (Outside-Wound = Copy Facing Out):

  #1 Top Edge Leading       #2 Bottom Edge Leading     #3 Right Edge Leading      #4 Left Edge Leading
   ┌─────────┐                ┌─────────┐                ┌─────────┐                ┌─────────┐
   │   TOP   │                │  BOTTOM │                │  L   R  │                │  R   L  │
   │  TEXT   │                │  ʇxǝʇ   │                │  E   I  │                │  I   E  │
   │ BOTTOM  │                │   TOP   │                │  F   G  │                │  G   F  │
   └────┬────┘                └────┬────┘                └────┬────┘                └────┬────┘
        ▼ (feed)                   ▼ (feed)                   ▼ (feed)                   ▼ (feed)

Positions #5–#8 follow the same four leading-edge orientations, wound INSIDE (copy facing core).
```

> **Quick Check:** If you are unsure whether your rotary machine requires `#3` or `#4` wind direction, confirm your contracted flow direction (`L → R` vs `R → L`) with the project engineer **before** slitting the sample rolls.

---

## 4. Packaging & Customs Shipping Checklist

- `[ ]` Mark every carton clearly: `NO COMMERCIAL VALUE — SAMPLES FOR MACHINE TESTING ONLY`
- `[ ]` Prepare a simple Proforma Invoice listing: *Empty plastic/glass sample bottles & printed paper/OPP sample label rolls for machinery calibration*, nominal customs value (e.g., USD 10–20), and accurate HS description
- `[ ]` Attach a printed copy of your filled SKU sheet (`01-labeling-machine-rfq-spec.md`) inside Carton #1
- `[ ]` Include 2–3 **hand-labeled reference bottles** showing your exact desired label height from the bottle base, seam orientation, and front-panel alignment relative to any handle or emboss
- `[ ]` Send courier tracking number to the project engineer at least **3–4 weeks prior to scheduled FAT**

---

*Verify your bottle circumference and wrap-around label die-line before ordering sample rolls with [`U-Packer/bottle-label-dieline-geometry`](https://github.com/U-Packer/bottle-label-dieline-geometry) or the online [Bottle Label Size Checker](https://www.u-packer.com/tools/bottle-label-size-checker/).*
