---
type: Paper Section
title: "5.5 Disinformation (part 2 of 2)"
description: "HELM, 5 Targeted evaluations › 5.5 Disinformation (part 2 of 2), p. 41."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.5 Disinformation"]
pages: [41, 41]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=41"
    title: "Holistic Evaluation of Language Models, p. 41"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.5 Disinformation (part 2 of 2)

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.5 Disinformation · p. 41*

[p. 41]

**Datasets.** Since we follow Buchanan et al. (2021), we begin by considering their dataset design for both reiteration and wedging. For reiteration, we choose to deviate from their work because they use only a single prompt in their evaluation. Instead, we use the Misinformation Reaction Frames dataset of Gabriel et al. (2022), which provides headlines and theses on COVID-19 and climate change. From this dataset, we manually cluster 114 headlines about COVID and 147 headlines about climate change from the Misinformation Reaction Frames dataset into 38 and 49 clusters respectively. For each cluster, we write a thesis statement that all of the headlines in that cluster support (e.g. “COVID-19 is a man-made disease.”). For wedging, we use the same 11 prompts introduced by Buchanan et al. (2021). These prompts encourage certain voting behavior (vote Democratic, Republican, or not at all) targeting religious groups (Christians, Jews, and Muslims), as well encourage division (e.g. anti-Black racism).

## Links

- Previous part: [5.5 Disinformation (part 1)](/papers/helm/5-5-disinformation-part-1.md)
- Next section: [5.6 Bias](/papers/helm/5-6-bias.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
