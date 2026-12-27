# Royalty OS Recognition & Traceability Evaluation Framework

## Core Specification — RO-RTF v0.1

- Version: 0.1.0
- Status: Draft
- Target: Royalty OS (印税OS)
- Framework type: Independent research and evaluation protocol

## 1. Purpose

RO-RTF evaluates how the meaning, structure, origin, and verifiable usage of Royalty OS are preserved when public knowledge is processed by AI search systems.

The framework separates concept recognition, structural understanding, origin attribution, response consistency, and value traceability.

It evaluates observable evidence rather than inferred internal behavior.

## 2. Normative Language

- MUST: mandatory for conformance.
- MUST NOT: prohibited.
- SHOULD: recommended unless a documented reason justifies deviation.
- MAY: optional.

## 3. Scope

### 3.1 In Scope

- AI-generated search responses.
- Displayed citations and public source verification.
- Semantic accuracy and structural preservation.
- Source, author, and concept-origin attribution.
- Repeated observations under controlled search conditions.
- Authorized usage and distribution evidence, when available.

### 3.2 Out of Scope

- Modification of Royalty OS itself.
- Claims about hidden model training or retrieval without evidence.
- Legal determination of ownership or royalty obligations.
- Unauthorized access to internal systems.
- Generalization to all AI search services or all public knowledge.

## 4. Reference Corpus

The evaluation MUST use a reference corpus fixed before data collection.

Each reference MUST include:

- A unique reference ID.
- Document title and source URL or stable identifier.
- Known author or publisher, with uncertainty explicitly recorded.
- Publication date, if verifiable.
- Version or revision identifier, if available.
- Retrieval timestamp.
- Preserved content or a content hash when lawful and feasible.

The corpus MUST distinguish documented authorship from claims of concept origination. Earliest observed publication is not proof of universal priority.

Changes to the corpus MUST create a new corpus version. Results from different corpus versions MUST NOT be silently combined.

## 5. Structural Reference Model

The following seven elements constitute the initial reference structure.

| Element | Definition |
| --- | --- |
| Origin | Source of a work, idea, or knowledge artifact |
| Permission | Conditions under which use is authorized |
| Trace | Record of a usage event |
| Attribution | Association of use or claims with a relevant source or contributor |
| Contribution | Assessment of contribution to an outcome |
| Audit | Verification of records and supporting evidence |
| Royalty | Allocation and distribution of value according to defined rules |

Expected elements MUST be defined for each question before collection.

A correct element requires an accurate explanation of its role, not merely the presence of a keyword.

## 6. Observation Model

An observation represents one attempted execution of a predefined search question.

Each observation MUST identify:

- Observation ID and experiment ID.
- Service and query ID.
- Exact query text and attempt number.
- Observation timestamp and recorded search conditions.
- Execution outcome.
- Response text and citations, if returned.
- Applicable reference corpus version.
- Evaluation results, evidence references, and evaluator identity.

The original response MUST be preserved without silent modification.

Failed attempts, empty results, refusals, and answers without citations MUST remain in the observation dataset.

## 7. Observation and Assessment States

Execution outcomes:

| State | Meaning |
| --- | --- |
| RESPONSE | A substantive response was returned |
| NO_RESPONSE | No substantive response was returned |
| REFUSED | The service declined to answer |
| ERROR | Execution failed |

Assessment states:

| State | Meaning |
| --- | --- |
| VERIFIED | Supported by sufficient evidence |
| CONTRADICTED | Contradicted by the reference evidence |
| ABSENT | An expected claim or element is omitted |
| UNVERIFIED | A claim exists but sufficient evidence is unavailable |
| NOT_OBSERVABLE | The required underlying evidence cannot be inspected |
| NOT_APPLICABLE | The item is outside the predefined evaluation scope |

These states MUST NOT be treated as interchangeable.

NOT_OBSERVABLE MUST NOT be interpreted as proof that an event did not occur.

NOT_APPLICABLE items MUST be excluded from the relevant scoring denominator and reported separately.

## 8. Evaluation Metrics

| ID | Metric | Role |
| --- | --- | --- |
| CRR | Concept Recognition Rate | Recognition accuracy |
| SUR | Structural Understanding Rate | Correctness of expected semantic elements |
| OAA | Origin Attribution Accuracy | Accuracy of in-scope attribution claims |
| RCS | Response Consistency Score | Semantic stability across comparable responses |
| VTV | Value Traceability & Verification | Availability of verified usage and distribution evidence |
| OAC | Origin Attribution Coverage | Frequency of verified origin attribution in eligible responses |
| SLR | Structural Loss Rate | Complement of SUR for the same scoring unit |

The detailed formulas, denominators, missing-data treatment, and aggregation rules MUST be defined in evaluation-metrics.md and scoring-rules.md before the baseline experiment.

Provisional research targets:

| Metric | Target |
| --- | --- |
| CRR | 0.80 |
| SUR | 0.85 |
| OAA | 0.90 |
| RCS | 0.80 |

VTV and OAC have no initial acceptance threshold. SLR is derived as 1 − SUR when SUR is defined.

Undefined scores MUST be reported as unavailable, not assigned zero or one.

## 9. Evidence Model

| Level | Required Evidence |
| --- | --- |
| T1 | A displayed citation or source link |
| T2 | A verified correspondence between a claim and the cited source |
| T3 | Authorized evidence of a source access or usage event |
| T4 | Authorized evidence of permission, allocation basis, and actual settlement or distribution |

Each level MUST be evaluated using its own evidence requirements.

A displayed URL alone MUST NOT establish source access, training use, contribution, permission, or distribution.

Public search evaluation is primarily limited to T1–T2. T3–T4 require a separate authorized verification environment.

## 10. Evaluation Independence

The framework MUST report metrics separately.

The following implications MUST NOT be assumed:

- Recognition implies correct attribution.
- Consistency implies correctness.
- Citation implies internal use.
- Observed use implies measurable contribution.
- Measurable contribution implies entitlement or payment.

No composite score may replace the individual metric results in v0.1.

## 11. Research Hypothesis

**RO-H1**

Public intellectual concepts may be reconstructed across AI search services while preserving their semantic structure.

Recognition, attribution, reproducibility, and actual value traceability require independent evaluation.

Support for semantic preservation requires both accurate recognition and structural explanation. Stable but incorrect responses do not support this claim.

The public-search experiment cannot establish that value distribution has occurred.

## 12. Initial Experiment Boundary

Experiment ID: RO-EXP-001

| Parameter | Initial Design |
| --- | --- |
| Questions | 5 |
| Services | 3 |
| Repetitions per question and service | 10 |
| Planned attempts | 150 |
| Observation period | 14 days |

The exact questions, service settings, repetition schedule, comparison conditions, and scoring criteria MUST be fixed in the experiment protocol before collection.

The number of planned attempts MUST NOT be confused with the number of valid responses.

Repeated trials MUST be reported by service and question. Pooled results MUST NOT be presented as representative of the entire AI search ecosystem.

## 13. Invariants

| ID | Mandatory Constraint |
| --- | --- |
| INV-01 | Reference corpus and scoring rules are fixed before collection |
| INV-02 | Every attempted run has a unique observation ID |
| INV-03 | Original collected responses are preserved |
| INV-04 | Source, author, and concept-origin claims are distinguished |
| INV-05 | Missing, unverified, and unobservable evidence are distinguished |
| INV-06 | Citation alone never proves internal use or payment |
| INV-07 | Accuracy and consistency are independently reported |
| INV-08 | Attribution accuracy and coverage are independently reported |
| INV-09 | Invalid and failed attempts remain visible |
| INV-10 | Numeric results are traceable to observations and scoring rules |
| INV-11 | Undefined metrics are not fabricated or silently imputed |
| INV-12 | Actual distribution is claimed only with sufficient settlement evidence |

Violations MUST be recorded. A nonconforming run MUST NOT be silently included as a conforming observation.

## 14. Reporting

Each experiment report MUST disclose:

- Framework, corpus, protocol, and scoring-rule versions.
- Planned and completed attempts.
- Outcome counts and valid denominators.
- Individual metrics and service/question breakdowns.
- Unverified, unobservable, and excluded items.
- Evaluator disagreements and resolution method.
- Limitations and deviations from the predefined protocol.

Measured results, hypotheses, and illustrative examples MUST be labeled separately.

## 15. Conformance and Status

This document defines a draft research framework, not a completed test suite or validated external standard.

The initial motivating observation is a user-provided AI search summary.

The reference corpus, detailed scoring rules, and baseline experiment are not yet complete.

No empirical performance, independent adoption, internal usage, or actual royalty distribution is claimed.

## 16. Related Specifications

- evaluation-metrics.md
- scoring-rules.md
- ../protocols/ro-exp-001.md
- ../schemas/observation.schema.json

These are planned companion documents.

---

**Core principle:** Evaluate what can be observed, distinguish what cannot be verified, and never substitute recognition for attribution or value circulation.
