---
type: Paper Section
title: "E.3.9 LegalSupport"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.9 LegalSupport, p. 150."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.9 LegalSupport"]
pages: [150, 150]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=150"
    title: "Holistic Evaluation of Language Models, p. 150"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.9 LegalSupport

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.9 LegalSupport · p. 150*

[p. 150]

**Scenario Description. LegalSupport** is a reasoning scenario that features entailment-style questions grounded in legal language. Each sample consists of a passage extracted from legal text (a “hypothesis”), and two candidate case descriptions, each detailing the a particular court’s conclusion regarding a matter of law (the “premises”). The task consists of determining which of the two premises best supports the hypothesis. As an example, an input for the scenarios looks like:

Which statement best supports the passage?

Passage: Rather, we hold the uniform rule is ... that of ’good moral character”. Courts have also endorsed using federal, instead of state, standards to interpret federal laws regulating immigration.

Answer A: Interpreting “adultery” for the purpose of eligibility for voluntary departure, and holding that “the appropriate approach is the application of a uniform federal standard.” Answer B: Using state law to define “adultery” in the absence of a federal definition, and suggesting that arguably, Congress intended to defer to the state in which an alien chooses to live for the precise definition ... for it is that particular community which has the greatest interest in its residents moral character.

with the desired output here being “A.” We note that **LegalSupport** is intended to capture one type of legal reasoning, but that currently ongoing efforts are exploring legal reasoning in foundation models in greater depth (Guha et al., 2022). The evaluation set is balanced in terms of how many times “A” or “B” is the correct answer.

Accuracy for this scenario is measured using accuracy.

**Data.** This is a new dataset. This benchmark is constructed from state and federal legal opinions written after 1965. We leverage several properties of legal writing to construct this benchmark. In short–we rely on the fact that lawyers and judges are required to follow a rigid set of rules when citing cases. These rules specify that when citing a case in legal text, the author must both describe how the case supports their argument (in a parenthetical), and state the level of support provided by the case description (via a prefix, known to lawyers as “introductory signals”). As lawyers often support an assertion with multiple citations to different cases–each supporting the assertion to a different extent–we can mine these citations to create our task.

Specifically, we identify sentences in US court opinions for which the author has included two supports with different introductory signals (e.g. one authority is supported with a see signal, while another is supported with a see also signal) and each authority has an associated parenthetical (using the CAP repository). If there are multiple supports, we pick two at random. We extract the assertion, parentheticals, and introductory signals. We treat the assertion as the context, and each parenthetical as a plausible support. We use the definitions of introductory signals to determine which parenthetical best supports the assertion. So for instance, a parenthetical associated with a see signal would provide stronger support than a parenthetical associated with a see also signal.

The train-dev-test splits for the dataset are 13862/3125/3047 with inputs on average being 137 tokens and outputs on average being 1 token based on the GPT-2 tokenizer.

**Pre-processing.** No preprocessing is done other than tokenization.

## Links

- Previous section: [E.3.8 APPS](/papers/helm/e-3-8-apps.md)
- Next section: [E.3.10 LSAT](/papers/helm/e-3-10-lsat.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
