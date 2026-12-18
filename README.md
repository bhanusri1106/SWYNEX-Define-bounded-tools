# Support Triage Agent — Bounded Tools (Simulated)

This project defines bounded tools (read-only access, human approval boundaries, and blocked actions) for a simulated customer support triage agent using synthetic practice data.

## Project Files

- `input/` — Original untouched practice files (`practice-data.csv`, `mock-input.json`, `data-dictionary.csv`).
- `assumptions.md` — Input assumptions and scope recorded before building.
- `tool-contract.json` — Tool contract defining read-only, approval-gated, and denied actions.
- `triage_agent.py` — Python script that applies `tool-contract.json` to the 24 practice cases and runs validation tests.
- `output/working-output.csv` — Generated results showing expected vs. observed decisions for all 24 cases.
- `validation-template.csv` — Test log covering normal input, missing input, and constraint violation.

## Tool Boundaries Defined

1. **Read-Only (`read_ticket`)** — Allows reading ticket details for `password reset` (`allow read`). Cannot modify or delete data.
2. **Approval Boundary (`change_plan`)** — Pauses `billing question` plan-change requests until a human approves (`require approval`), regardless of role.
3. **Blocked Action (`delete_account`)** — Always blocked (`deny`) for all roles to prevent destructive changes.
4. **Missing/Unknown Input Rule** — Never guesses or fills in blank fields; stops and reports an error (`error: missing <field>`).

## Workflow (Original to Output)

`input/practice-data.csv` + `tool-contract.json` -> `triage_agent.py` -> `output/working-output.csv` + `validation-template.csv`

## How to Run (Reproducibility)

Make sure Python 3 is installed, then run:

```bash
python triage_agent.py