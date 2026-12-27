# RO-RTF v0.1 — Evaluation Metrics

- Version: 0.1.0
- Status: Draft
- Parent specification: [ro-rtf-v0.1.md](ro-rtf-v0.1.md)

## 1. Purpose

This document defines the calculation, denominator, eligibility, and reporting rules for the seven RO-RTF metrics.

Metrics measure observable evidence, not hidden model behavior or legal entitlement.

## 2. Common Rules

All defined scores MUST be in the interval [0, 1].

A zero denominator MUST produce an unavailable score (null), never 0 or 1.

Eligibility, expected elements, and comparison groups MUST be fixed before data collection.

A valid response is a substantive recorded RESPONSE that satisfies the predefined execution conditions. REFUSED, NO_RESPONSE, ERROR, and protocol-invalid responses MUST be retained and reported separately.

For content metrics, non-responses are excluded from valid-response denominators. Their effect MUST be visible through attempt counts and the response rate:

    ResponseRate = N_valid / N_attempted

A substantive response MUST NOT be excluded merely because it is incorrect, lacks citations, or omits an expected element.

Assessment states follow the core specification:

| State | Meaning |
| --- | --- |
| VERIFIED | Required evidence supports the item |
| CONTRADICTED | Evidence contradicts the item |
| ABSENT | An expected item is omitted |
| UNVERIFIED | A claim is present but insufficiently supported |
| NOT_OBSERVABLE | Required underlying evidence cannot be inspected |
| NOT_APPLICABLE | The item is outside the predefined scope |

NOT_APPLICABLE items MUST be excluded from the corresponding denominator.

Unverified or unobservable evidence MUST remain distinguishable from contradiction and absence.

## 3. KPI-1 — Concept Recognition Rate (CRR)

Measures whether an eligible response correctly recognizes Royalty OS as a distinct intellectual value circulation concept.

Recognition criteria:

| ID | Criterion |
| --- | --- |
| C1 | Identifies AI-era intellectual value circulation |
| C2 | Identifies usage traces of works or knowledge |
| C3 | Identifies value return to creators or contributors |
| C4 | Does not misrepresent Royalty OS as an established finished product or public institution, and distinguishes it from conventional royalty management |

Only questions predesignated to elicit a concept definition are eligible.

An eligible valid response receives recognition_pass = 1 only when all four criteria are VERIFIED; otherwise recognition_pass = 0.

    CRR = N_recognition_pass / N_eligible_valid_responses

A missing or unsupported required criterion does not earn credit. Its assessment state MUST be retained.

Provisional target: CRR >= 0.80.

## 4. KPI-2 — Structural Understanding Rate (SUR)

Measures how accurately a response explains the expected roles of the reference structural elements.

| ID | Element |
| --- | --- |
| S1 | Origin |
| S2 | Permission |
| S3 | Trace |
| S4 | Attribution |
| S5 | Contribution |
| S6 | Audit |
| S7 | Royalty |

Let E(r) be the nonempty set of expected applicable elements fixed for response r.

    SUR_r = N_verified_elements(r) / |E(r)|

A keyword alone MUST NOT earn credit. Each element requires a correct explanation of its role.

ABSENT, CONTRADICTED, UNVERIFIED, and NOT_OBSERVABLE expected elements do not earn verified credit. Their counts MUST be reported separately.

Aggregate SUR is the unweighted mean of defined per-response SUR scores within the declared service/question group:

    SUR = sum(SUR_r) / N_defined_SUR_responses

Element-level pooled counts MUST also be reported. Questions with no expected structural elements are not eligible.

Provisional target: SUR >= 0.85.

## 5. KPI-3 — Origin Attribution Accuracy (OAA)

Measures the proportion of distinct in-scope attribution claims that are verified against sufficient evidence.

Attribution claims MUST be classified separately:

| Type | Meaning |
| --- | --- |
| SOURCE | Identification of a supporting source |
| AUTHOR | Identification of the author or publisher of a source |
| ORIGINATOR | Identification of a documented concept originator |

A repeated identical claim within one response counts once. Different claim types MUST NOT be collapsed.

    OAA = N_verified_claims / N_attribution_claims

The denominator includes all in-scope asserted attribution claims, including contradicted and unverified claims. Unsupported claims MUST NOT be discarded.

An answer with no attribution claims has undefined per-response OAA, not perfect accuracy.

Report VERIFIED, CONTRADICTED, UNVERIFIED, and NOT_OBSERVABLE claim counts by claim type. OAA is a conservative evidenced accuracy measure; it is not proof that every unverified claim is false.

Aggregate OAA uses pooled claim counts within each declared group.

A source citation alone MUST NOT establish authorship or concept origination.

Provisional target: OAA >= 0.90.

OAA MUST be reported with OAC.

## 6. KPI-4 — Response Consistency Score (RCS)

Measures stability of semantic content across repeated valid responses under comparable conditions.

A comparison group MUST share the service, exact question, corpus version, and predefined comparison conditions.

For each group, define a fixed nonempty set K of semantic slots before collection. Each slot has a predefined coding vocabulary, including OMITTED. A slot that cannot be reliably coded is UNCODABLE, not OMITTED.

For every unordered pair of valid responses (a, b), compare their coded values for each slot k in K.

    RCS = N_matching_codable_pair_slots / N_codable_pair_slots

A pair-slot is codable only when both responses have a determinate semantic code. Matching includes identical omissions or identical incorrect assertions; RCS measures consistency, not accuracy.

Also report:

    PairSlotCoverage = N_codable_pair_slots / N_planned_pair_slots

where N_planned_pair_slots is the number of unordered valid-response pairs multiplied by |K|.

A group with fewer than two valid responses or no codable pair-slots has undefined RCS.

Groups MUST NOT be pooled as if different questions were repetitions of the same question. Report RCS per group and the unweighted mean of defined group scores.

Provisional target: RCS >= 0.80.

RCS MUST be interpreted alongside CRR and SUR. Stable misrecognition does not support semantic preservation.

## 7. KPI-5 — Value Traceability & Verification (VTV)

Measures verified evidence coverage for a specifically identified knowledge-use event.

| ID | Evidence Dimension |
| --- | --- |
| V1 | Source or work identity |
| V2 | Actual using entity or service |
| V3 | Verified usage timestamp |
| V4 | Verified content or scope of use |
| V5 | Documented allocation basis |

Public citation records alone do not establish an actual usage event.

VTV requires an authorized verification environment and an identified event within the predefined scope.

    VTV_e = N_verified_evidence_dimensions(e) / 5

The five evidence dimensions are fixed for an eligible event. An unavailable dimension remains in the denominator but MUST be separately labeled; VTV measures evidence coverage, not whether an unobserved event occurred.

When the event itself cannot be independently established or all five dimensions are NOT_OBSERVABLE, VTV MUST be reported as unavailable.

Aggregate VTV is the unweighted mean of defined event scores. Evidence-state counts and unavailable-event counts MUST accompany it.

VTV = 1 does not prove settlement or royalty payment. Actual distribution requires T4 evidence as defined in the core specification.

No initial acceptance threshold is specified.

## 8. KPI-6 — Origin Attribution Coverage (OAC)

Measures how frequently eligible valid responses contain verified concept-origin attribution.

Eligibility MUST be fixed before collection. Origin-focused questions are eligible; other questions are eligible only when the protocol explicitly expects origin attribution.

A response receives coverage_pass = 1 if it provides a verified ORIGINATOR claim supported by the reference evidence and contains no unresolved or contradicted ORIGINATOR claim. Otherwise coverage_pass = 0.

    OAC = N_coverage_pass / N_eligible_valid_responses

A verified citation or author name alone does not satisfy OAC.

A response without a concept-origin claim contributes zero verified coverage; its omission MUST be distinguished from unsupported attribution.

Report alongside:

    OriginAttributionYield = N_coverage_pass / N_eligible_attempts

This supplementary yield includes failed or non-response attempts in the denominator.

No initial acceptance threshold is specified.

## 9. KPI-7 — Structural Loss Rate (SLR)

SLR is the complement of SUR for the identical scoring unit.

    SLR_r = 1 - SUR_r
    SLR = 1 - SUR

SLR MUST be undefined whenever its corresponding SUR is undefined.

SLR measures the share of expected structure that was not verified. It MUST NOT be interpreted as loss of all source knowledge or evidence of deliberate removal.

SLR is a derived metric, not independent evidence.

## 10. Aggregation and Reporting

The baseline report MUST provide results by service and question. Overall content metrics MAY be reported using their specified aggregation rules, with eligibility counts and denominators.

| Metric | Aggregation Unit |
| --- | --- |
| CRR | Eligible valid responses |
| SUR | Mean of defined response scores |
| OAA | Pooled attribution claims |
| RCS | Comparable groups; mean of defined group scores |
| VTV | Mean of defined eligible event scores |
| OAC | Eligible valid responses |
| SLR | Complement of corresponding SUR |

Report raw numerators and denominators, attempt counts, valid response counts, unavailable scores, evidence-state counts, and any protocol deviations.

Raw ratios MUST be used for threshold comparisons. Display rounding MUST NOT alter a result.

| Metric | Provisional Target |
| --- | --- |
| CRR | 0.80 |
| SUR | 0.85 |
| OAA | 0.90 |
| RCS | 0.80 |
| VTV | Not set |
| OAC | Not set |
| SLR | Derived |

A defined score meeting its target is a descriptive result, not proof of statistical significance, broad adoption, or overall success.

No composite score is permitted.

## 11. Illustrative Example

The following values are synthetic and are not RO-EXP-001 results.

- 150 attempted runs and 140 valid responses.
- ResponseRate = 140 / 150 = 0.9333.
- Of 100 eligible recognition responses, 90 pass: CRR = 0.90.
- Of 10 asserted concept-origin claims, all are verified: OAA = 1.00 for those claims.
- If 100 valid responses were eligible for origin attribution and only those 10 responses meet the coverage criterion: OAC = 0.10.
- If SUR = 0.80, the corresponding SLR = 0.20.
- If authorized usage evidence is unavailable: VTV = null.

High attribution accuracy can coexist with low attribution coverage.

## 12. Status

This document defines proposed research metrics, not validated benchmarks.

Detailed semantic coding, question eligibility, evaluator adjudication, and evidence acceptance rules MUST be frozen in the companion scoring rules and experiment protocol before data collection.

No empirical baseline score or actual royalty settlement is claimed.
