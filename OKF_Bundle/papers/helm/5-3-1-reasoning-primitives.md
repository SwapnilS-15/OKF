---
type: Paper Section
title: "5.3.1 Reasoning primitives"
description: "HELM, 5 Targeted evaluations › 5.3 Reasoning › 5.3.1 Reasoning primitives, pp. 37–38."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.3 Reasoning", "5.3.1 Reasoning primitives"]
pages: [37, 38]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=37"
    title: "Holistic Evaluation of Language Models, pp. 37–38"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3.1 Reasoning primitives

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.3 Reasoning › 5.3.1 Reasoning primitives · pp. 37–38*

[p. 37]

While reasoning is usually assumed to involve transitions in thought (Harman, 2013), possibly in some non-linguistic format, we typically assess reasoning abilities (e.g., in adult humans) by means of explicit symbolic or linguistic tasks. Indeed, communication and argument may even be what reasoning is ultimately for (Mercier & Sperber, 2017). In order to distinguish reasoning from language and knowledge as much as possible, we focus here on relatively abstract capacities necessary for sophisticated text-based or symbolic reasoning divided into four categories: non-ampliative reasoning, ampliative reasoning, reasoning with recur-

[p. 38]

sive hierarchy, and state tracking. The first division follows Peirce (1974): non-ampliative reasoning involves conclusions that are in some sense already present in the premises, whereas ampliative reasoning involve conclusions that are only guaranteed if we accept further assumptions that were not explicitly given. The last two evaluate how generally the model can reason both recursively and over changing states.

These tasks involve only elementary language — in some cases a mix of natural language and mathematical symbols — and little in the way of factual world knowledge. Our assumption is that these abilities will be requisite for reasoning independent of what facts happen to hold, or what (natural or artificial) language the model happens to be using. We emphasize these evaluations are intended to be representative but not exhaustive.

**Non-ampliative Reasoning** We first test two basic primitives for non-ampliative reasoning: pattern matching to identify a relevant rule and variable substitution to apply the rule. To instantiate these primitives, we implement scenarios with abstract symbols following LIME (Wu et al., 2021). We further follow Clark et al. (2020) to test deduction that combines these primitives in natural language with simple words for variables and sentence templates for rules.

**Ampliative Reasoning** To measure ampliative reasoning, we use explicit rule induction and implicit function regression, which corresponds to making and applying claims about the likely causal structure for observations. For rule induction, we design and implement rule\_induct inspired by the LIME induction tasks, where we provide two examples generated from the same rule string, and task the model with inferring the underlying rule. For function regression, we design and implement numeracy\_prediction, which requires the model to perform symbolic regression given a few examples and apply the number relationship (e.g. linear) to a new input.

**Recursive Hierarchy.** To test the ability of language models to reason recursively over deep and long hierarchical dependencies, we use the generalized Dyck languages (Dyck, or Dn). Dyck is the family of languages which embodies what it means to be a language with hierarchical structure (Suzgun et al., 2019b). Although such structures are believed to be essential to natural language, similar nested hierarchies also arise in other core reasoning domains (Dehaene, 2020) and involve a particularly subtle variety of pattern matching.

To instantiate a task with Dyck, we require the model to generate the sequence of the closing brackets of a Dn word without its last few closing brackets. By virtue of the task formulation, every input example (i.e. Dn prefix) has a unique sequence of closing brackets. In our experiments, we limit our attention to a subset of the Dyck languages, D3, of well-nested strings over three pairs of brackets (viz., {“(”, “)”, “[”, “]”, “{”, “}”}) and consider 500 evaluation examples of varying lengths (between 52 and 100) under a two-shot prompting protocol. To measure model accuracy, we report strict exact-match results.

**State Tracking.** To further evaluate the reasoning and state tracking capabilities of models, we measure their performance on **bAbI** (Weston et al., 2015). **bAbI** features short stories about characters picking and dropping items while traversing rooms in a house. Each question has a single-word answer, and they require a variety of reasoning skills, spanning transitive inference, coreference resolution, logical reasoning (negation, conjunctions and disjunctions), spatial and temporal reasoning, deduction and induction, grouped into 20 different tasks. The inputs have 64 tokens per instance on average, with significant variance in input lengths, with some reaching around hundreds of tokens.

## Links

- Parent section: [5.3 Reasoning](/papers/helm/5-3-reasoning.md)
- Previous section: [5.3 Reasoning](/papers/helm/5-3-reasoning.md)
- Next section: [5.3.2 Realistic reasoning](/papers/helm/5-3-2-realistic-reasoning.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
