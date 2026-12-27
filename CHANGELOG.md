# Changelog

All notable changes to the Royalty OS Recognition & Traceability Evaluation Framework (RO-RTF) will be documented in this file.

## [0.1.0] — Initial Draft

Prepared: 2026-12-27

This initial version establishes an independent, bounded research framework for evaluating the recognition, structural preservation, origin attribution, and traceability of Royalty OS in AI search systems.

It is a research specification, not a completed empirical study or royalty settlement system.

### Added

#### Core Framework

- Defined RO-RTF v0.1 as an independent evaluation protocol.
- Defined the seven reference structural elements: Origin, Permission, Trace, Attribution, Contribution, Audit, and Royalty.
- Established research hypothesis RO-H1.
- Defined 12 mandatory research invariants (INV-01 through INV-12).
- Separated observed evidence from inferred internal behavior.
- Defined a versioned reference corpus and evidence preservation requirements.

#### Evaluation Metrics

- CRR — Concept Recognition Rate.
- SUR — Structural Understanding Rate.
- OAA — Origin Attribution Accuracy.
- RCS — Response Consistency Score.
- VTV — Value Traceability & Verification.
- OAC — Origin Attribution Coverage.
- SLR — Structural Loss Rate.
- Defined eligibility, denominators, aggregation units, provisional targets, and unavailable-score handling.
- Prohibited replacing individual indicators with a composite score.

#### Scoring and Evidence

- Defined question-specific scoring applicability.
- Distinguished source, author, and concept-originator claims.
- Defined six assessment states, including UNVERIFIED and NOT_OBSERVABLE.
- Established evidence levels T1–T4.
- Defined semantic coding for repeated-response comparison.
- Established independent reviewer, adjudication, and agreement reporting rules.

#### Experiment Protocol

- Added RO-EXP-001, a proposed 14-day baseline observation study.
- Defined five Japanese queries, three candidate AI search services, and ten balanced rounds.
- Planned 150 search slots across 15 service/question groups.
- Defined preflight gates, reproducible search order, recording conditions, stop conditions, and deviation reporting.
- Separated public-search evaluation from authorized usage and settlement verification.

#### Observation Data

- Added the JSON Schema Draft 2020-12 observation format.
- Defined execution outcomes, evidence references, version metadata, reviewer records, and semantic codes.
- Distinguished BASELINE, PILOT, and SYNTHETIC_EXAMPLE records.
- Added a synthetic Q5 observation demonstrating separate source, author, and originator claims.
- Restricted public-search VTV to NOT_OBSERVABLE with a null score.

### Validation

The following local checks have been completed:

- JSON Schema Draft 2020-12 schema validation.
- 15 representative schema acceptance and rejection test cases passed.
- Synthetic observation validation against the schema passed.
- Sample-specific checks for slot identity, repetition number, question applicability, assessment ID uniqueness, evidence reference integrity, semantic slots, and timestamp order passed.
- Confirmed that the synthetic example contains no verified attribution claims or fabricated VTV score.

Local date-time and URI format checks used supplemental validators.

Schema validation confirms data structure. It does not establish factual accuracy, evidence authenticity, compliance with all invariants, or empirical research results.

### Known Limitations

- The actual reference corpus and semantic codebook are not yet frozen.
- Exact service configurations, permissions, and experiment start date are not yet fixed.
- RO-EXP-001 has not been executed.
- No empirical CRR, SUR, OAA, RCS, OAC, SLR, or VTV results have been established.
- Independent human reviewer reliability has not been measured.
- Cross-record semantic validation and repository-wide CI are not yet established.
- The protocol does not yet cover a separate authorized study of actual knowledge usage or royalty settlement.
- The synthetic example must not be included in empirical result aggregation.

### Scope Boundary

This version does not establish universal origin priority, independent third-party adoption, internal model training or retrieval use, legal royalty obligations, or actual payments.

No changes to Royalty OS itself are required by this framework.

### Release Status

Initial specification prepared. Publication, license selection, and empirical validation are separate steps.

---

**Core principle:** Recognition, structural preservation, origin attribution, response consistency, and value circulation must be evaluated independently.
