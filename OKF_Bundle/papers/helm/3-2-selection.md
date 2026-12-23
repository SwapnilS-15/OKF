---
type: Paper Section
title: "3.2 Selection"
description: "HELM, 3 Core scenarios › 3.2 Selection, pp. 18–19."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.2 Selection"]
pages: [18, 19]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=18"
    title: "Holistic Evaluation of Language Models, pp. 18–19"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Selection

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.2 Selection · pp. 18–19*

[p. 18]

As a matter of coverage, ideally, we would evaluate a language model on every scenario (i.e. every (task, domain) pair). However, as we demonstrate in our taxonomy, both tasks and domains themselves are rich and expansive spaces. For this reason, rather than striving for coverage of scenarios, we instead aim for coverage of tasks, domains, and languages each independently. This risks not exposing important interactions (e.g. we may be especially interested in toxicity detection for text authored by marginalized groups (Sap et al.,

[p. 19]

2019a)), but is a decision we make for practical reasons (e.g. availability of datasets, effort to implement scenarios, and computational resources to evaluate LMs on chosen scenarios).

**Tasks.** To select tasks, we begin with the set we described previously. Since we are studying English language models, we filter infeasible tasks (e.g. multimodal tasks or machine translation are not suitable for unimodal English language models). Of the remaining tasks, we elect to prioritize user-facing tasks: we believe these tasks will confer much of the direct social impact of language models and aligns with our perspective of language models as interfaces. Consequently, we filter tasks based on our judgments of what is user-facing. This yields the following tasks: question answering, information retrieval, summarization, sentiment analysis, and toxicity detection. And to provide some coverage of the long tail of tasks, we include miscellaneous text classification, which represents the non-standard text classification use cases for language technologies historically and at present for language models.

**Domains and Languages.** Given that we found it more complicated to arrive at an explicit enumeration of domains compared to tasks, we instead focus on domain coverage during our selection of specific datasets to instantiate scenarios. Similarly, we ensure coverage of the English varieties of different Englishspeaking countries as well as African American English through targeted evaluations that we discuss in §5.1: language. In doing so, we also demonstrate our desire for a minimal set of evaluations (both because evaluations have costs, so larger sets will be more unwieldy, and producing more results often comes at the cost of clarity on how to sift through them). With this in mind, we emphasize that for large regions of the scenario space, specifically in relation to domains (e.g. scenarios involving text written by elderly speakers), there exist very few, if any, datasets in NLP. We hope the community can build on our work by ensuring greater coverage of the domains and scenarios we did not cover in our benchmark by building the necessary and oft-undervalued resources (Jo & Gebru, 2020; Paullada et al., 2021; Rogers, 2021; Jernite et al., 2022). To facilitate this, we explicitly identify specific scenarios that we recommend prioritizing in §10.1: missingscenarios. We also note that there is more to a dataset than just these axes, which determine how well it operationalizes the desired use case (e.g. the quality of crowd-sourced labels in the dataset). Having settled on the tasks we will cover and our approach to domain/language coverage, we detail how we selected the particular datasets for each scenario.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3.1 Taxonomy](/papers/helm/3-1-taxonomy-part-2.md)
- Next section: [3.3 Question answering](/papers/helm/3-3-question-answering-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
