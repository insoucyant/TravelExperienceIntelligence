# Travel Experience Intelligence — Data Dictionary

## 1. Introduction

This document defines the logical data model, data entities, attributes, relationships, and validation conventions used by the Travel Experience Intelligence (TEI) system.

The data model establishes consistent contracts between inventory processing, information extraction, knowledge graph construction, retrieval, ranking, recommendation, and evaluation components.

## 2. Data Modelling Principles

The TEI data model follows the following principles:

- Each marketplace experience has a stable and unique identifier.
- Structured attributes are represented using explicit data types.
- Missing information is distinguishable from confirmed negative information.
- Extracted information is distinguishable from original source information.
- Numerical attributes use standardized units.
- Mandatory constraints are distinguishable from flexible traveler preferences.
- Recommendation outputs are traceable to supporting information.
- Evaluation ground truth is maintained independently of model-generated predictions.

## 3. General Data Conventions

| Data Element | Convention |
|---|---|
| Identifiers | Unique, stable strings |
| Duration | Integer, expressed in minutes |
| Price | Non-negative decimal monetary amount |
| Currency | ISO 4217 currency code |
| Language | ISO 639-1 language code where available |
| Boolean values | true or false |
| Missing information | null |
| Timestamps | ISO 8601, UTC where applicable |
| Text encoding | UTF-8 |
| Enumerations | Standardized lowercase values |

A null value indicates that information is unknown or unavailable.

For collection-valued attributes, null indicates that the collection is unknown, whereas an empty collection indicates that its contents are known to be empty.

Missing values must not automatically be replaced with zero, false, or empty strings.

## 4. Marketplace Experience

### 4.1 Entity Definition

Entity name: Experience

An Experience represents an individual travel activity or marketplace listing that can be retrieved and recommended to travelers.

### 4.2 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| experience_id | string | Yes | Unique experience identifier |
| title | string | Yes | Experience title |
| description | string | Yes | Original experience description |
| destination | string | Yes | Primary destination |
| country_code | string | No | ISO 3166-1 alpha-2 country code |
| category | string | No | Primary experience category |
| themes | list[string] | No | Themes associated with the experience |
| attractions | list[string] | No | Attractions included in the experience |
| activities | list[string] | No | Activities performed during the experience |
| duration_minutes | integer | No | Advertised experience duration |
| price_amount | decimal | No | Advertised price |
| currency | string | Conditional | Currency of the advertised price |
| price_basis | enum | Conditional | Unit to which the price applies |
| languages | list[string] | No | Available experience languages |
| walking_intensity | enum | No | Approximate level of walking required |
| wheelchair_accessible | boolean | No | Confirmed wheelchair accessibility |
| group_type | enum | No | Experience group arrangement |
| max_group_size | integer | No | Maximum advertised group size |
| rating | float | No | Average customer rating on a five-point scale |
| review_count | integer | No | Number of customer reviews |
| source_type | enum | Yes | Origin of the experience data |
| source_reference | string | No | Reference to the original data source |

### 4.3 Walking Intensity

| Value | Description |
|---|---|
| low | Minimal walking requirements |
| moderate | Some sustained walking required |
| high | Extensive walking or physically demanding movement |

A null value indicates that walking intensity is unknown.

Walking intensity is an approximate experience attribute and must not be treated as a guarantee of accessibility or suitability for a particular physical condition.

### 4.4 Group Type

| Value | Description |
|---|---|
| private | Experience reserved for one booking party |
| small_group | Experience conducted in a small group |
| shared_group | Experience conducted with multiple booking parties |

### 4.5 Price Basis

| Value | Description |
|---|---|
| per_person | Price applies to one participant |
| per_group | Price applies to the entire booking group |

Prices must only be compared when the currency and pricing basis are compatible.

The initial synthetic dataset will use EUR and per-person pricing.

### 4.6 Source Type

| Value | Description |
|---|---|
| synthetic | Independently generated synthetic information |
| public | Information obtained from an appropriately licensed public source |

### 4.7 Validation Rules

- experience_id must be unique.
- title and description must not be empty.
- duration_minutes must be positive when available.
- price_amount must be non-negative when available.
- currency and price_basis must be available whenever price_amount is provided.
- rating must be between 0 and 5 when available.
- review_count must be non-negative.
- max_group_size must be positive when available.
- Enumeration values must belong to their defined domains.
- Unknown attributes must remain explicitly distinguishable from confirmed attributes.

### 4.8 Illustrative Record

The following represents experience E002 from the illustrative business scenario.

```json
{
  "experience_id": "E002",
  "title": "Ancient Rome Electric Golf Cart Tour",
  "description": "Discover historic Roman monuments, including the Colosseum and Pantheon, from the comfort of an electric golf cart. An English-speaking guide explains Roman history and architecture. The experience requires minimal walking.",
  "destination": "Rome",
  "country_code": "IT",
  "category": "sightseeing",
  "themes": ["history", "architecture"],
  "attractions": ["Colosseum", "Pantheon"],
  "activities": ["guided sightseeing", "golf cart tour"],
  "duration_minutes": 150,
  "price_amount": 90.0,
  "currency": "EUR",
  "price_basis": "per_person",
  "languages": ["en"],
  "walking_intensity": "low",
  "wheelchair_accessible": null,
  "group_type": null,
  "max_group_size": null,
  "rating": null,
  "review_count": null,
  "source_type": "synthetic",
  "source_reference": "illustrative_use_case"
}
```

## 5. Evidence

### 5.1 Entity Definition

Entity name: Evidence

Evidence represents the source information supporting an experience attribute, extracted fact, or relationship.

Evidence records enable traceability and grounded recommendation explanations.

### 5.2 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| evidence_id | string | Yes | Unique evidence identifier |
| experience_id | string | Yes | Associated experience identifier |
| attribute_name | string | Yes | Attribute or relationship being supported |
| extracted_value | JSON value | Yes | Value supported by the evidence |
| source_field | string | Yes | Original field containing the evidence |
| source_text | string | No | Supporting textual excerpt |
| source_reference | string | No | Reference to the source record |
| extraction_method | enum | Yes | Method used to obtain the value |
| model_version | string | No | Model identifier used during extraction |

### 5.3 Extraction Methods

| Value | Description |
|---|---|
| source | Value provided directly by the data source |
| rule_based | Value obtained through deterministic extraction |
| llm | Value extracted using a large language model |
| manual | Value assigned through human annotation |

### 5.4 Illustrative Record

```json
{
  "evidence_id": "EV001",
  "experience_id": "E002",
  "attribute_name": "walking_intensity",
  "extracted_value": "low",
  "source_field": "description",
  "source_text": "The experience requires minimal walking.",
  "source_reference": "illustrative_use_case",
  "extraction_method": "llm",
  "model_version": null
}
```

This example illustrates the intended structure of an LLM extraction result. It does not represent an extraction that has already been executed.

## 6. Traveler Query

### 6.1 Entity Definition

Entity name: TravelerQuery

A TravelerQuery represents the original natural language request and its structured interpretation.

### 6.2 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| query_id | string | Yes | Unique query identifier |
| raw_query | string | Yes | Original traveler query |
| destination | string | No | Requested destination |
| interests | list[string] | No | Traveler interests |
| traveler_context | string | No | Relevant contextual information |
| hard_constraints | list[Constraint] | Yes | Mandatory requirements |
| soft_preferences | list[Preference] | Yes | Desirable characteristics |
| search_context | object | No | Additional context available to the system |
| ambiguities | list[string] | Yes | Unresolved or ambiguous requirements |

### 6.3 Constraint Object

A Constraint represents a requirement that must be satisfied for an experience to qualify as a confirmed match.

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| field | string | Yes | Experience attribute being evaluated |
| operator | enum | Yes | Comparison operator |
| value | JSON value | Yes | Required value or threshold |
| unit | string | No | Applicable unit of measurement |
| source_text | string | No | Supporting excerpt from the query |
| interpretation | enum | Yes | Whether the requirement is explicit, inferred, or contextual |

Supported comparison operators:

| Operator | Meaning |
|---|---|
| eq | Equal to |
| neq | Not equal to |
| lt | Strictly less than |
| lte | Less than or equal to |
| gt | Strictly greater than |
| gte | Greater than or equal to |
| in | Attribute value belongs to an allowed collection |
| contains | Attribute collection contains the requested value |

Constraint interpretation values:

- explicit
- inferred
- contextual

Operators, values, units, and attribute names must be mutually compatible.

A price constraint must specify the relevant currency and pricing basis, either in the constraint value or through validated query context.

### 6.4 Preference Object

A Preference represents a desirable characteristic that influences ranking but does not automatically determine eligibility.

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| field | string | Yes | Relevant experience attribute |
| value | JSON value | Yes | Preferred characteristic |
| weight | float | No | Relative importance of the preference |
| source_text | string | No | Supporting excerpt from the traveler query |

Preference weights, when provided, must be non-negative.

An unspecified preference weight must not be interpreted as an explicitly stated traveler priority.

### 6.5 Illustrative Record

The following represents query Q001 from the illustrative business scenario.

```json
{
  "query_id": "Q001",
  "raw_query": "I am visiting Rome with my elderly parents. We love history and architecture, but my father cannot walk for long periods. We have less than four hours.",
  "destination": "Rome",
  "interests": ["history", "architecture"],
  "traveler_context": "Traveling with elderly parents; father has limited walking tolerance.",
  "hard_constraints": [
    {
      "field": "destination",
      "operator": "eq",
      "value": "Rome",
      "unit": null,
      "source_text": "I am visiting Rome",
      "interpretation": "explicit"
    },
    {
      "field": "duration_minutes",
      "operator": "lt",
      "value": 240,
      "unit": "minutes",
      "source_text": "We have less than four hours.",
      "interpretation": "explicit"
    },
    {
      "field": "walking_intensity",
      "operator": "eq",
      "value": "low",
      "unit": null,
      "source_text": "my father cannot walk for long periods",
      "interpretation": "inferred"
    }
  ],
  "soft_preferences": [
    {
      "field": "themes",
      "value": "history",
      "weight": null,
      "source_text": "We love history and architecture"
    },
    {
      "field": "themes",
      "value": "architecture",
      "weight": null,
      "source_text": "We love history and architecture"
    }
  ],
  "search_context": null,
  "ambiguities": [
    "The exact walking tolerance is unspecified."
  ]
}
```

The mapping of limited walking tolerance to low walking intensity is a conservative prototype assumption. It does not guarantee physical suitability.

The system must not infer additional mandatory constraints solely from the age of the travelers.

## 7. Retrieval Candidate

### 7.1 Entity Definition

Entity name: RetrievalCandidate

A RetrievalCandidate represents an experience identified by one or more retrieval methods for a particular traveler query.

### 7.2 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| query_id | string | Yes | Associated traveler query |
| experience_id | string | Yes | Retrieved experience |
| retrieval_signals | list[RetrievalSignal] | Yes | Method-specific retrieval results |
| fusion_score | float | No | Combined retrieval score |
| fusion_rank | integer | No | Rank following candidate aggregation |

### 7.3 Retrieval Signal

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| method | enum | Yes | Retrieval method |
| score | float | No | Method-specific relevance score |
| rank | integer | Yes | Rank within the retrieval method |
| evidence_ids | list[string] | Yes | Relevant supporting evidence identifiers |

Supported retrieval methods:

- tfidf
- bm25
- semantic
- graph

Raw retrieval scores generated by different methods are not assumed to be directly comparable.

A missing retrieval signal must not automatically be interpreted as a zero relevance score.

### 7.4 Illustrative Record

```json
{
  "query_id": "Q001",
  "experience_id": "E002",
  "retrieval_signals": [
    {
      "method": "bm25",
      "score": 4.81,
      "rank": 2,
      "evidence_ids": []
    },
    {
      "method": "semantic",
      "score": 0.89,
      "rank": 1,
      "evidence_ids": []
    },
    {
      "method": "graph",
      "score": 2.0,
      "rank": 1,
      "evidence_ids": ["EV001"]
    }
  ],
  "fusion_score": null,
  "fusion_rank": null
}
```

The scores in this example are hypothetical and do not represent actual experimental results.

## 8. Constraint Evaluation

A ConstraintEvaluation represents the outcome of evaluating an individual mandatory constraint against an experience.

### 8.1 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| constraint | Constraint | Yes | Evaluated requirement |
| observed_value | JSON value | No | Available experience attribute value |
| status | enum | Yes | Constraint evaluation result |
| evidence_ids | list[string] | Yes | Supporting evidence |
| reason | string | No | Explanation of the constraint outcome |

### 8.2 Constraint Status

| Status | Description |
|---|---|
| satisfied | Available information satisfies the requirement |
| violated | Available information contradicts the requirement |
| unknown | Available information is insufficient for evaluation |

An experience is confirmed eligible only when all applicable mandatory constraints are satisfied.

If any mandatory constraint is violated, the experience is ineligible.

If no mandatory constraint is violated but at least one remains unknown, eligibility remains uncertain.

## 9. Recommendation

### 9.1 Entity Definition

Entity name: Recommendation

A Recommendation represents an experience selected and ranked for a traveler query.

### 9.2 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| query_id | string | Yes | Associated traveler query |
| experience_id | string | Yes | Recommended experience |
| rank | integer | Conditional | Final rank within the confirmed recommendation list |
| ranking_score | float | No | Final ranking score |
| eligibility_status | enum | Yes | Overall constraint eligibility |
| constraint_evaluations | list[ConstraintEvaluation] | Yes | Individual constraint outcomes |
| matched_preferences | list[string] | Yes | Traveler preferences matched |
| explanation | string | No | Evidence-grounded recommendation explanation |
| evidence_ids | list[string] | Yes | Supporting evidence identifiers |
| uncertainties | list[string] | Yes | Relevant unresolved information |

### 9.3 Eligibility Status

- eligible
- ineligible
- uncertain

Only eligible experiences receive a rank in the confirmed recommendation list.

Experiences with uncertain eligibility may be presented separately, clearly identifying the unresolved requirements.

Ineligible experiences may be retained in diagnostic output but must not appear as confirmed recommendations.

Ranking scores are method-dependent relevance scores and must not be interpreted as probabilities unless explicitly calibrated.

### 9.4 Explanation Requirements

Recommendation explanations must:

- Refer to available experience information.
- Distinguish confirmed facts from inferred information.
- Identify relevant matched preferences.
- Communicate applicable uncertainties.
- Avoid unsupported claims.

## 10. Knowledge Graph Data Model

### 10.1 Node Types

| Node Type | Description | Illustrative Value |
|---|---|---|
| Experience | Individual marketplace listing | E002 |
| Destination | Geographic destination | Rome |
| Attraction | Landmark or point of interest | Colosseum |
| Theme | Subject or traveler interest | History |
| Activity | Activity associated with an experience | Guided sightseeing |
| Language | Available experience language | English |

Each graph node must have a stable node identifier and a node type.

Node identifiers should distinguish entities with identical names but different meanings or locations.

### 10.2 Relationship Types

| Relationship | Source Node | Target Node |
|---|---|---|
| LOCATED_IN | Experience | Destination |
| VISITS | Experience | Attraction |
| HAS_THEME | Experience | Theme |
| HAS_ACTIVITY | Experience | Activity |
| OFFERED_IN_LANGUAGE | Experience | Language |
| LOCATED_IN | Attraction | Destination |

### 10.3 Experience Node Properties

The following attributes will initially be stored as experience node properties rather than independent graph nodes:

- experience_id
- title
- price_amount
- currency
- price_basis
- duration_minutes
- walking_intensity
- wheelchair_accessible
- group_type

### 10.4 Relationship Properties

Where available, graph relationships may include:

- evidence_ids
- extraction_method
- source_reference
- model_version

The initial graph implementation will support direct relationships and simple multi-hop traversal.

## 11. Evaluation Ground Truth

### 11.1 Entity Definition

Entity name: RelevanceJudgment

A RelevanceJudgment represents an independently assigned assessment of the relevance and constraint eligibility of an experience for a particular traveler query.

### 11.2 Attributes

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| query_id | string | Yes | Evaluated traveler query |
| experience_id | string | Yes | Evaluated experience |
| relevance_grade | integer | Yes | Independently assessed relevance |
| constraint_eligibility | enum | Yes | Independently assessed eligibility |
| annotation_reason | string | No | Justification for the assessment |
| annotation_source | string | Yes | Source or method of annotation |

### 11.3 Relevance Grading

| Grade | Meaning |
|---:|---|
| 0 | Irrelevant |
| 1 | Marginally relevant |
| 2 | Relevant |
| 3 | Highly relevant |

Relevance and eligibility are separate dimensions.

An experience may be highly relevant to a traveler's interests while violating a mandatory constraint.

A missing relevance judgment must not automatically be interpreted as a relevance grade of zero.

### 11.4 Illustrative Ground Truth

For query Q001:

| Query ID | Experience ID | Relevance Grade | Eligibility |
|---|---|---:|---|
| Q001 | E001 | 3 | ineligible |
| Q001 | E002 | 3 | eligible |
| Q001 | E003 | 2 | ineligible |
| Q001 | E004 | 0 | eligible |
| Q001 | E005 | 3 | ineligible |

These illustrative judgments assume the conservative low-walking requirement defined in the structured query.

Eligibility indicates satisfaction of the encoded constraints, not a guarantee of individual physical suitability.

### 11.5 Evaluation Independence

Ground-truth relevance judgments must not be derived from the retrieval scores or recommendation outputs of the systems being evaluated.

Evaluation queries and relevance judgments must be maintained separately from marketplace inventory.

Development and held-out evaluation datasets should be separated when sufficient data becomes available.

## 12. Logical Entity Relationships

| Source Entity | Target Entity | Relationship |
|---|---|---|
| Experience | Evidence | One-to-many |
| TravelerQuery | RetrievalCandidate | One-to-many |
| Experience | RetrievalCandidate | One-to-many |
| TravelerQuery | Recommendation | One-to-many |
| Experience | Recommendation | One-to-many |
| Recommendation | Evidence | Many-to-many |
| TravelerQuery | RelevanceJudgment | One-to-many |
| Experience | RelevanceJudgment | One-to-many |

The combination of query_id and experience_id uniquely identifies a relevance judgment or candidate within an individual evaluation configuration.

## 13. Dataset Organization

The initial implementation will use the following logical datasets:

| Dataset | Description |
|---|---|
| experiences.jsonl | Original marketplace experience inventory |
| enriched_experiences.jsonl | Validated and enriched experience records |
| evidence.jsonl | Extracted evidence and provenance |
| queries.jsonl | Natural language traveler queries and reference intent |
| relevance_judgments.csv | Independent query-experience relevance judgments |

The original inventory and evaluation fixtures will initially be stored under data/synthetic/.

Generated and enriched datasets will be stored under data/processed/.

The original inventory must remain unchanged during enrichment.

Reference intent contained in evaluation fixtures must not be supplied to query-understanding models during end-to-end evaluation.

## 14. Data Quality Requirements

The following checks will be applied:

- Unique primary identifiers.
- Valid references between data entities.
- Required attribute completeness.
- Valid enumeration values.
- Valid numerical ranges.
- Consistent currencies and pricing units.
- Consistent duration units.
- Valid constraint operators and values.
- Traceable extracted information.
- Explicit treatment of unknown values.
- Separation of reference annotations and model-generated results.

## 15. Implementation Strategy

The logical data contracts defined in this document will initially be implemented using Python and Pydantic models.

The models will provide:

- Type validation.
- Field-level validation.
- Cross-field validation.
- Controlled enumeration values.
- JSON serialization and deserialization.
- Consistent interfaces between system components.

The data model will evolve incrementally as experimental and business requirements become clearer.
