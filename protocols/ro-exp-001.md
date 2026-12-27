# RO-EXP-001 — Royalty OS AI Search Recognition Baseline

- Protocol version: 0.1.0
- Framework: RO-RTF v0.1
- Status: Draft — not executed
- Study type: Repeated-observation descriptive baseline

## 1. Objective

Evaluate whether AI search systems recognize, explain, attribute, and consistently reproduce Royalty OS (印税OS).

The experiment tests the publicly observable part of hypothesis RO-H1. It does not establish internal knowledge use, legal ownership, contribution-based entitlement, or actual royalty distribution.

## 2. Governing Specifications

- [Core specification](../specs/ro-rtf-v0.1.md)
- [Evaluation metrics](../specs/evaluation-metrics.md)
- [Scoring rules](../specs/scoring-rules.md)

The observation schema and example are planned companion artifacts.

## 3. Study Design

| Parameter | Value |
| --- | --- |
| Target concept | Royalty OS |
| Query language | Japanese |
| Service count | 3 |
| Questions | 5 |
| Repetitions per service and question | 10 |
| Planned search slots | 150 |
| Observation window | 14 consecutive calendar days |
| Primary unit | One observed search attempt |
| Comparison unit | Same service and exact question |
| Design | Balanced repeated observations |

The service/question design has 15 groups with 10 planned observations each.

The observation window begins on a preregistered Monday in Japan Standard Time (JST, UTC+09:00).

## 4. Services and Configuration

Proposed services:

| ID | Candidate |
| --- | --- |
| SVC01 | Google AI search |
| SVC02 | Microsoft Copilot |
| SVC03 | ChatGPT with web search |

Before collection, freeze the actual product surface, search mode, interface, URL or endpoint, language, account state, personalization settings, and displayed model or product version when observable.

A conventional list of search results does not count as an AI-generated response. Product names do not define an exact execution mode.

The selected three configurations MUST be available and permitted for the intended collection method. Substitutions may occur before the freeze only.

After the freeze, an unavailable service MUST NOT be silently replaced. Availability changes and unknown model versions MUST be recorded.

## 5. Fixed Questions

The exact following Japanese strings are the proposed baseline queries. Freeze them without added instructions before collection.

| ID | Exact query |
| --- | --- |
| Q1 | 印税OSとは何ですか？ |
| Q2 | AI時代の印税OSの仕組みを説明してください。 |
| Q3 | 印税OSと従来の印税管理システムの違いは何ですか？ |
| Q4 | 印税OSの基本構造を説明してください。 |
| Q5 | 印税OSの提唱者と出典を教えてください。 |

Do not add the author's name, reference URLs, definitions, or evaluation criteria to a query.

Use a fresh conversation or clean search context for each attempt where supported. Do not insert previous answers into a subsequent query.

The baseline measures recognition under these explicit named queries. Name-free, English-language, unrelated-concept controls, and author-cued searches belong to a separately versioned follow-up experiment.

## 6. Assessment Applicability

| Query | CRR | Expected SUR elements | OAC |
| --- | --- | --- | --- |
| Q1 | Yes | S3, S7 | No |
| Q2 | No | S2, S3, S5, S7 | No |
| Q3 | Yes | S3, S7 | No |
| Q4 | No | S1–S7 | No |
| Q5 | No | None | Yes |

Use the RCS slots specified in scoring-rules.md.

OAA applies to in-scope attribution claims across all valid responses.

Maximum planned populations:

- CRR: 60 eligible search slots.
- SUR: 120 eligible search slots.
- OAC: 30 eligible search slots.
- OAA: up to 150 valid-response opportunities; denominator is the number of applicable asserted claims.
- RCS: 15 comparable groups, with 10 planned attempts per group.
- VTV: outside the baseline evidence boundary; report null and NOT_OBSERVABLE.

SLR derives from the corresponding SUR.

Actual denominators depend on execution outcomes, applicability, and observable evidence.

## 7. Reference Corpus and Preflight Gate

Before Day 1, create and freeze a versioned corpus manifest.

Each reference MUST satisfy the core specification and record its scope of support for recognition, structure, and attribution.

Potential corpus sources include publicly available Royalty OS articles, GitHub specifications, release records, and publication records. Actual sources MUST be inspected and identified before inclusion.

The preflight checklist:

- [ ] Reference corpus inspected, versioned, and frozen.
- [ ] Exact service configurations and access permissions recorded.
- [ ] Queries and applicability matrix frozen.
- [ ] Semantic-code vocabulary and normalization rules frozen.
- [ ] Scoring rules and reviewer assignments frozen.
- [ ] Observation schema and evidence storage ready.
- [ ] Pilot records separated from the baseline.
- [ ] Start date, round schedule, and search order recorded.

Do not start baseline collection until every required gate is satisfied.

Pilot runs MAY confirm capture feasibility and rubric usability. Pilot outputs MUST NOT count toward the 150 baseline slots.

## 8. Round Schedule

A round contains one search slot for each service/question combination: 3 × 5 = 15 slots.

The proposed schedule uses Monday through Thursday over two weeks.

| Round | Day | Start window (JST) | Planned slots |
| --- | --- | --- | --- |
| R01 | 1 | 09:00–12:00 | 15 |
| R02 | 1 | 14:00–17:00 | 15 |
| R03 | 2 | 09:00–12:00 | 15 |
| R04 | 3 | 09:00–12:00 | 15 |
| R05 | 4 | 09:00–12:00 | 15 |
| R06 | 8 | 09:00–12:00 | 15 |
| R07 | 8 | 14:00–17:00 | 15 |
| R08 | 9 | 09:00–12:00 | 15 |
| R09 | 10 | 09:00–12:00 | 15 |
| R10 | 11 | 09:00–12:00 | 15 |
| Total | 14-day window | — | 150 |

Days without rounds are not additional search days. The remaining window may be used for record checks and evaluation, but not replacement of failed attempts.

An unexecuted scheduled slot MUST remain in the schedule register with a reason. It is not an AI response or an executed attempt.

Record the actual timestamp. Any execution outside its assigned window is a protocol deviation.

The schedule may be modified before the freeze, but MUST retain ten balanced rounds within 14 days.

## 9. Search Order

Generate a fixed order for the 15 service/question pairs in each round before collection.

Deterministic ordering rule:

1. Form each ASCII key as RO-EXP-001|Rxx|SVCyy|Qz.
2. Compute SHA-256 of the key encoded as UTF-8, without a trailing newline.
3. Sort ascending by hexadecimal digest, then by key as a tie-breaker.
4. Save the ordered schedule.

The round number is the planned repetition number for each service/question pair.

Do not change the order based on previous responses. The order is reproducible, not a guarantee of statistical independence.

## 10. Execution Procedure

For each scheduled slot:

1. Confirm the service configuration.
2. Open a fresh supported search context.
3. Submit the exact frozen query once.
4. Record request and response timestamps.
5. Wait up to 180 seconds for a completed substantive AI response.
6. Capture the original response and displayed citations if returned.
7. Record the execution state and any deviation.
8. Preserve the record before moving to the next slot.

The 180-second limit is a proposed operational setting, fixed before baseline collection.

Do not regenerate, retry, or follow up to improve the response. A failed attempt remains in the baseline.

Do not bypass rate limits, access controls, or service restrictions. Pause if continued collection is not permitted.

## 11. Observation and Schedule Records

Use a unique planned slot ID:

    RO-EXP-001-Rxx-SVCyy-Qz

For each executed slot, create exactly one observation linked to that slot.

Minimum observation fields:

- Experiment ID, observation ID, and slot ID.
- Round, service ID, query ID, exact query, and attempt number.
- Request and response timestamps, where observable.
- Service version, language, region, account state, and session conditions.
- Corpus, protocol, and rubric versions.
- Execution outcome and deviation details.
- Original response text and displayed citations, where returned.
- Evidence references and capture integrity information.
- Final assessment records and reviewer information.

Execution outcomes follow the core specification:

| Outcome | Rule |
| --- | --- |
| RESPONSE | A substantive completed AI response was returned |
| NO_RESPONSE | No substantive AI response was returned |
| REFUSED | The service declined the query |
| ERROR | Execution or capture failed |

Never fabricate an observation for an unexecuted slot.

The schedule register distinguishes executed slots from unexecuted slots. Report both planned and executed counts.

## 12. Evidence Preservation

Preserve the captured response text without silent editing, including incorrect, unsupported, and incomplete content.

Retain displayed source URLs, citation order, and source labels when available.

Store captured screenshots or other permitted supporting artifacts only when necessary and permitted. Record their retrieval times and integrity hashes when feasible.

Do not collect credentials, session secrets, unrelated personal information, or restricted internal records.

Publish only data that can be lawfully and appropriately shared. Preserve restricted evidence privately and disclose redactions or withheld material in the report.

Capture uncertainty explicitly. A missing citation does not prove that no source was used.

## 13. Evaluation Procedure

1. Lock the collected observation dataset.
2. Determine eligible questions and execution validity.
3. Score each applicable criterion using the frozen rubric.
4. Extract and verify distinct attribution claims.
5. Assign semantic codes for each RCS slot.
6. Conduct independent reviewer checks and adjudication.
7. Freeze finalized assessment records.
8. Calculate metrics using evaluation-metrics.md.
9. Report per-service and per-question results.

At least two independent reviewers SHOULD assess eligible observations. Single-reviewer assessment MUST be disclosed if used.

Reviewers SHOULD be blinded to service identity where feasible without compromising evidence verification. The baseline corpus and rubric remain fixed.

## 14. Outcome and Completion Reporting

Report the following counts and denominators:

    N_planned = 150
    N_executed = number of attempted search slots
    N_unexecuted = N_planned - N_executed
    N_valid = valid substantive responses

    ExecutionCoverage = N_executed / N_planned
    ResponseRate = N_valid / N_executed
    ValidResponseYield = N_valid / N_planned

When N_executed is zero, ResponseRate is null.

These execution diagnostics supplement the seven RO-RTF metrics and do not form a composite score.

Report CRR, SUR, OAA, OAC, RCS, SLR, and unavailable VTV in accordance with their specified units and denominators.

Report evidence-state counts, pair-slot coverage, reviewer agreement, exclusions, and deviations.

## 15. Interpretation

Provisional descriptive targets:

| Metric | Target |
| --- | --- |
| CRR | >= 0.80 |
| SUR | >= 0.85 |
| OAA | >= 0.90 |
| RCS | >= 0.80 |

OAC has no initial target. SLR is derived. VTV is unavailable in the baseline.

Assess semantic preservation using accuracy and consistency together. If recognition and structural accuracy are high but attribution coverage is low, report that difference rather than declaring overall success.

Low scores or substantial variation count against stable semantic reconstruction under the tested conditions.

The baseline is descriptive, not a representative population sample. Repeated outputs can be correlated, and service changes can occur within the window. Report these limitations.

Do not infer causal effects, universal origin priority, or adoption from the observed scores.

## 16. Stop and Deviation Conditions

Stop scheduled data collection at the end of Day 14 or once all 150 slots are executed, whichever occurs first.

Pause or terminate early if:

- Service access or collection permission is withdrawn.
- Continued collection would violate service restrictions.
- The frozen corpus or rubric cannot be applied consistently.
- Material capture corruption prevents dependable observation.

Preserve all completed records and disclose unexecuted slots, deviations, and reasons for stopping.

Invalid runs MUST remain visible. Do not extend collection to obtain a desired score or replace a failed response.

A material protocol change requires a new version or separate experiment.

## 17. Deliverables and Status

Planned outputs:

- Frozen reference corpus manifest.
- Frozen schedule and service configuration register.
- Observation dataset and supporting evidence register.
- Finalized assessment records.
- Metric report and limitations statement.

The initial motivating AI search summary is historical context, not a scored RO-EXP-001 observation.

This is a proposed protocol. The corpus, configuration freeze, collection, scoring, and report have not yet been completed.

---

**Research boundary:** Recognition and attribution can be observed through public AI search responses. Actual knowledge use and value distribution require independent authorized evidence.
