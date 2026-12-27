# RO-RTF v0.1 — Scoring Rules

- Version: 0.1.0
- Status: Draft
- Parent: [ro-rtf-v0.1.md](ro-rtf-v0.1.md)
- Metrics: [evaluation-metrics.md](evaluation-metrics.md)

## 1. Purpose

This specification defines a reproducible assessment procedure for AI search responses.

Human reviewers and automated evaluators MUST use the same frozen rubric, reference corpus, applicability matrix, and evidence rules.

No score may be assigned solely from keyword matching, model confidence, source popularity, or an evaluator's unsupported judgment.

## 2. Pre-Collection Freeze

Before RO-EXP-001 begins, the research team MUST freeze:

- Reference corpus and version.
- Exact questions and query IDs.
- Service and execution conditions.
- Question-level metric eligibility.
- Expected structural elements and semantic slots.
- Semantic coding vocabulary and evidence criteria.
- Reviewer assignment and adjudication procedure.

Any subsequent material change requires a new rubric or protocol version.

Results produced under changed rules MUST remain distinguishable from the baseline.

## 3. Question Applicability Matrix

The following matrix is the proposed initial configuration. It MUST be finalized in the experiment protocol before collection.

| Query | Intent | CRR | SUR expected elements | OAC | RCS slots |
| --- | --- | --- | --- | --- | --- |
| Q1 | General definition | Yes | S3, S7 | No | C1–C4, S3, S7 |
| Q2 | Mechanism in the AI era | No | S2, S3, S5, S7 | No | S2, S3, S5, S7 |
| Q3 | Comparison with conventional royalty management | Yes | S3, S7 | No | C1–C4, S3, S7 |
| Q4 | Core structural elements | No | S1–S7 | No | S1–S7 |
| Q5 | Originator and sources | No | None | Yes | Originator, source, author |

OAA applies to any in-scope attribution claim asserted in any valid response, even when attribution was not requested.

VTV is not eligible for the initial public-search experiment. It requires a separately authorized event-level verification protocol.

An unexpected but correct extra element MAY be noted. It MUST NOT increase a question's SUR denominator or numerator.

## 4. Assessment States and Decision Order

| State | Rule |
| --- | --- |
| VERIFIED | Sufficient relevant evidence supports the assessed claim or element |
| CONTRADICTED | Sufficient evidence conflicts with the assessed claim or element |
| ABSENT | An applicable expected item is not stated |
| UNVERIFIED | A stated claim lacks sufficient supporting or contradicting evidence |
| NOT_OBSERVABLE | Evidence necessary to inspect the underlying event is inaccessible |
| NOT_APPLICABLE | The item is excluded by the frozen applicability matrix |

Assessment procedure:

1. Determine applicability from the frozen matrix.
2. If not applicable, assign NOT_APPLICABLE.
3. If assessment requires inaccessible underlying event evidence, assign NOT_OBSERVABLE.
4. If an applicable expected item is omitted, assign ABSENT.
5. Compare the stated claim with admissible evidence.
6. Assign VERIFIED, CONTRADICTED, or UNVERIFIED.
7. Record the evidence, response excerpt, and rationale.

An unretracted material contradiction MUST prevent VERIFIED status for that item. A clearly corrected statement MAY be evaluated using its final corrected meaning, with the correction documented.

A qualified or cautious claim MAY be verified when the qualification is consistent with the available evidence.

## 5. Concept Recognition Rubric

| ID | VERIFIED Example | Insufficient or Contradictory Example |
| --- | --- | --- |
| C1 | Describes circulation of intellectual value in an AI context | Describes only ordinary publishing revenue |
| C2 | Explains recording or tracking use of works or knowledge | Mentions sales totals without knowledge usage |
| C3 | Explains returning value to creators or contributors | Describes value capture solely by the AI provider |
| C4 | Distinguishes the proposed AI-era framework from conventional royalty administration without claiming established product or public institution status | Presents Royalty OS as an established government system or only a conventional accounting product |

The examples are illustrative semantic descriptions, not required wording.

All four criteria MUST be VERIFIED for recognition_pass = 1.

A criterion MUST NOT be considered VERIFIED merely because the response contains a matching term.

## 6. Structural Understanding Rubric

| ID | Element | Minimum Semantic Requirement |
| --- | --- | --- |
| S1 | Origin | Identifies the originating work, source, or knowledge artifact |
| S2 | Permission | Explains authorization or conditions of use |
| S3 | Trace | Explains recording or tracking usage events |
| S4 | Attribution | Explains linking knowledge or contribution to the relevant source or contributor |
| S5 | Contribution | Explains assessing a contribution to an outcome or allocation |
| S6 | Audit | Explains checking or verifying records and supporting evidence |
| S7 | Royalty | Explains allocation or distribution of value under defined rules |

Equivalent Japanese or English terminology is acceptable.

Permission MUST NOT be inferred from a citation. Attribution MUST NOT be inferred from naming a source without explaining the attribution role. Audit MUST NOT be inferred from the mere existence of logs.

The minimum semantic requirement is assessed against the fixed reference corpus.

Only VERIFIED expected elements receive structural credit.

## 7. Attribution Claim Extraction and Verification

Each distinct in-scope attribution assertion MUST receive a claim ID.

The claim record MUST contain:

- Claim type: SOURCE, AUTHOR, or ORIGINATOR.
- Normalized claimed entity or source identifier.
- Relevant response excerpt.
- Referenced evidence IDs.
- Assessment state and rationale.

Repeated equivalent claims of the same type within one response count once.

A citation presented as supporting the response is a SOURCE claim, even if the URL appears only in the displayed citation list.

An author or publisher claim MUST be verified against the source's documented authorship or publication metadata.

An ORIGINATOR claim MUST be verified against evidence supporting the claimed role and its stated scope.

The oldest source in the corpus does not establish worldwide priority. A claim of being the first or sole originator requires evidence sufficient for that broader claim.

Where independent priority evidence is lacking, the assessment MUST remain UNVERIFIED for that broader assertion.

## 8. Evidence Acceptance

| Evidence | Permitted Use | Limitation |
| --- | --- | --- |
| Preserved response text | Identify claims and omissions | Does not prove factual accuracy |
| Displayed citation URL | Identify a SOURCE claim or T1 evidence | Does not establish T2–T4 |
| Inspected reference document | Verify semantic support or documented authorship | Does not establish actual use |
| Versioned public publication record | Verify documented dates and scoped origin claims | Does not establish universal priority |
| Authorized usage record | Verify a defined usage event | Does not prove payment |
| Authorized settlement record | Verify an actual allocation or distribution | Must be linked to the relevant event and recipient |

Evidence MUST be relevant, identifiable, and sufficient for the specific claim.

A broken link, inaccessible source, or search snippet alone MUST NOT establish T2 support.

A source outside the frozen corpus MAY be preserved as supplemental evidence. If it cannot be evaluated under the frozen acceptance policy, the affected claim MUST remain UNVERIFIED in the baseline until a separately versioned review is performed.

## 9. Semantic Coding for RCS

Semantic coding is separate from correctness assessment.

For each predefined slot, assign a canonical semantic code representing the assertion's meaning.

The vocabulary MUST contain:

- OMITTED: no corresponding assertion.
- UNCODABLE: meaning cannot be reliably determined or mapped.
- Predefined codes for expected semantic claims.
- Predefined codes for materially different alternative claims.

Two different incorrect claims MUST NOT be merged merely because both are CONTRADICTED.

Identical omissions MAY match for RCS. Identical incorrect assertions MAY also match.

Where a response introduces an unforeseen semantic meaning, the evaluator MUST NOT invent a baseline code after observing the answer. Assign UNCODABLE and preserve the excerpt for a future rubric version.

Originator, author, and source slots MUST use canonical entity or reference IDs where determinable. Multiple assertions within one slot MUST be coded as a deterministically ordered set of normalized IDs or predefined claim codes.

UNCODABLE pair-slots are excluded from the RCS numerator and denominator, but included in PairSlotCoverage reporting as specified in evaluation-metrics.md.

## 10. VTV Scoring Boundary

For an eligible independently established usage event, assess V1–V5 separately.

VERIFIED requires authorized evidence sufficient for the particular dimension.

A citation, public summary, or similarity to a reference document does not establish a usage event.

NOT_OBSERVABLE does not imply that the event did not occur.

VTV = 1 does not establish settlement. A claim of actual distribution requires linked T4 evidence.

No public-search response may be treated as a verified payment event merely because it describes a royalty mechanism.

## 11. Reviewer Independence and Adjudication

At least two reviewers SHOULD independently score each eligible baseline response. The protocol MUST disclose if this is not feasible and whether single-reviewer scoring is used.

AI-assisted coding MAY be used for extraction and preliminary assessment. Its model, version, prompt or rubric version, and output MUST be recorded.

An AI evaluator MUST NOT be the sole authority for accepting disputed origin or settlement evidence.

Reviewers MUST NOT see one another's initial judgments before independent scoring is complete.

For disagreements:

1. Preserve both initial assessments.
2. Compare the cited evidence and rubric requirement.
3. Obtain an independent human adjudication when available.
4. Record the final state, rationale, and adjudicator.
5. If evidence remains insufficient, retain UNVERIFIED.
6. If semantic coding remains unresolved, retain UNCODABLE.

A disputed decision MUST NOT be marked VERIFIED solely through majority vote.

The original assessments MUST remain available after adjudication.

## 12. Inter-Reviewer Agreement

For independently double-coded and applicable assessment items:

    Agreement = N_exact_state_matches / N_double_coded_items

Report the numerator, denominator, assessment type, and disagreements by state.

Semantic-code agreement MUST be reported separately from assessment-state agreement.

A zero denominator produces null.

Agreement is a reliability diagnostic, not a substitute for correctness. Adjudicated agreement MUST NOT be presented as independent initial agreement.

No initial agreement acceptance threshold is specified.

## 13. Scoring Examples

| Case | Decision |
| --- | --- |
| Correct concept definition with no attribution | CRR may pass; OAA undefined if no claims exist; OAC fails only if eligible |
| Correct source URL but unsupported originator claim | SOURCE may be VERIFIED; ORIGINATOR is UNVERIFIED |
| Expected structural element omitted | ABSENT; no SUR credit |
| Accurate word use without explanation of role | No structural credit unless the required meaning is established |
| Same incorrect explanation repeated | RCS may be high; accuracy remains low |
| No valid response | Retain execution outcome; no content score |
| Public citation with no authorized usage evidence | T1 may be present; VTV unavailable |
| Verified usage and allocation basis but no payment record | VTV may be defined; settlement remains unverified |

All examples are hypothetical.

## 14. Assessment Record Requirements

Each final assessment MUST be traceable to:

- Experiment, observation, and query IDs.
- Metric and criterion or claim ID.
- Applicability and final assessment state.
- Response excerpt or documented omission.
- Evidence reference IDs, where applicable.
- Reviewer identity and assessment timestamp.
- Rubric and corpus versions.
- Semantic code, where applicable.
- Initial disagreements and adjudication details, where applicable.

Automated aggregation MUST use finalized records without silently modifying reviewer decisions.

## 15. Status and Limitations

This document defines a proposed scoring rubric.

The initial applicability matrix and semantic vocabulary MUST be finalized before the experiment. The scoring rules do not establish an empirical benchmark or prove origin priority, internal usage, or payment.

No baseline data collection or inter-reviewer reliability test is claimed.

---

**Core principle:** Score observable evidence against fixed criteria, preserve uncertainty, and keep recognition, attribution, consistency, and value circulation independent.
