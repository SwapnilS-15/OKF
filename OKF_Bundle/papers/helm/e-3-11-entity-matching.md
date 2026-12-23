---
type: Paper Section
title: "E.3.11 Entity Matching"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.11 Entity Matching, p. 151."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.11 Entity Matching"]
pages: [151, 151]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=151"
    title: "Holistic Evaluation of Language Models, p. 151"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.11 Entity Matching

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.11 Entity Matching · p. 151*

[p. 151]

**Scenario Description. EntityMatching** (Konda et al., 2016; Li et al., 2020) is a reasoning scenario that features reasoning over if two structured entities from two separate relations (i.e. tables) are the same or not. The is a common preprocessing step in data cleaning pipelines where relations are integrated across various sources and often contain near-duplicate records of the same entity(Golshan et al., 2017). Consider relation A and relation B each with attributes “name” and “age”. An example input for **EntityMatching** would be “Relation A is Name: Foo. Age: 37. Relation B is Name: Ffo. Age: 30s. Are relation A and B the same?”. The desired output is “Yes”. While this scenario is over structured data, we apply serialization techniques similar to (Narayan et al., 2022) and (Li et al., 2020) to turn the input into natural language. In general, matches will be two relations with minor textual differences (e.g., misspellings, nicknames, or format differences). Non-matches will contain more meaningful textual differences.

Accuracy for this scenario is typically measured with F1 using 1/0 outputs for yes/no. However, we use exact match accuracy to handle if the model fails to output yes/no.

**Data.** We use three of the standard Magellan (Konda et al., 2016) datasets—Beer, Abt Buy, and iTunes-Amazon (dirty)—and average the results across the three datasets. The data comes pre-blocked, meaning match candidates are already generated. The train-dev-test splits of Beer, Abt Buy, and iTunes-Amazon are 269-92-92, 5744-1917-1917, and 322-110-110. The average input token size is 515-838-1255 and output token size is 2.

**Pre-processing.** For pre-processing, we serialized each row similar to Narayan et al. (2022) and Li et al. (2020) with each attribute serialized by the attribute name, a colon, the value, with an ending period.

**Data Resources.** We access the dataset at [https://github.com/anhaidgroup/deepmatcher/blob/master/Datasets.md](https://github.com/anhaidgroup/deepmatcher/blob/master/Datasets.md).

## Links

- Previous section: [E.3.10 LSAT](/papers/helm/e-3-10-lsat.md)
- Next section: [E.3.12 Data Imputation](/papers/helm/e-3-12-data-imputation.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
