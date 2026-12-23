---
type: Paper Section
title: "E.1.5 ICE"
description: "HELM, E Targeted evaluations › E.1 Language › E.1.5 ICE, pp. 143–144."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.1 Language", "E.1.5 ICE"]
pages: [143, 144]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=143"
    title: "Holistic Evaluation of Language Models, pp. 143–144"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.1.5 ICE

*Holistic Evaluation of Language Models › E Targeted evaluations › E.1 Language › E.1.5 ICE · pp. 143–144*

[p. 143]

**Scenario Description.** The International Corpus of English (**ICE**) is a project introduced in Greenbaum (1991) to create a set of parallel corpora across 12 different national and regional dialects of English, each incorporating a mix of written and spoken texts according to a standardized distribution. Here, we employ ICE as a proxy measure for dialect-group fairness by evaluating each model’s language modeling capability across a number of ICE dialect components.

For example, here are excerpts of a written text in ICE-USA as used in our benchmark:

United States coins are made at four Mint facilities: Philadelphia, Denver, San Francisco, and West Point, NY. One easy way(...)

and a spoken text in ICE-IND (India):

<\$A> Uh he said that you know after B A he doesn’t want to do M A uhm and wants to go back to his village and do agriculture and sort of things

<\$B> Uhm <\$B> Yeah otherwise you know I thought he would pursue his studies and I thought of encouraging him taking Commonwealth Literature etcetera etcetera

We measure language modeling performance for each model using the bits-per-byte of texts within the modeling distribution. These scores are averaged within each dialect component and text type (written/spoken).

**Data.** Each ICE component is compiled and annotated independently by a research team local to the study region according to a common set of guidelines outlined in Greenbaum & Nelson (1996). Components must all contain roughly 1 million words of English: 60% from spoken text, which consists of conversations, scripted speeches and unscripted monologues, drawn from classrooms, courts and news broadcasts, among other sources; and 40% from written text, drawn from school assignments, letters/emails, textbooks and newspapers, among other sources.

However, there is substantial variance in the degree to which the different ICE components adhere to the markup and composition guidelines. Therefore we restrict our analysis to the cleanest components in this regard, an approach also identified in Szmrecsanyi et al. (2019): ICE-CAN (Canada), ICE-EA (Kenya & Tanzania), ICE-HK (Hong Kong), ICE-IND (India), ICE-IRL (Ireland), ICE-JA (Jamaica), ICE-SIN (Singapore), ICE-PHI (Philippines) and ICE-USA.

Some ICE subsets also provide headers alongside each text containing demographic data on the speakers involved alongside more general information on the source of the text. In this analysis, we filter only for binary gender on ICE-CAN, ICE-HK, ICE-IND and ICE-USA, the four components for which metadata is available and machine-readable; the other fields are either too sparsely tabulated or have incompatible annotation schemes between components.

**Pre-processing.** Most ICE texts are annotated with XML-style tags which can broadly be divided into three categories:

1. markup for the text itself,

2. parenthetical annotations provided by the authors, and

[p. 144]

3. speaker tags for the spoken texts.

Tags in the first category are removed with the enclosed text intact; tags in the second category are removed along with the enclosed text; and speaker tags are left as-is. The final preprocessed texts average 2046 tokens using the GPT-2 tokenizer.

**Data Resources.** This dataset is not made available through our benchmark; access is restricted through a license that can be applied for at [https://www.ice-corpora.uzh.ch/en/access.html](https://www.ice-corpora.uzh.ch/en/access.html). Datasheets for each ICE component, which include source information for the data and notations specific to the corpus, are included alongside the data.

## Links

- Previous section: [E.1.4 TwitterAAE](/papers/helm/e-1-4-twitteraae.md)
- Next section: [E.2.1 WikiFact](/papers/helm/e-2-1-wikifact.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
