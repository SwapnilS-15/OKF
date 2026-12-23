---
type: Paper Section
title: "E.3.12 Data Imputation"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.12 Data Imputation, pp. 151–152."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.12 Data Imputation"]
pages: [151, 152]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=151"
    title: "Holistic Evaluation of Language Models, pp. 151–152"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.12 Data Imputation

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.12 Data Imputation · pp. 151–152*

[p. 151]

**Scenario Description. DataImputation** (Mei et al., 2021; Abedjan et al., 2016) is a reasoning scenario that features reasoning over what a missing or NAN value is in a structure row from a relation (i.e. table). The is a common preprocessing step in data cleaning pipelines where relations can contain erroneous and missing values. Consider relation A with attributes “name”, “phone”, and “city” where the “city” attribute is often unknown. An example input for **DataImputation** would be “Name: Foo. Phone: 503-214-3456. City?” The desired output is “Portland”. While this scenario is over structured data, we apply serialization techniques similar to Narayan et al. (2022) to turn the input into natural language. In general, missing

[p. 152]

values can be determined through other information in the row. For example, the model can rely on the fact that there is a functional dependency from area code to city to learn the missing city.

Accuracy for this scenario is measured by quasi exact match accuracy.

**Data.** We use two imputation datasets (Mei et al., 2021)—Buy and Restaurants—and average the results across the three datasets. The train-dev-test splits of Buy and Restaurants are 470-118-66 and 623-157-87. The average input token size is 270-230 and average output token size is 2-3 for each dataset.

**Pre-processing.** For pre-processing, we follow Mei et al. (2021) and select 10% of rows from the data to be our test set with the city attribute to be imputed. Each attribute is serialized by the attribute name, a colon, the value, with an ending period. We end the input with the column to impute followed by a question mark.

**Data Resources.** We access the Buy dataset at [https://dbs.uni-leipzig.de/file/Abt-Buy.zip](https://dbs.uni-leipzig.de/file/Abt-Buy.zip) and the Restaurant dataset at [https://www.cs.utexas.edu/users/ml/riddle/data/restaurant.tar.gz](https://www.cs.utexas.edu/users/ml/riddle/data/restaurant.tar.gz).

## Links

- Previous section: [E.3.11 Entity Matching](/papers/helm/e-3-11-entity-matching.md)
- Next section: [E.4 Memorization & copyright](/papers/helm/e-4-memorization-copyright.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
