---
type: Paper
title: On the Opportunities and Risks of Foundation Models
description: Stanford's 2021 report, by over 100 authors, that coined the term "foundation model" and surveys their capabilities, applications, technology and societal impact.
tags: [paper, foundation-models, stanford, crfm, society, survey]
aliases: [Foundation Models report, Bommasani et al. 2021, foundation models paper, CRFM report]
authors: Rishi Bommasani, Drew A. Hudson, Ehsan Adeli, Russ Altman, Simran Arora, et al. (Stanford, Center for Research on Foundation Models)
year: 2021
pages_total: 214
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/1-introduction.md"
    title: "On the Opportunities and Risks of Foundation Models: 1 INTRODUCTION (p. 3)"
  - id: s2
    resource: "/papers/foundation-models/1-1-1-naming.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1.1 Naming. (pp. 6–7)"
  - id: s3
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 1 of 3) (pp. 3–4)"
  - id: s4
    resource: "/papers/foundation-models/2-1-2-impact-of-foundation-models-on-nlp-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.1.2 Impact of foundation models on NLP. (part 1 of 2) (pp. 22–24)"
  - id: s5
    resource: "/papers/foundation-models/2-2-vision-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.2 Vision (part 1 of 2) (pp. 28–29)"
  - id: s6
    resource: "/papers/foundation-models/2-3-robotics-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.3 Robotics (part 1 of 2) (pp. 34–35)"
  - id: s7
    resource: "/papers/foundation-models/2-4-reasoning-and-search.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.4 Reasoning and search (p. 40)"
  - id: s8
    resource: "/papers/foundation-models/2-5-interaction.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.5 Interaction (p. 44)"
  - id: s9
    resource: "/papers/foundation-models/2-6-philosophy-of-understanding.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.6 Philosophy of understanding (p. 48)"
  - id: s10
    resource: "/papers/foundation-models/3-1-healthcare-and-biomedicine.md"
    title: "On the Opportunities and Risks of Foundation Models: 3.1 Healthcare and biomedicine (pp. 54–55)"
  - id: s11
    resource: "/papers/foundation-models/3-2-law-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 3.2 Law (part 1 of 2) (pp. 59–60)"
  - id: s12
    resource: "/papers/foundation-models/3-3-education-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 3.3 Education (part 1 of 2) (pp. 67–68)"
  - id: s13
    resource: "/papers/foundation-models/4-5-systems.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.5 Systems (p. 97)"
  - id: s14
    resource: "/papers/foundation-models/5-4-legality.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.4 Legality (p. 146)"
  - id: s15
    resource: "/papers/foundation-models/1-4-1-overview-of-capabilities-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.4.1 Overview of capabilities. (part 1 of 2) (pp. 14–15)"
  - id: s16
    resource: "/papers/foundation-models/1-4-2-overview-of-applications.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.4.2 Overview of applications. (pp. 15–16)"
  - id: s17
    resource: "/papers/foundation-models/1-4-3-overview-of-technology-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.4.3 Overview of technology. (part 1 of 3) (pp. 16–17)"
  - id: s18
    resource: "/papers/foundation-models/1-4-4-overview-of-society-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.4.4 Overview of society. (part 1 of 2) (pp. 19–20)"
---

# On the Opportunities and Risks of Foundation Models

**Authors:** Rishi Bommasani, Drew A. Hudson and over 100 co-authors (Stanford Center for Research on Foundation Models) · **Pages:** 214 · **Source PDF:** `data/raw/Foundation_Models.pdf`

## What it is

The report names and analyses a new paradigm. A **[foundation model](/topics/foundation-model.md)** is "any model that is trained on broad data (generally using self-supervision at scale) that can be adapted (e.g., fine-tuned) to a wide range of downstream tasks". Examples are BERT, GPT-3 and CLIP ([1 Introduction](/papers/foundation-models/1-introduction.md), p. 3). The authors chose the name to stress the models' "unfinished yet important status" and their sociological impact, not just the technique ([1.1.1 Naming](/papers/foundation-models/1-1-1-naming.md), p. 6).

## Central argument

The significance of foundation models comes down to two words, **[emergence](/topics/emergent-abilities.md)** and **[homogenization](/topics/homogenization.md)**:
- *Emergence*: behaviour is "implicitly induced rather than explicitly constructed". GPT-3's in-context learning was "neither specifically trained for nor anticipated to arise".
- *Homogenization*: building ML systems consolidates around a few models. This gives huge leverage but also "single points of failure".
- Together they are "risky business". Flaws are inherited by every adapted model, and emergence makes those flaws hard to predict, so **derisking** is the central challenge ([1.1 Emergence and homogenization](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), pp. 3–6).

## Structure (the report's four parts)

1. **Capabilities** (§2): [language](/papers/foundation-models/2-1-2-impact-of-foundation-models-on-nlp-part-1.md), [vision](/papers/foundation-models/2-2-vision-part-1.md), [robotics](/papers/foundation-models/2-3-robotics-part-1.md), [reasoning and search](/papers/foundation-models/2-4-reasoning-and-search.md), [interaction](/papers/foundation-models/2-5-interaction.md), [philosophy of understanding](/papers/foundation-models/2-6-philosophy-of-understanding.md).
2. **Applications** (§3): [healthcare and biomedicine](/papers/foundation-models/3-1-healthcare-and-biomedicine.md), [law](/papers/foundation-models/3-2-law-part-1.md), [education](/papers/foundation-models/3-3-education-part-1.md).
3. **Technology** (§4): modelling, training, [adaptation](/topics/adaptation-and-fine-tuning.md), evaluation, [systems](/papers/foundation-models/4-5-systems.md), data, [security and privacy](/topics/privacy.md), [robustness](/topics/robustness.md), [AI safety and alignment](/topics/alignment.md), theory, [interpretability](/topics/explainability-and-interpretability.md).
4. **Society** (§5): [inequity and fairness](/topics/fairness.md), [misuse](/topics/misuse-and-disinformation.md), [environment](/topics/environmental-impact.md), [legality](/papers/foundation-models/5-4-legality.md), [economics](/topics/economic-impacts.md), [ethics of scale](/topics/homogenization.md).

A summary of every section is in the report's own overview: [capabilities](/papers/foundation-models/1-4-1-overview-of-capabilities-part-1.md), [applications](/papers/foundation-models/1-4-2-overview-of-applications.md), [technology](/papers/foundation-models/1-4-3-overview-of-technology-part-1.md), [society](/papers/foundation-models/1-4-4-overview-of-society-part-1.md) (pp. 14–21).

## Related
- Follow-up from the same centre: [HELM](/papers/helm/overview.md), which puts the report's call for better evaluation into practice.
- Topics: [foundation model](/topics/foundation-model.md), [self-supervised pre-training](/topics/self-supervised-pretraining.md), [in-context learning](/topics/in-context-learning.md), [transformer](/topics/transformer.md).
