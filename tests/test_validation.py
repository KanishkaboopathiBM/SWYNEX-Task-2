import csv

import pytest

from src.validate_data import ValidationError, read_csv, validate_records, write_csv


def sample_record(**changes):
    record = {
        "run_id": "RUN-TEST-001",
        "stage": "processing",
        "status": "pending",
        "duration_seconds": "41",
        "version": "Version 1",
    }
    record.update(changes)
    return record


def test_normal_sample_input_has_24_valid_records():
    records = read_csv(__import__("pathlib").Path("data/original/practice-data.csv"))
    assert len(records) == 24
    assert len(validate_records(records)) == 24


def test_empty_input_is_rejected():
    with pytest.raises(ValidationError, match="no records"):
        validate_records([])


def test_negative_duration_is_rejected():
    with pytest.raises(ValidationError, match="zero or greater"):
        validate_records([sample_record(duration_seconds="-1")])


def test_duplicate_run_id_is_rejected():
    with pytest.raises(ValidationError, match="duplicate run_id"):
        validate_records([sample_record(), sample_record(stage="shipped")])


def test_missing_required_value_is_rejected():
    with pytest.raises(ValidationError, match="must not be empty"):
        validate_records([sample_record(status="")])


def test_validated_output_preserves_records(tmp_path):
    records = [sample_record()]
    output = tmp_path / "validated.csv"
    write_csv(output, validate_records(records))
    with output.open(newline="", encoding="utf-8") as file:
        written = list(csv.DictReader(file))
    assert written == records
