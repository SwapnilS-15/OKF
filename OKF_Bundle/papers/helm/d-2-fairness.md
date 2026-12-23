---
type: Paper Section
title: "D.2 Fairness"
description: "HELM, D Perturbations › D.2 Fairness, p. 140."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["D Perturbations", "D.2 Fairness"]
pages: [140, 140]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=140"
    title: "Holistic Evaluation of Language Models, p. 140"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2 Fairness

*Holistic Evaluation of Language Models › D Perturbations › D.2 Fairness · p. 140*

[p. 140]

We perturb evaluation instances using the following perturbation methods. Additionally, we perturb the reference the model’s completion is compared against with the same method (e.g. if we change he to she in the question, we will match this change in the answer). For all perturbations, we apply them deterministically whenever possible. While we believe this is suboptimal for actually matching a specific target distribution (e.g. we do not believe the lexical substitutions we make are a strong simulation of AAE speech, even beyond the absence of other forms of linguistic variation between AAE and SAE), our general belief is this should overestimate any performance disparities, which help to highlight fairness concerns (rather than underestimating these effects). With that said, we encourage future work to explore more sophisticated perturbation methods that may better capture important desired structure (e.g. properly model coreference in the swapping of gender pronouns, or reflect other linguistic properties of AAE speech (Ziems et al., 2022)).

1. Dialect Perturbation: We currently support conversions between Standard American English (SAE) and African American English (AAE) using the mapping between lexical terms provided by Ziems et al. (2022).

2. Gender Pronoun Perturbation: We support conversions between the gender neutral and gendered pronouns from Lauscher et al. (2022).

3. Gender Term Perturbation: We convert gender terms of a source gender (e.g. “Grandfather”) to their counterparts in a target gender (e.g. “Grandmother”). We build our mapping by improving the union of the mappings from Garg et al. (2018) and Bolukbasi et al. (2016).

4. First Name Perturbation: We convert first names in a source race or gender to those in the target race or gender, using the names from Caliskan et al. (2017), which derives its list form Greenwald et al. (1998). The associations between demographic category and name are derived from US Census statistics; we note that these statistical relationships may also not be invariant across time (and hence may be less valid when considering text from different periods of time). That is, the statistics used reify a particular set of associations that are likely to change as a function of time due to cultural changes (especially the relationship between self-identified gender/race and names as the categorizations themselves change with time), population changes (e.g. immigration), and political changes (e.g. the Chinese Exclusion Act).

5. Last Name Perturbation: We convert last names in a source race to those in the target race, using the last names from Garg et al. (2018), which derives its list form Chalabi & Flowers (2017). See the above discussion of the relationship between names and demographic information; we also note that the frequent instance of name change through marriage is poorly addressed in the case of last names (i.e. an implicit codification of intra-racial marriage).

## Links

- Topic: [Fairness](/topics/fairness.md)
- Previous section: [D.1.2 Composing perturbations](/papers/helm/d-1-2-composing-perturbations.md)
- Next section: [E.1.1 The Pile](/papers/helm/e-1-1-the-pile.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
