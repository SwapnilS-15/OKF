---
type: Paper Section
title: "10.4 Missing models"
description: "HELM, 10 What is missing › 10.4 Missing models, p. 80."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["10 What is missing", "10.4 Missing models"]
pages: [80, 80]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=80"
    title: "Holistic Evaluation of Language Models, p. 80"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10.4 Missing models

*Holistic Evaluation of Language Models › 10 What is missing › 10.4 Missing models · p. 80*

[p. 80]

For models, we highlight three categories. First, there are models that we can access that we do not evaluate, largely because they were released very close to the release of this work (e.g. Galactica (Taylor et al., 2022) was released on the same day as this work was released). Noteworthy examples, especially given our findings on instruction-tuning, are Flan-T5 (Chung et al., 2022), Tk-Instruct (Wang et al., 2022c), and BLOOMZ (Muennighoff et al., 2022). There are newer versions of commercial APIs from AI21 Labs and Cohere which we have yet to evaluate. We hope the current exclusion of these models will be merely temporary, and that we will be able to reliably evaluate models that are released openly.

Second, there are models that have been disclosed publicly but we do not have access. Notably, at present, prominent models from DeepMind and Google (e.g. Gopher (Rae et al., 2021), Chinchilla (Hoffmann et al., 2022), LaMDA (Thoppilan et al., 2022), PaLM (Chowdhery et al., 2022), and U-PaLM (Tay et al., 2022b)) fall in this category. Consistent with the recommendations of Liang et al. (2022), we believe research access to publicly benchmark and document these models is necessary, even if the broader practices for model release will differ across model providers. To this end, we recommend patterns of developer-mediated access as potential middlegrounds to ensure these models can be benchmarked transparently as a form of structured model access (Shevlane, 2022).

Third, we recognize that there exist many language models, some which potentially play consequential roles in society by underpinning high impact products and services, that are entirely undisclosed. Given the growing importance of language models, and their potential to undergird many different language technologies without this being obvious to the public, we expect new mechanisms for visibility into algorithm pipelines will be necessary (see Bommasani et al., 2022). We raise this as an important open question for the community: how do we ensure foundation models (including language models) are transparently benchmarked when we do not know they exist and no existing mechanism requires they be disclosed?

## Links

- Topic: [PaLM](/topics/palm.md)
- Parent section: [10 What is missing](/papers/helm/10-what-is-missing.md)
- Previous section: [10.3 Missing targeted evaluations](/papers/helm/10-3-missing-targeted-evaluations.md)
- Next section: [10.5 Missing adaptation](/papers/helm/10-5-missing-adaptation.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
