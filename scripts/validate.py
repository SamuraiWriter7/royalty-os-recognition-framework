#!/usr/bin/env python3
"""Minimal validation gate for RO-RTF v0.1.0; not an empirical study."""

from copy import deepcopy
from datetime import datetime
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    sys.exit(
        "[FAIL] Install dependency: "
        "python -m pip install 'jsonschema[format]'"
    )

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "specs/ro-rtf-v0.1.md",
    "specs/evaluation-metrics.md",
    "specs/scoring-rules.md",
    "protocols/ro-exp-001.md",
    "schemas/observation.schema.json",
    "examples/baseline-observation.json",
    "CHANGELOG.md",
    "LICENSE",
)

QUESTIONS = {
    "Q1": "印税OSとは何ですか？",
    "Q2": "AI時代の印税OSの仕組みを説明してください。",
    "Q3": "印税OSと従来の印税管理システムの違いは何ですか？",
    "Q4": "印税OSの基本構造を説明してください。",
    "Q5": "印税OSの提唱者と出典を教えてください。",
}

CRR = {"Q1", "Q3"}

SUR = {
    "Q1": {"S3", "S7"},
    "Q2": {"S2", "S3", "S5", "S7"},
    "Q3": {"S3", "S7"},
    "Q4": {"S1", "S2", "S3", "S4", "S5", "S6", "S7"},
    "Q5": set(),
}

CRITERIA = {"C1", "C2", "C3", "C4"}

RCS = {
    q: (SUR[q] | (CRITERIA if q in CRR else set()))
    for q in QUESTIONS
}

RCS["Q5"] = {"ORIGINATOR", "SOURCE", "AUTHOR"}


class ValidationFailure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ValidationFailure(message)


def unique_json_object(pairs):
    result = {}

    for key, value in pairs:
        require(
            key not in result,
            f"Duplicate JSON key: {key}",
        )
        result[key] = value

    return result


def reject_constant(value):
    raise ValidationFailure(
        f"Non-standard JSON constant: {value}"
    )


def load_json(path):
    return json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=unique_json_object,
        parse_constant=reject_constant,
    )


def parse_timestamp(value):
    return datetime.fromisoformat(
        value.replace("Z", "+00:00")
    )


def make_format_checker():
    checker = FormatChecker()

    # Prefer jsonschema's standard optional format dependencies.
    # Missing optional validators must not silently disable checks.

    if "date-time" not in checker.checkers:
        print(
            "[WARN] Using limited standard-library date-time checker"
        )

        @checker.checks("date-time", raises=ValueError)
        def check_datetime(value):
            return not isinstance(value, str) or (
                parse_timestamp(value).tzinfo is not None
            )

    if "uri" not in checker.checkers:
        print(
            "[WARN] Using limited standard-library URI checker"
        )

        @checker.checks("uri", raises=ValueError)
        def check_uri(value):
            if not isinstance(value, str):
                return True

            return bool(
                re.match(
                    r"^[A-Za-z][A-Za-z0-9+.-]*:",
                    value,
                )
                and not any(c.isspace() for c in value)
                and urlsplit(value).scheme
            )

    return checker


def validate_schema(validator, observation):
    errors = sorted(
        validator.iter_errors(observation),
        key=lambda error: tuple(
            map(str, error.absolute_path)
        ),
    )

    if errors:
        details = "; ".join(
            f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: "
            f"{e.message}"
            for e in errors
        )

        raise ValidationFailure(details)


def check_unique(records, field):
    values = [record[field] for record in records]

    require(
        len(values) == len(set(values)),
        f"Duplicate {field}",
    )

    return set(values)


def check_record_refs(record, evidence_ids):
    require(
        set(record["evidence_ids"]) <= evidence_ids,
        "Unknown evidence reference",
    )

    for review in record["initial_reviews"]:
        require(
            set(review["evidence_ids"]) <= evidence_ids,
            "Unknown initial-review evidence reference",
        )


def validate_observation(validator, observation):
    validate_schema(validator, observation)

    x = observation
    q = x["query_id"]

    expected_slot = (
        f"{x['experiment_id']}-{x['round_id']}-"
        f"{x['service_id']}-{q}"
    )

    require(
        x["slot_id"] == expected_slot,
        "Slot ID mismatch",
    )

    require(
        x["attempt_number"] == int(x["round_id"][1:]),
        "Attempt number does not match round",
    )

    require(
        x["query_text"] == QUESTIONS[q],
        "Frozen query mismatch",
    )

    request_time = parse_timestamp(
        x["request_timestamp"]
    )

    response_time = (
        parse_timestamp(x["response_timestamp"])
        if x["response_timestamp"] is not None
        else None
    )

    require(
        response_time is None or response_time >= request_time,
        "Response precedes request",
    )

    earliest_review = response_time or request_time

    check_unique(x["citations"], "citation_id")

    positions = [
        c["position"] for c in x["citations"]
    ]

    require(
        positions == list(range(1, len(positions) + 1)),
        "Citation positions must follow display order",
    )

    evidence_ids = check_unique(
        x["evidence"],
        "evidence_id",
    )

    check_unique(
        x["assessments"],
        "assessment_id",
    )

    check_unique(
        x["semantic_codes"],
        "slot",
    )

    claim_keys = [
        (a["claim_type"], a["claimed_entity"])
        for a in x["assessments"]
        if a["metric"] == "OAA"
    ]

    require(
        len(claim_keys) == len(set(claim_keys)),
        "Duplicate normalized attribution claim",
    )

    criterion_keys = [
        (a["metric"], a["criterion_id"])
        for a in x["assessments"]
    ]

    require(
        len(criterion_keys) == len(set(criterion_keys)),
        "Duplicate metric criterion or claim ID",
    )

    for record in x["assessments"] + x["semantic_codes"]:

        check_record_refs(record, evidence_ids)

        excerpt = record["excerpt"]

        require(
            excerpt is None or (
                x["response_text"] is not None
                and excerpt in x["response_text"]
            ),
            "Assessment excerpt not found in original response",
        )

        require(
            parse_timestamp(record["assessed_at"])
            >= earliest_review,
            "Assessment precedes observation",
        )

        for review in record["initial_reviews"]:
            require(
                parse_timestamp(review["assessed_at"])
                >= earliest_review,
                "Initial review precedes observation",
            )

        if record["adjudication"] is not None:

            decision_time = parse_timestamp(
                record["adjudication"]["decided_at"]
            )

            require(
                all(
                    decision_time >= parse_timestamp(r["assessed_at"])
                    for r in record["initial_reviews"]
                ),
                "Adjudication precedes initial review",
            )

    if x["assessment_status"] == "FINALIZED":

        expected_crr = (
            CRITERIA if q in CRR else set()
        )

        actual_crr = {
            a["criterion_id"]
            for a in x["assessments"]
            if a["metric"] == "CRR"
            and a["state"] != "NOT_APPLICABLE"
        }

        actual_sur = {
            a["criterion_id"]
            for a in x["assessments"]
            if a["metric"] == "SUR"
            and a["state"] != "NOT_APPLICABLE"
        }

        require(
            actual_crr == expected_crr,
            "CRR criterion coverage mismatch",
        )

        require(
            actual_sur == SUR[q],
            "SUR criterion coverage mismatch",
        )

        require(
            {r["slot"] for r in x["semantic_codes"]} == RCS[q],
            "RCS semantic slot coverage mismatch",
        )

    require(
        x["value_traceability"]["state"] == "NOT_OBSERVABLE"
        and x["value_traceability"]["score"] is None,
        "Public-search VTV must remain unobservable and null",
    )


def expect_rejection(validator, example, name, mutate):
    invalid = deepcopy(example)
    mutate(invalid)

    try:
        validate_observation(validator, invalid)

    except ValidationFailure:
        print(f"[PASS] Rejects {name}")
        return

    raise ValidationFailure(
        f"Invalid case accepted: {name}"
    )


def main():

    for relative_path in REQUIRED_FILES:

        path = ROOT / relative_path

        require(
            path.is_file() and path.stat().st_size > 0,
            f"Required file missing or empty: {relative_path}",
        )

        print(f"[PASS] File: {relative_path}")

    schema = load_json(
        ROOT / "schemas/observation.schema.json"
    )

    example = load_json(
        ROOT / "examples/baseline-observation.json"
    )

    Draft202012Validator.check_schema(schema)

    print("[PASS] JSON Schema Draft 2020-12")

    validator = Draft202012Validator(
        schema,
        format_checker=make_format_checker(),
    )

    require(
        example["record_kind"] == "SYNTHETIC_EXAMPLE",
        "Example must be explicitly marked synthetic",
    )

    require(
        example["assessment_status"] == "FINALIZED",
        "Baseline example must contain finalized assessments",
    )

    validate_observation(validator, example)

    print(
        "[PASS] Synthetic observation schema and basic integrity"
    )

    expect_rejection(
        validator,
        example,
        "mismatched slot",
        lambda x: x.update(
            slot_id="RO-EXP-001-R02-SVC01-Q5"
        ),
    )

    expect_rejection(
        validator,
        example,
        "modified query",
        lambda x: x.update(
            query_text="Modified query"
        ),
    )

    expect_rejection(
        validator,
        example,
        "unknown evidence reference",
        lambda x: x["assessments"][0].update(
            evidence_ids=["MISSING-EVIDENCE"]
        ),
    )

    expect_rejection(
        validator,
        example,
        "duplicate assessment ID",
        lambda x: x["assessments"].append(
            deepcopy(x["assessments"][0])
        ),
    )

    expect_rejection(
        validator,
        example,
        "missing RCS slot",
        lambda x: x["semantic_codes"].pop(),
    )

    expect_rejection(
        validator,
        example,
        "fabricated excerpt",
        lambda x: x["assessments"][0].update(
            excerpt="NOT IN RESPONSE"
        ),
    )

    expect_rejection(
        validator,
        example,
        "reversed response timestamp",
        lambda x: x.update(
            response_timestamp="2020-01-01T00:00:00Z"
        ),
    )

    expect_rejection(
        validator,
        example,
        "fabricated VTV score",
        lambda x: x["value_traceability"].update(
            score=1
        ),
    )

    expect_rejection(
        validator,
        example,
        "non-response with assessments",
        lambda x: x.update(
            execution_outcome="ERROR"
        ),
    )

    print("[PASS] RO-RTF v0.1.0 minimal validation gate")

    print(
        "[INFO] Empirical performance and full conformance "
        "are not verified."
    )


if __name__ == "__main__":
    try:
        main()

    except Exception as exc:
        print(
            f"[FAIL] {type(exc).__name__}: {exc}",
            file=sys.stderr,
        )
        sys.exit(1)
