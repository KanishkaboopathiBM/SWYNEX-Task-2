# Assumptions and decisions

- Used Python with pytest and Ruff because the assignment asks for lint and
  test gates and the supplied data is a small CSV dataset.
- Preserved the supplied field names and duration unit exactly.
- Treated all five fields as required and non-empty.
- Required unique `run_id` values to identify each run unambiguously.
- Required `duration_seconds` to be an integer >= 0.
- Did not restrict `stage`, `status`, or `version` to a fixed list because
  the supplied data dictionary provides examples, not a complete schema.
- Kept the original practice CSV unchanged and wrote accepted data to a
  separate output file.
- Used a clearly labeled negative-duration test record as synthetic test
  input; it is not added to the supplied source dataset.
