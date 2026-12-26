# Travel Experience Inetlligence - Data Dictionary 

# 1. Introduction

This document defines the logical data model, data entities, attributes, relationships, and validation conventions used by the Travel Experience Intelligence (TEI) system. 

The data model extablishes consistent contracts between inventory processing, information extraction, knowledge graph cosntruction, retrieval, ranking, recommendation, and evaluation componenets.

---

# 2. Data Modelling Principles

The TEI data model follows the following principles:

* Each marketplace experience has a stable and unique identifier.
* Structured attributes are represented using explicit data types.
* Missing inforamtion is distinguishable from confirmed negative information.
* Extracted information is distinguishable original source information.
* Numerical attributes use standardized units.
* Mandatory constraints are distingushable from flexible traveler preferences.
* Recommendation outputs are traceable to supporting information.
* Evaluation ground truth is maintained independently of model-generated predcitions.

--- 

# 3. General Data Conventions

| Data Element | Convention |
|---|---|
| Identifiers | Unique, stable strings |
| Duration | Integer, expressed in minutes |
| Price | Non-negative decimal monetary amount |
| Currency | ISO 4217 currency code |
| Language | ISO 639-1 language code where available  |
| Boolean values | true or false |
| Missing Inforamtion | null |
| Timestamps | ISO 8601, UTC where applicable |
| Text encoding | UTF-8 |
| Enumerations |Standardized lower case values |

A null value indicates that information is unknown or unavailable.

For collection-valued attributes, null indicates that the collection is unknown, whereas an empty collection indicates that the contents are known to be empty.

Missing values must not automatically be replaced with zero, false or empty strings.

---

# 4. Marketplace Experience

## 4.1 Entity Definition 

Entity name: Experience

An Experience represents an individual travel activity or marketplace listing that can be retrieved and recommended to travelers. 

## 4.2 Attributes 

| Attribute | Data Type | Required | Description |
|---|---|---|---|
| experience_id | string | Yes |Unique experience identifier |
| title | string | Yes |Experience title |
| description | string | Yes | Original experience description |
| destination | string | Yes | Primary destination |
| country_code | string | No | ISO 3166-1 alpha-2 country code |
| category | string | No | Primary experience category |
| themes | list[string] | No | Themes associated with the experience |
| attractions | list[string] No | Attractions included in the experience |
| activities | list[string] | No | Activities performed during the experience |
| duration_minutes | integer | No | Advertised experience duration |
| price_amount | decimal | No | Advertised price |
| currency | string | Conditional |Currency of the advertised price |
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

## 4.3 Walking Intensity

| Value | Description
|---|---|
| low | Minimal walking requirements |
| moderate | Some sustained walking required |
| high | Extensive walking or physically demanding movement |

A null value indicates that walking intensity is unknown.

Walking intensity is an approximate experience attribute and must not be treated as a guarantee of accessibility or suitability for a particular physical condition.

## 4.4 Group Type

| Value | Description |
|---|---|
| private | Experience reserved for one booking party |
| small_group | Experience conducted in a small group |
| shared_group | Experience conducted with multiple booking parties |

## 4.5 Price Basis

| Value | Description |
|---|---|
| per_person | Price applies to one participant |
| per_group | Price applies to the entire booking group |

Prices must only be compared when the currency and pricing basis are compatible.

The initial synthetic dataset will use EUR and per-person pricing.

## 4.6 Source Type

| Value | Description |
|---|---|
| synthetic | Independently generated synthetic information |
| public | Information obtained from an appropriately licensed public source |

## 4.7 Validation Rules 

* experience_id must be unique.
* title and description must not be empty.
* duration_minutes must be positive when available.
* price_amount must be non-negative when available.
* currency and price_basis must be available whenever price_amount is provided.
* rating must be between 0 and 5 when available.
* review_count must be non-negative.
* max_group_size must be positive when available.
* Enumeration values must belong to their defined domains.
* Unknown attributes must remain explicitly distinguishable from confirmed attributes.

## 4.8 Illustrative Record

The following represents experience E002 from the illustrative business scenario.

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

