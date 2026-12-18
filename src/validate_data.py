"""Validate the synthetic SWYNEX delivery-run dataset."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


class ValidationError(ValueError):
    """Raised when an input file does not satisfy the documented rules."""


def validate_records(records: list[dict[str, str]]) -> list[dict[str, str]]:
    """Validate records and return them unchanged if every record is valid."""
    if not records:
        raise ValidationError("Input contains no records.")

    seen_ids: set[str] = set()
    for row_number, record in enumerate(records, start=2):
        missing = [field for field in REQUIRED_FIELDS if field not in record]
        if missing:
            raise ValidationError(
                f"Row {row_number}: missing required columns: {', '.join(missing)}"
            )

        for field in REQUIRED_FIELDS:
            value = record[field]
            if value is None or not str(value).strip():
                raise ValidationError(
                    f"Row {row_number}: '{field}' must not be empty."
                )

        run_id = str(record["run_id"]).strip()
        if run_id in seen_ids:
            raise ValidationError(
                f"Row {row_number}: duplicate run_id '{run_id}'."
            )
        seen_ids.add(run_id)

        try:
            duration = int(record["duration_seconds"])
        except (TypeError, ValueError) as exc:
            raise ValidationError(
                f"Row {row_number}: duration_seconds must be an integer."
            ) from exc
        if duration < 0:
            raise ValidationError(
                f"Row {row_number}: duration_seconds must be zero or greater."
            )

    return records


def read_csv(path: Path) -> list[dict[str, str]]:
    """Read a CSV file while preserving the supplied field names."""
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != REQUIRED_FIELDS:
            raise ValidationError(
                "CSV columns must be exactly: " + ", ".join(REQUIRED_FIELDS)
            )
        return list(reader)


def write_csv(path: Path, records: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(records)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate delivery-run CSV data.")
    parser.add_argument("input", type=Path, help="Path to source CSV")
    parser.add_argument("output", type=Path, help="Path for validated CSV")
    args = parser.parse_args()

    try:
        records = validate_records(read_csv(args.input))
        write_csv(args.output, records)
    except (OSError, ValidationError) as error:
        parser.exit(1, f"VALIDATION FAILED: {error}\\n")

    print(f"VALIDATION PASSED: {len(records)} records written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
