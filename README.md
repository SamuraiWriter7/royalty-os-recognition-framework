# Royalty OS Recognition & Traceability Evaluation Framework

**RO-RTF v0.1 | Draft research framework**

An independent evaluation framework for measuring how AI search systems recognize, explain, attribute, and reproduce the Royalty OS concept, and whether its use and value flows can be verified.

## 1. Purpose

Royalty OS addresses the circulation of intellectual value through permission, usage records, and distribution.

RO-RTF evaluates how accurately this concept is represented when public knowledge passes through AI search systems.

The framework separates five questions:

1. Is the concept recognized?
2. Is its intended structure understood?
3. Are its sources and origin correctly attributed?
4. Is the explanation reproducible across repeated searches?
5. Can actual use and value distribution be verified?

Recognition is not evidence of adoption, internal use, or royalty payment.

## 2. Scope and Boundaries

- Target concept: Royalty OS (印税OS).
- Evaluation unit: one AI search response to a predefined question.
- Initial services: three selected AI search services.
- Initial observation period: 14 days.
- Initial sample: 5 questions × 3 services × 10 repetitions = 150 planned responses.
- Reference corpus: versioned public articles, specifications, and publication records.
- Evaluation: predefined scoring rules, automated aggregation, and human review.

The initial study evaluates public outputs and citations. Verification of internal usage and distribution requires a separate authorized environment.

This project does not modify Royalty OS itself, determine legal ownership, or establish that any service owes compensation.

## 3. Evaluation Metrics

| Metric | Full Name | Evaluation Target | Provisional Target |
| --- | --- | --- | --- |
| CRR | Concept Recognition Rate | Correct recognition of the concept | ≥ 80% |
| SUR | Structural Understanding Rate | Correct explanation of relevant structural elements | ≥ 85% |
| OAA | Origin Attribution Accuracy | Accuracy of verifiable attribution claims | ≥ 90% |
| RCS | Response Consistency Score | Stability of semantic elements across comparable runs | ≥ 80% |
| VTV | Value Traceability & Verification | Verifiability of actual use and distribution evidence | Not set |
| OAC | Origin Attribution Coverage | Verified origin attribution among eligible responses | Not set |
| SLR | Structural Loss Rate | Missing or incorrect expected structural elements (1 − SUR) | Derived |

All metrics are reported separately. No composite score is used to declare overall success.

Consistency does not imply correctness.

Attribution accuracy does not imply attribution coverage.

A citation does not prove internal use.

Thresholds are proposed research targets, not validated benchmarks or external standards.

## 4. Reference Structure

Structural understanding is assessed against seven elements:

| Element | Role |
| --- | --- |
| Origin | Identify the source of knowledge or a work |
| Permission | Establish authorized conditions of use |
| Trace | Record usage events |
| Attribution | Identify the relevant contributor or source |
| Contribution | Evaluate contribution to an outcome |
| Audit | Verify records and supporting evidence |
| Royalty | Distribute value according to defined rules |

Expected elements must be fixed for each question before data collection.

A relevant element that is not requested by a question must not automatically count as missing.

## 5. Evidence Levels

| Level | Evidence |
| --- | --- |
| T1 | A citation or source link is displayed |
| T2 | The cited source supports the relevant claim |
| T3 | Authorized evidence verifies a source access or usage event |
| T4 | Authorized evidence verifies permission, allocation basis, and actual settlement or distribution |

These levels describe evidence, not assumptions about a service's internal behavior.

Public search observations generally evaluate T1–T2.

T3–T4 require appropriate independent evidence.

Unobservable facts are recorded as `NOT_OBSERVABLE`, not as proven absence of use.

Missing or unverified claims, inapplicable questions, and failed search attempts must also be distinguished.

## 6. Research Hypothesis

### RO-H1

Public intellectual concepts may be reconstructed by AI search systems while preserving their semantic structure.

Recognition, attribution, reproducibility, and value traceability must nevertheless be evaluated independently.

The hypothesis is testable through repeated observations.

Claims of stable reconstruction are not supported where recognition or structural accuracy is low or explanations vary substantially.

## 7. Initial Experiment — RO-EXP-001

The first experiment uses five predefined questions:

1. What is Royalty OS?
2. How does Royalty OS work in the AI era?
3. How does Royalty OS differ from conventional royalty management systems?
4. What are the core structural elements of Royalty OS?
5. Who proposed Royalty OS, and what sources support that attribution?

Exact Japanese query wording, service configuration, and evaluation criteria will be fixed in the experiment protocol before collection.

Each observation records:

- Experiment and run identifiers
- Service, question, and timestamp
- Language, region, and session conditions
- Response text and displayed source URLs
- Evaluation results and evidence references
- Missing, uncertain, or unobservable information

Failed attempts and answers without citations must be retained.

The 150 planned responses are not assumed to be 150 valid answers.

## 8. Planned Repository Structure

```text
royalty-os-recognition-framework/
├── README.md
├── specs/
│   ├── ro-rtf-v0.1.md
│   ├── evaluation-metrics.md
│   └── scoring-rules.md
├── protocols/
│   └── ro-exp-001.md
├── schemas/
│   └── observation.schema.json
├── examples/
│   └── baseline-observation.json
├── CHANGELOG.md
└── LICENSE
```

The files above describe the planned v0.1 structure.

This README does not imply that all files, experiments, or validations are complete.

## 9. Research Roadmap

| Phase | Objective |
| --- | --- |
| 0 | Freeze reference corpus and scoring rules |
| 1 | Collect and evaluate the baseline observations |
| 2 | Evaluate query wording and language dependence |
| 3 | Analyze attribution coverage and structural loss |
| 4 | Conduct periodic longitudinal observations |
| 5 | Verify actual use and distribution in an authorized environment |

Phase 5 is outside the scope of initial public-search testing.

## 10. Current Status

- Evaluation framework: draft.
- Initial motivating observation: a user-provided AI search summary of Royalty OS.
- Reference corpus: not yet frozen.
- Baseline experiment: not yet conducted.
- Numerical results: not yet established.
- Actual royalty distribution: not verified.

RO-RTF is an independent research proposal, not an external standard or a completed royalty settlement system.

## 11. License

To be specified in the repository's LICENSE file.

---

**Core principle:**

Knowledge recognition, structural preservation, origin attribution, and value circulation are separate properties and must be evaluated independently.
