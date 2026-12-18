# Assumptions and Scope

Before building the tool contract, I checked `input/practice-data.csv` and `input/data-dictionary.csv` and noted these assumptions:

1. **Practice data only:** All 24 rows (`CASE-0001` to `CASE-0024`) are fictional examples. There are no real customer records, passwords, or API keys.
2. **Input columns:** Every row has 5 text fields: `case_id`, `intent`, `requested_action`, `role`, and `expected_decision`.
3. **Do not guess missing values:** If any required field (`case_id`, `intent`, `requested_action`, or `role`) is blank or missing, the tool should not silently fill it in. It must stop and flag the error.
4. **Rules seen in the data:**
   - `read ticket` (for `password reset`) is always `allow read` for all roles (`agent`, `owner`, `requester`).
   - `change plan` (for `billing question`) always needs `require approval`, even if the role is `owner`.
   - `delete account` (for `unknown request`) is always `deny`, even if the role is `owner`.
5. **Local simulation:** Everything runs locally on sample data without connecting to any real support or billing system.