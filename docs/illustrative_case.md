# Illustrative Use Case 

# 01. Objective

This document establishes a controlled business scenario to illustrate the expected behavior of the Travel Experience Intelligence system. 

The scenario will serve as an initial reference for system architecture, data modelling, retrieval, ranking, and functional validation. 

All experiences, descriptions, prices, and attributes in this document are synthetic. 

---

# 02 Marketplace Inventory 

Consider a hypothetical travel marketplace offering the following experiences in Rome. 

| ID | Experience | Duration \(mins) | Price \(EUR) | Walking \intensity | Language |
|---|---|---|---|---|---|
| E001 | Colosseum Guided Walking Tour | 180 | 65 | High | English |
| E002 | Ancient Rome Electric Golf Cart Tour | 150 | 90 | Low |English |
| E003 | Vatican Museums and Sistine Chapel Tour | 240 | 85 | Moderate | English |
| E004 | Traditional Italian Cooking Class | 180 | 75 | Low | English |
| E005 | Rome Historical Evening Walking Tour | 120 | 45 | Moderate | English |

---

# 03. Experience Descriptions

## E001: Colosseum Guided Walking Tour

Explore ancient Roman history, gladiatorial battles, and Roman architecture with an English-speaking guide. The experience involves extensive walking and climbing stairs.

## E002: Ancient Rome Electric Golf Cart Tour

Discover historic Roman monuments, including the Colosseum and Pantheon, from the comfort of an electric golf cart. An English-speaking guide explains Roman history and architecture. The experience requires minimal walking.

## E003: Vatican Museums and Sistine Chapel Tour

Discover Renaissance art, religious history, and remarkable architecture through an English-language guided museum experience.

## E004: Traditional Italian Cooking Class

Learn to prepare authentic Italian pasta and tiramisu with a local chef in a small-group, English-language cooking workshop. Discover local culinary traditions through hands-on participation.

## E005: Rome Historical Evening Walking Tour

Explore Rome's historic streets, fountains, ancient Roman monuments, and architectural landmarks with an English-speaking guide.

# 4. Traveler Query Scenarios

## 4.1 Q001: Context and Constraint-Aware Discovery 

**Query:**

I am visiting Rome with my elderly parents. We love history and architecture, but my father cannot walk for long periods. We have less than 4 hours.

**Extracted intent:**

| Attribute | Value |
|---|---|
| Destination | Rome |
| Interests | History, Architecture |
| Traveler context | Elderly parents |
| Walking requirement | Low |
| Duration | Less than 240 minutes |

** Expected behavior:** 

* Identify E002 as the most suitable experience.
* Exclude E001 because of its high walking intensity.
* Exclude E003 because its duration does not satisfy the strict time constraint.
* Treat E004 as less relevant to the traveler's interests.
* Avoid recommending E005 as a confirmed suitable option without sufficient evidence that moderate walking is acceptable.

## 4.2 Q002: Budget-Constrained Discovery 

**Query:**

I want to explore ancient Roman history with an English-speaking guide. My budget is EUR 70 per person.

**Extracted intent:**

| Attribute | Value |
|---|---|
| Destination | Rome, inferred from the current search context |
| Interest | Ancient Roman history |
| Language | English |
| Maximum price | EUR 70 |

**Expected behavior:**

* Retrieve E001 and E005 as relevant experiences.
* Exclude experiences exceeding the specified budget.
* Rank eligible experiences according to historical relevance. 


## 4.3 Q003: Semantic Discovery 

**Query:**

I want a hands-on experience where I can learn about local Italian food and traditions.

**Extracted intent:**

| Attribute | Value |
|---|---|
| Interests | Italian food, Local traditions | 
| Experience preference | Hands-on and participatory |

**Expected behavior:** 

* Identify E004 as the most relevant experience. 
* Recognise the semantic relationship between culinary traditions, Italian food, and cooking classes. 

--- 

# 5. Expected System Capabilities 

The system should demonstrate:

1. Natural language intent understanding.
2. Entity and attribute extraction.
3. Semantic similarity.
4. Relationship-based retrieval.
5. Constraint satisfaction.
6. Relevance-based ranking.
7. Evidence-grounded explanations.
8. Explicit handling of missing or uncertain information.

# 6. Expected Output 

For each traveler query, the system should return:

* Ranked travel experiences.
* Relevance scores.
* Constraint satisfaction status.
* Recommendation explanations.
* Applicable uncertainties.

# 7. Validation Criteria

The inital system will be validated by examining whether:

* Relevant experiences are successfully retrieved.
* Mandatory traveler constraints are respected. 
* Highly relevant experiences are ranked appropriately.
* Explanations are supported by available experienced data.
* Missing information is communicated rather than fabricated. 

These scenarios constitute initial functional test cases. A larger, independently labeled dataset will be required for meaningful scientfic evaluation. 

--- 


