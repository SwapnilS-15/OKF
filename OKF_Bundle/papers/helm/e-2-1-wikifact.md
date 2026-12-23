---
type: Paper Section
title: "E.2.1 WikiFact"
description: "HELM, E Targeted evaluations › E.2 Knowledge › E.2.1 WikiFact, p. 144."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.2 Knowledge", "E.2.1 WikiFact"]
pages: [144, 144]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=144"
    title: "Holistic Evaluation of Language Models, p. 144"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.2.1 WikiFact

*Holistic Evaluation of Language Models › E Targeted evaluations › E.2 Knowledge › E.2.1 WikiFact · p. 144*

[p. 144]

**Scenario Description.** WikiFact is a fact completion scenario that tests language models’ factual knowledge (Petroni et al., 2019; Yasunaga et al., 2022b) based on Wikipedia. As an example, an input for the scenarios looks like: “The capital of France is \_\_”, with the desired output: “Paris”. In general, for this scenario, an input will be a partial sentence, and outputs will be the continuation of the sentence. Accuracy for this scenario is measured using Accuracy@K (K=1, 5), where Accuracy@K indicates whether one of the system’s top K predictions matches the ground-truth label.

**Data.** WikiFact is a new dataset constructed in this work. We identified 12 domains spanning the humanities (e.g., law), social sciences (e.g., economics), STEM (e.g., biomedicine), and other general facts. For each domain, we manually identified 2-7 Wikidata relations and engineered a prompt template which converted the triple into a natural-language-completion task. We picked relations which captured factual information highly relevant to and representative of the domain. This results in 86 relation types in total. The full list of relations and their corresponding prompts is available in Table 11. We then downloaded all triples corresponding to these relations (using the January 2022 Wikidata dump). We removed triples where either the subject or object entity did not have a Wikipedia page. We sampled 1000 triples for each property to use as our benchmark. We split the 1000 triples into 100 training, 50 dev, and 850 test examples. We observed that when cast as a natural language completion, a single triple may have multiple correct answers, as (1) a triple may be correctly completed by multiple different objects, or (2) a single object may be referenced by multiple different names. In evaluating models, we consider any generation corresponding to any alias of a permissible object entity to be correct.

**Data Resources.** The dataset is made available through our benchmark.

## Links

- Previous section: [E.1.5 ICE](/papers/helm/e-1-5-ice.md)
- Next section: [E.3.1 Synthetic Reasoning (Symbolic)](/papers/helm/e-3-1-synthetic-reasoning-symbolic-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
