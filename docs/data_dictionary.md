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

# 4. General Data Conventions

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