from pathlib import Path

from scripts.validate_rfq import load_rfq_file, validate_rfq

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_example_rfq_passes_cleanly() -> None:
    sample = REPO_ROOT / "examples" / "sample-rfq-18000bph-pet-water-opp.yaml"
    data = load_rfq_file(sample)
    errors, warnings = validate_rfq(data)
    assert errors == []
    assert warnings == []


def test_blank_template_flags_tbd_fields() -> None:
    template = REPO_ROOT / "templates" / "02-labeling-machine-rfq-spec.yaml"
    data = load_rfq_file(template)
    errors, _ = validate_rfq(data)
    assert any("TBD" in err for err in errors)


def test_short_wrap_around_label_fails_geometry_check() -> None:
    sample = REPO_ROOT / "examples" / "sample-rfq-18000bph-pet-water-opp.yaml"
    data = load_rfq_file(sample)
    data["label"]["length_mm"] = 180.0  # Shorter than pi * 64 = 201.06 mm
    errors, _ = validate_rfq(data)
    assert any("shorter than round bottle circumference" in err for err in errors)


def test_undersized_labeler_speed_fails() -> None:
    sample = REPO_ROOT / "examples" / "sample-rfq-18000bph-pet-water-opp.yaml"
    data = load_rfq_file(sample)
    data["throughput"]["required_labeler_rated_bph"] = 12000
    errors, _ = validate_rfq(data)
    assert any("slower than upstream filler" in err for err in errors)


def test_tight_overcapacity_buffer_emits_warning() -> None:
    sample = REPO_ROOT / "examples" / "sample-rfq-18000bph-pet-water-opp.yaml"
    data = load_rfq_file(sample)
    data["throughput"]["required_labeler_rated_bph"] = 15500
    errors, warnings = validate_rfq(data)
    assert errors == []
    assert any("overcapacity" in w for w in warnings)
