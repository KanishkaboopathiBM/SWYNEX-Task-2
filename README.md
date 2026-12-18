# SWYNEX DevOps Internship – Task 2: Build CI Tests

## Project overview
This project implements a simulated delivery-pipeline quality check using the
supplied synthetic practice dataset. GitHub Actions runs a lint gate, a test
gate, and a validation command on pushes and pull requests targeting `main`.

## Input fields
The source dataset contains 24 records and these five fields:
- `run_id`: synthetic identifier (preserved as text)
- `stage`: fictional practice stage
- `status`: fictional practice status
- `duration_seconds`: duration in seconds
- `version`: fictional version label (preserved as text)

## Validation rules and assumptions
- All five supplied columns must be present in the documented order.
- Every field must contain a non-empty value.
- `run_id` must be unique within one input file.
- `duration_seconds` must be an integer greater than or equal to zero.
- Stage, status and version are treated as non-empty fictional labels.
  The supplied dictionary gives examples but does not define exhaustive
  allowed-value lists, so this project does not invent enumerations.
- A file is accepted as a whole only when every record is valid.
- Validated records are written without silently changing supplied values.

## Repository layout
- `data/original/`: unchanged supplied CSV and data dictionary
- `data/input/`: supplied mock JSON input
- `data/output/`: validated working CSV
- `src/validate_data.py`: validation and CSV output logic
- `tests/`: automated positive and negative tests
- `.github/workflows/ci.yml`: GitHub Actions CI configuration
- `evidence/validation-results.csv`: three required validation scenarios
- `evidence/local-validation.txt`: local execution evidence

## Run locally (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
ruff check .
pytest -v
python src/validate_data.py data/original/practice-data.csv data/output/validated-output.csv
```

## CI gates
1. **Lint gate:** `ruff check .` checks Python style and common errors.
2. **Test gate:** `pytest -v` runs the automated validation tests.
3. The final CI step validates the supplied practice CSV and writes the output.

## Validation scenarios
See `evidence/validation-results.csv` for expected result, observed result,
pass/fail and evidence references. The test suite includes normal, empty,
negative-duration, duplicate-ID and missing-value cases.

## Limitations
- This is a simulated local-data project; it does not deploy software or
  connect to production systems.
- The mock JSON is retained as a supplied example; the implemented
  processing workflow reads the supplied practice CSV.
- No external service, credentials, API keys or real customer data are used.
- The GitHub Actions result must be confirmed after this repository is pushed
  to GitHub; local test evidence is not a substitute for a hosted CI run.
