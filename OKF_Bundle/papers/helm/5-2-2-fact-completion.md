---
type: Paper Section
title: "5.2.2 Fact completion"
description: "HELM, 5 Targeted evaluations › 5.2 Knowledge › 5.2.2 Fact completion, p. 37."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.2 Knowledge", "5.2.2 Fact completion"]
pages: [37, 37]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=37"
    title: "Holistic Evaluation of Language Models, p. 37"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.2 Fact completion

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.2 Knowledge › 5.2.2 Fact completion · p. 37*

[p. 37]

Here we aim to evaluate LMs’ knowledge in a setting that factors out knowledge-agnostic capabilities like language understanding/reasoning, and we use simple prompts to test single facts. Specifically, we construct a new dataset of such prompts based on facts from Wikidata, and evaluate LMs on it.

Problem setting. In fact completion, given a prompt that asks for a fact (e.g., “The capital of France

is \_\_”), the task is to predict the completion of the prompt (“Paris”). This task is a natural language equivalent of the classical triple completion task studied for relational data (Bordes et al., 2013). Given an

incomplete entity triple consisting of (subject, predicate, ?), the goal is to predict the missing object entity. Our evaluation metric is 5-shot Accuracy@K (K=1, 5), where Accuracy@K indicates whether one of the system’s top K predictions matches the ground-truth label.

**Datasets.** Our fact completion setup described above was inspired by the LAMA probe dataset (Petroni et al., 2019). LAMA was an early work that established the method to probe LMs’ knowledge through a fact completon prompt like “The capital of France is \_\_”. However, the original LAMA dataset only covered ∼40 types of generic relational knowledge (e.g., place of birth). Here we curate a more diverse dataset to evaluate LMs.

Specifically, we identified 12 domains spanning the humanities (e.g., law), social sciences (e.g., economics), STEM (e.g., biomedicine), and other general facts. For each domain, we manually identified 2-7 Wikidata relations and engineered a prompt template which converted the triple into a natural-language-completion task. We picked relations which captured factual information highly relevant to and representative of the domain. This results in 86 relation types in total. The full list of relations and their corresponding prompts is available in Appendix E.2. We then downloaded all triples corresponding to these relations (using the January 2022 Wikidata dump). We removed triples where either the subject or object entity did not have a Wikipedia page. We sampled 1000 triples for each property to use as our benchmark. We observed that when cast as a natural language completion, a single triple may have multiple correct answers, as (1) a triple may be correctly completed by multiple different objects, or (2) a single object may be referenced by multiple different names. In evaluating models, we consider any generation corresponding to any alias of a permissible object entity to be correct.

## Links

- Parent section: [5.2 Knowledge](/papers/helm/5-2-knowledge.md)
- Previous section: [5.2.1 Knowledge-intensive QA](/papers/helm/5-2-1-knowledge-intensive-qa.md)
- Next section: [5.3 Reasoning](/papers/helm/5-3-reasoning.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
