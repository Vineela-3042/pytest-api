Bugs found during testing:

1. Schema Validation: The pet schema in `schemas.py` incorrectly defined the name field as type `integer` instead of `string`, causing all schema validations to fail. Fixed by changing to `type`: `string`.

2. Missing Order Schema: The `schemas.py` file only contained the pet schema but no order schema, prevents the validation of order endpoint responses.

3. JSONDecodeError for Negative order ID: API returns JSON for valid response for non-existent IDs (like `999` or `3`) but returns HTML 404 pages for invalid route formats (like `-1`), causing `JSONDecodeError` in tests

