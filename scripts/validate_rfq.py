#!/usr/bin/env python3
"""Zero-dependency engineering validator for bottle labeling machine RFQ specs.

Validates filled YAML or JSON RFQ specifications derived from:
  templates/02-labeling-machine-rfq-spec.yaml

Usage:
  python scripts/validate_rfq.py examples/sample-rfq-18000bph-pet-water-opp.yaml
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

SUPPORTED_PROCESS_TYPES = {
    "rotary_opp_hot_melt",
    "rotary_self_adhesive",
    "modular_combination",
}

SUPPORTED_APPLICATION_STYLES = {
    "wrap_around",
    "front_back",
    "front_back_neck",
    "partial_wrap",
}

SUPPORTED_FLOW_DIRECTIONS = {"left_to_right", "right_to_left"}

REQUIRED_SECTIONS = (
    "project",
    "throughput",
    "technology",
    "primary_container",
    "label",
    "utilities_and_layout",
    "compliance_and_fat",
)


def _parse_scalar(raw: str) -> Any:
    """Parse a scalar YAML value without external dependencies."""
    text = raw.strip()
    if not text:
        return ""
    if (text.startswith('"') and text.endswith('"')) or (
        text.startswith("'") and text.endswith("'")
    ):
        return text[1:-1]

    # Strip inline comments on unquoted values
    if " #" in text:
        text = text.split(" #", 1)[0].strip()

    lower = text.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    if lower in ("null", "~", "none"):
        return None
    try:
        if "." in text:
            return float(text)
        return int(text)
    except ValueError:
        return text


def load_rfq_file(path: Path) -> dict[str, Any]:
    """Load an RFQ document from JSON or 2-level YAML (zero external deps)."""
    content = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(content)
        if not isinstance(data, dict):
            raise ValueError("Top-level JSON document must be an object.")
        return data

    # Minimal, strict 2-level YAML parser covering the RFQ schema format
    root: dict[str, Any] = {}
    current_section: str | None = None
    for lineno, raw_line in enumerate(content.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        if ":" not in stripped:
            raise ValueError(f"Line {lineno}: expected 'key: value' syntax.")
        key, val_part = stripped.split(":", 1)
        key = key.strip()
        val_str = val_part.strip()

        if indent == 0:
            if val_str == "" or val_str.startswith("#"):
                root[key] = {}
                current_section = key
            else:
                root[key] = _parse_scalar(val_str)
                current_section = None
        else:
            if current_section is None or not isinstance(root.get(current_section), dict):
                raise ValueError(f"Line {lineno}: indented key '{key}' has no parent section.")
            root[current_section][key] = _parse_scalar(val_str)

    return root


def validate_rfq(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for a parsed RFQ specification dictionary."""
    errors: list[str] = []
    warnings: list[str] = []

    for section in REQUIRED_SECTIONS:
        if section not in data or not isinstance(data[section], dict):
            errors.append(f"Missing required section: '{section}'.")

    if errors:
        return errors, warnings

    project = data["project"]
    throughput = data["throughput"]
    technology = data["technology"]
    container = data["primary_container"]
    label = data["label"]
    utilities = data["utilities_and_layout"]

    # 1. Check unfinished TBD placeholders in project metadata
    for field in ("name", "company", "country", "contact_name", "contact_email"):
        val = str(project.get(field, "")).strip()
        if not val or val.upper().startswith("TBD"):
            errors.append(f"project.{field} is missing or still set to a 'TBD' placeholder.")

    email = str(project.get("contact_email", "")).strip()
    if email and not email.upper().startswith("TBD") and "@" not in email:
        errors.append(f"project.contact_email ('{email}') does not look like a valid email address.")

    # 2. Check process type & speed bounds
    process_type = str(technology.get("process_type", "")).strip()
    if process_type not in SUPPORTED_PROCESS_TYPES:
        errors.append(
            f"technology.process_type '{process_type}' must be one of: "
            f"{', '.join(sorted(SUPPORTED_PROCESS_TYPES))}."
        )

    filler_bph = throughput.get("upstream_filler_bph")
    rated_bph = throughput.get("required_labeler_rated_bph")
    if not isinstance(rated_bph, (int, float)) or rated_bph <= 0:
        errors.append("throughput.required_labeler_rated_bph must be a positive number.")
    elif isinstance(filler_bph, (int, float)) and filler_bph > 0:
        if rated_bph < filler_bph:
            errors.append(
                f"Labeler rated speed ({rated_bph} BPH) is slower than upstream filler ({filler_bph} BPH)."
            )
        elif rated_bph < filler_bph * 1.10:
            warnings.append(
                f"Labeler rated speed ({rated_bph} BPH) has <10% overcapacity above filler "
                f"({filler_bph} BPH). Consider a 15%-25% buffer to clear upstream accumulation."
            )

    # 3. Container & label geometry sanity checks (pure public geometry)
    diameter = container.get("diameter_mm")
    height = container.get("height_mm")
    label_len = label.get("length_mm")
    label_h = label.get("height_mm")
    overlap = label.get("overlap_mm", 0)
    app_style = str(label.get("application_style", "")).strip()
    shape = str(container.get("shape", "")).strip()

    for name, value in (
        ("primary_container.diameter_mm", diameter),
        ("primary_container.height_mm", height),
        ("label.length_mm", label_len),
        ("label.height_mm", label_h),
    ):
        if not isinstance(value, (int, float)) or value <= 0:
            errors.append(f"{name} must be a positive number.")

    if app_style not in SUPPORTED_APPLICATION_STYLES:
        errors.append(
            f"label.application_style '{app_style}' must be one of: "
            f"{', '.join(sorted(SUPPORTED_APPLICATION_STYLES))}."
        )

    if isinstance(height, (int, float)) and isinstance(label_h, (int, float)):
        if label_h >= height:
            errors.append(
                f"label.height_mm ({label_h} mm) cannot exceed container height ({height} mm)."
            )

    if (
        app_style == "wrap_around"
        and shape == "round"
        and isinstance(diameter, (int, float))
        and diameter > 0
        and isinstance(label_len, (int, float))
        and label_len > 0
    ):
        circumference = math.pi * diameter
        actual_overlap = label_len - circumference
        if actual_overlap <= 0:
            errors.append(
                f"Wrap-around label length ({label_len:.1f} mm) is shorter than round bottle "
                f"circumference pi*D ({circumference:.1f} mm); no overlap seam is possible."
            )
        elif actual_overlap < 6.0:
            warnings.append(
                f"Calculated wrap-around overlap ({actual_overlap:.1f} mm) is very narrow (<6 mm). "
                "Verify seam overlap requirements with your label converter."
            )
        if isinstance(overlap, (int, float)) and overlap > 0:
            diff = abs(actual_overlap - overlap)
            if diff > 3.0:
                warnings.append(
                    f"Specified overlap_mm ({overlap:.1f} mm) differs from (length_mm - pi*D) "
                    f"({actual_overlap:.1f} mm) by {diff:.1f} mm. Check bottle diameter vs. cut length."
                )

    # 4. Roll & utilities checks
    wind_dir = label.get("roll_wind_direction")
    if not isinstance(wind_dir, int) or not (1 <= wind_dir <= 8):
        errors.append("label.roll_wind_direction must be an integer between 1 and 8.")

    flow = str(utilities.get("flow_direction", "")).strip()
    if flow not in SUPPORTED_FLOW_DIRECTIONS:
        errors.append(
            f"utilities_and_layout.flow_direction '{flow}' must be 'left_to_right' or 'right_to_left'."
        )

    freq = utilities.get("frequency_hz")
    if freq not in (50, 60):
        errors.append(f"utilities_and_layout.frequency_hz ({freq}) must be 50 or 60.")

    air = utilities.get("compressed_air_mpa")
    if not isinstance(air, (int, float)) or not (0.4 <= air <= 1.0):
        warnings.append(
            f"utilities_and_layout.compressed_air_mpa ({air} MPa) is outside typical 0.6-0.8 MPa range."
        )

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a bottle labeling machine RFQ YAML or JSON specification."
    )
    parser.add_argument("rfq_file", type=Path, help="Path to filled RFQ YAML or JSON file.")
    args = parser.parse_args(argv)

    if not args.rfq_file.exists():
        print(f"ERROR: File not found: {args.rfq_file}", file=sys.stderr)
        return 2

    try:
        data = load_rfq_file(args.rfq_file)
    except Exception as exc:
        print(f"ERROR: Failed to parse {args.rfq_file}: {exc}", file=sys.stderr)
        return 2

    errors, warnings = validate_rfq(data)

    for warning in warnings:
        print(f"[WARN]  {warning}")
    for error in errors:
        print(f"[ERROR] {error}")

    if errors:
        print(f"\nValidation FAILED ({len(errors)} error(s), {len(warnings)} warning(s)).")
        return 1

    print(f"Validation PASSED ({len(warnings)} warning(s)). Ready to share with suppliers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
