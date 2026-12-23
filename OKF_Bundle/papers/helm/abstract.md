---
type: Paper Section
title: "Abstract"
description: "HELM, Abstract, pp. 1–2."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["Abstract"]
pages: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=1"
    title: "Holistic Evaluation of Language Models, pp. 1–2"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# Abstract

*Holistic Evaluation of Language Models › Abstract · pp. 1–2*

[p. 1]

Language models (LMs) are becoming the foundation for almost all major language technologies, but their capabilities, limitations, and risks are not well understood. We present Holistic Evaluation of Language Models (HELM) to improve the transparency of language models. First, we taxonomize the vast space of potential scenarios (i.e. use cases) and metrics (i.e. desiderata) that are of interest for LMs. Then we select a broad subset based on coverage and feasibility, noting what’s missing or underrepresented (e.g. question answering for neglected English dialects, metrics for trustworthiness). Second, we adopt a multi-metric approach: We measure 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, and efficiency) for each of 16 core scenarios to the extent possible (87.5% of the time), ensuring that metrics beyond accuracy don’t fall to the wayside, and that trade-offs across models and metrics are clearly exposed. We also perform 7 targeted evaluations, based on 26 targeted scenarios, to more deeply analyze specific aspects (e.g. knowledge, reasoning, memorization/copyright, disinformation). Third, we conduct a large-scale evaluation of 30 prominent language models (spanning open, limited-access, and closed models) on all 42 scenarios, including 21 scenarios that were not previously used in mainstream LM evaluation. Prior to HELM, models on average were evaluated on just 17.9% of the core HELM scenarios, with some prominent models not sharing a single scenario in common. We improve this to 96.0%: now all 30 models have been densely benchmarked on a set of core scenarios and metrics under standardized conditions. Our evaluation surfaces 25 top-level findings concerning the interplay between different scenarios, metrics, and models. For full transparency, we release all raw model prompts and completions publicly for further analysis, as well as a general modular toolkit for easily adding new scenarios, models, metrics, and prompting strategies. We intend for HELM to be a living benchmark for the community, continuously updated with new scenarios, metrics, and models.

† indicates lead authors and ‡ indicates major contributors. Full author contributions in Appendix A.

[https://crfm.stanford.edu/helm/v0.1.0](https://crfm.stanford.edu/helm/v0.1.0) [https://github.com/stanford-crfm/helm](https://github.com/stanford-crfm/helm)

[p. 2]

Figure 1: Language model. A language model takes text (a prompt) and generates text (a completion) probabilistically. Despite their simple interface, language models can be adapted to a wide range of language tasks from question answering to summarization.

## Links

- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Topic: [Foundation model](/topics/foundation-model.md)
- Topic: [Large language model (LLM)](/topics/large-language-model.md)
- Next section: [1 Introduction](/papers/helm/1-introduction.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
