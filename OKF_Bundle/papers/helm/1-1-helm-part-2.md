---
type: Paper Section
title: "1.1 HELM (part 2 of 4)"
description: "HELM, 1 Introduction › 1.1 HELM (part 2 of 4), p. 4."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.1 HELM"]
pages: [4, 4]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=4"
    title: "Holistic Evaluation of Language Models, p. 4"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 HELM (part 2 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.1 HELM · p. 4*

[p. 4]

**Targeted evaluations.** In addition to our core set of 16 scenarios, where for each scenario we measure all 7 categories of metrics, HELM has 7 targeted evaluations through 26 additional scenarios and accompanying metrics. These evaluations target linguistic understanding, world and commonsense knowledge, reasoning capabilities, memorization and copyright, disinformation generation, biases, and toxicity generation, providing a deeper dive beyond the core scenarios. This includes 21 scenarios that are either entirely new (e.g. **WikiFact**) or that have not been used in mainstream language model evaluation (e.g. **ICE**). While HELM is oriented by a holistic approach that foregrounds societal impact and is reflected in our multi-metric perspective, evaluation can also pinpoint specific phenomena to advance scientific understanding (e.g. a model’s ability to perform analogical reasoning; see Bommasani et al., 2021, §4.4). For this reason, to make our evaluation results more intelligible, we separate the core scenarios from the targeted evaluations: the core scenarios and multi-metric measurement provide an integrated lens on models, whereas the targeted evaluations isolate specific skills and risks.

**Standardization.** To build a shared understanding of existing language models, consistent with our third element of holistic evaluation, we benchmark 30 prominent language models on HELM. These models come from 12 organizations: AI21 Labs (e.g. J1-Jumbo v1 (178B)), Anthropic (Anthropic-LM v4-s3 (52B)), BigScience (e.g. BLOOM (176B)), Cohere (e.g. Cohere xlarge v20220609 (52.4B)), EleutherAI (e.g. GPT-NeoX (20B)), Google (e.g. UL2 (20B)), Meta (e.g. OPT (175B)), Microsoft/NVIDIA (e.g. TNLG v2 (530B)), OpenAI (e.g. davinci (175B)), Tsinghua University (GLM (130B)), and Yandex (YaLM (100B)). Benchmarking these models is challenging given they vary in accessibility (see Liang et al., 2022): some are open (e.g. GPT-NeoX (20B)), some are limited-access (e.g. davinci (175B)), and some are closed (e.g. Anthropic-LM v4-s3 (52B)). In some cases, very little is known about how these models were built (e.g. the training data and its size are often not known), such as text-davinci-002. What we do know is that several of these models are deployed, either in external-facing commercial APIs (e.g. the OpenAI playground) or products (e.g. GitHub Copilot). That is, several of these models are having direct social impact at present. The absence of an evaluation standard compromises the community’s ability to clearly and rigorously understand the overall landscape of language models. To demonstrate how uneven language model evaluation has been, we annotated the datasets used to evaluate more than 40 language models (i.e. all models evaluated in this work along with others like PaLM and Gopher) in Appendix F. We found major models such as T5 (11B) and Anthropic-LM v4-s3 (52B) were not evaluated on a single dataset in common in

## Links

- Previous part: [1.1 HELM (part 1)](/papers/helm/1-1-helm-part-1.md)
- Continues in: [1.1 HELM (part 3)](/papers/helm/1-1-helm-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
