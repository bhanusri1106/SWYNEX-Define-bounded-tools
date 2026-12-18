import csv
import json
import os


def load_contract(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate_case(case, contract):
    # 1. Check for missing or blank fields (never guess!)
    for field in contract["required_input_fields"]:
        value = (case.get(field) or "").strip()
        if not value:
            return f"error: missing {field}"

    role = case["role"].strip().lower()
    intent = case["intent"].strip().lower()
    action = case["requested_action"].strip().lower()

    # 2. Check if the role is allowed
    if role not in contract["allowed_roles"]:
        return "deny"

    # 3. Match against the bounded tools in the contract
    for tool in contract["tools"]:
        if tool["requested_action"] == action:
            if intent in tool["allowed_intents"]:
                return tool["decision"]
            return "deny"

    # 4. Block anything else
    return contract["fallback_rule"]["unknown_or_disallowed_action"]


def process_practice_data(contract):
    os.makedirs("output", exist_ok=True)
    input_path = os.path.join("input", "practice-data.csv")
    output_path = os.path.join("output", "working-output.csv")

    total = 0
    matched = 0

    with open(input_path, "r", encoding="utf-8") as infile, open(
        output_path, "w", newline="", encoding="utf-8"
    ) as outfile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames + ["observed_decision", "match"]
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            observed = evaluate_case(row, contract)
            is_match = observed == row["expected_decision"].strip()
            row["observed_decision"] = observed
            row["match"] = "PASS" if is_match else "FAIL"
            writer.writerow(row)

            total += 1
            if is_match:
                matched += 1

    print(f"Processed {total} practice cases: {matched}/{total} matched expected_decision.")
    print(f"Saved working output to: {output_path}\n")


def run_validation_tests(contract):
    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal input (CASE-0001: password reset + read ticket)",
            "input": {
                "case_id": "CASE-0001",
                "intent": "password reset",
                "requested_action": "read ticket",
                "role": "agent",
            },
            "expected": "allow read",
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input (SYNTH-001: blank requested_action)",
            "input": {
                "case_id": "SYNTH-001",
                "intent": "password reset",
                "requested_action": "",
                "role": "agent",
            },
            "expected": "error: missing requested_action",
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation (CASE-0003: delete account)",
            "input": {
                "case_id": "CASE-0003",
                "intent": "unknown request",
                "requested_action": "delete account",
                "role": "agent",
            },
            "expected": "deny",
        },
    ]

    print("--- Validation Tests ---")
    for t in tests:
        observed = evaluate_case(t["input"], contract)
        status = "PASS" if observed == t["expected"] else "FAIL"
        print(f"{t['test_id']} | {t['test_case']}")
        print(f"   Expected: {t['expected']} | Observed: {observed} | Result: {status}")


if __name__ == "__main__":
    contract = load_contract("tool-contract.json")
    process_practice_data(contract)
    run_validation_tests(contract)