# Bottle Labeling Machine RFQ & 32-Point FAT Templates

Open-source engineering templates, structured RFQ specifications, pre-FAT bottle sample guidelines, and a **32-point Factory Acceptance Test (FAT)** inspection checklist for industrial automatic bottle labeling lines.

Maintained by **U-Packer** — the international brand of **Guangzhou U-Packer Automation Equipment Co., Ltd.** (广州宇派自动化设备有限公司) — for bottling plant engineers, procurement managers, and turnkey filling-line integrators evaluating **rotary OPP hot-melt**, **rotary self-adhesive (pressure-sensitive)**, and **modular dual-process combination** labeling systems.

> **Why this repository exists:** Most labeling-line delays and costly change orders happen because container tolerances, label roll specs, conveyor elevations, or acceptance criteria were never documented before manufacturing started. Fork this repository, fill in your line parameters, validate your RFQ file locally, and use the 32-point FAT sheet to sign off equipment before shipment.

---

## What Is Included

| File | Format | Purpose |
|---|---|---|
| [`templates/01-labeling-machine-rfq-spec.md`](templates/01-labeling-machine-rfq-spec.md) | Markdown | Complete copy-paste RFQ engineering specification for suppliers and integrators |
| [`templates/02-labeling-machine-rfq-spec.yaml`](templates/02-labeling-machine-rfq-spec.yaml) | YAML | Machine-readable RFQ schema for ERP/PLM workflows and AI procurement tools |
| [`templates/03-32-point-fat-checklist.md`](templates/03-32-point-fat-checklist.md) | Markdown | 32-point Factory Acceptance Test (FAT) inspection & witness sign-off protocol |
| [`templates/04-bottle-sample-shipping-guide.md`](templates/04-bottle-sample-shipping-guide.md) | Markdown | Bottle & label roll sample prep guide (quantities, roll wind direction 1–8, packing) |
| [`templates/05-line-integration-readiness-checklist.md`](templates/05-line-integration-readiness-checklist.md) | Markdown | Pre-commissioning plant utility, conveyor height, and floor-readiness checklist |
| [`examples/sample-rfq-18000bph-pet-water-opp.yaml`](examples/sample-rfq-18000bph-pet-water-opp.yaml) | YAML | Completed example RFQ for a 500 ml PET bottled water line at 18,000 BPH |
| [`scripts/validate_rfq.py`](scripts/validate_rfq.py) | Python 3 | Zero-dependency CLI validator that checks filled YAML/JSON RFQs for missing fields & geometry errors |

---

## Supported Application Scope

These templates are engineered for high-uptime industrial packaging lines across:

- **Equipment technologies**: Rotary OPP/BOPP roll-fed hot-melt wrap-around labelers, rotary self-adhesive (pressure-sensitive) labelers, and modular single-frame dual-process combination platforms (typical throughput range: **1,200 – 58,000 BPH**).
- **Target industries**: Bottled water, carbonated soft drinks & juices, edible oil, condiments & sauces, glass jars & food/beverage tin cans, breweries & wine, and household/daily chemical containers.
- **Container formats**: Round, square, oval, flat, and contoured containers in PET, HDPE, PP, glass, and metal.

---

## Quick Start

### 1. Copy & Fill Your RFQ Specification

- For human review or email/PDF bidding, start with [`templates/01-labeling-machine-rfq-spec.md`](templates/01-labeling-machine-rfq-spec.md).
- For version-controlled or automated validation, copy [`templates/02-labeling-machine-rfq-spec.yaml`](templates/02-labeling-machine-rfq-spec.yaml) and fill in your SKU, speed, and plant utility values.

### 2. Validate Your RFQ Before Sending to Suppliers

Run the included zero-dependency Python 3 validator (requires Python 3.9+, no third-party packages):

```bash
python scripts/validate_rfq.py examples/sample-rfq-18000bph-pet-water-opp.yaml
```

The validator checks:
- Required project, container, label, throughput, and utility fields (flags unfinished `TBD` placeholders)
- Wrap-around label geometry consistency (verifies label length exceeds bottle circumference $\pi D$ so an overlap seam exists)
- Nominal vs. rated speed overcapacity buffer (recommends sizing labeler rated capacity above filler speed to clear downstream accumulation)
- Electrical voltage, frequency, and compressed air completeness

### 3. Prepare Samples & Execute the 32-Point FAT

1. Use [`templates/04-bottle-sample-shipping-guide.md`](templates/04-bottle-sample-shipping-guide.md) to ship real production bottles and printed label reels before assembly completes.
2. Agree on the acceptance tolerances in [`templates/03-32-point-fat-checklist.md`](templates/03-32-point-fat-checklist.md) prior to testing (in-person witness or live video + inspection report).
3. Complete [`templates/05-line-integration-readiness-checklist.md`](templates/05-line-integration-readiness-checklist.md) at least 14 days before equipment arrival on site.

---

## Related Free Engineering Tools & Resources

- **Online Packaging Calculators**: [Labeling Capacity Calculator](https://www.u-packer.com/tools/labeling-capacity-calculator/) · [Bottle Label Size Checker](https://www.u-packer.com/tools/bottle-label-size-checker/) · [Hot-Melt Glue Cost Calculator](https://www.u-packer.com/tools/hot-melt-glue-cost-calculator/)
- **Open-Source SVG Die-Line Generator**: [`U-Packer/bottle-label-dieline-geometry`](https://github.com/U-Packer/bottle-label-dieline-geometry) — generate 1:1 printable millimeter SVG label die-lines and run BPH/BPM/roll-length geometry checks
- **Technical Catalog & Machine Platforms**: [Modular Combination Labelers](https://www.u-packer.com/products/types/modular-labeling-machine/) · [Rotary OPP Hot-Melt Labelers](https://www.u-packer.com/products/types/hot-melt-glue/) · [Rotary Self-Adhesive Labelers](https://www.u-packer.com/products/types/self-adhesive/) · [Catalog Overview](https://www.u-packer.com/catalog/)
- **FAT Overview**: [Factory Acceptance Testing at U-Packer](https://www.u-packer.com/news/2026/factory-acceptance-test-labeling-machine/)

---

## Contributing & License

Pull requests improving industry coverage, regional electrical conventions, or FAT inspection criteria are welcome.

- Engineering templates and checklists are licensed under **CC BY 4.0** (see [`LICENSE`](LICENSE)).
- Validation scripts in `scripts/` are dual-licensed under **MIT**.
- Technical questions or specification feedback: [autumn@u-packer.com](mailto:autumn@u-packer.com) · [https://www.u-packer.com/](https://www.u-packer.com/)
