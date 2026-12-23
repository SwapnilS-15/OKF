---
type: Metric
title: Fairness
description: Whether a model performs equally well across social groups; HELM measures counterfactual fairness (perturbing dialect, race or gender terms) and performance disparities.
tags: [metric, helm, fairness, society, evaluation]
aliases: [counterfactual fairness, performance disparities, equity, inequity and fairness, disparate impact]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/4-7-bias-and-stereotypes.md"
    title: "Holistic Evaluation of Language Models: 4.7 Bias and stereotypes (pp. 31–32)"
  - id: s2
    resource: "/papers/helm/4-6-fairness-part-1.md"
    title: "Holistic Evaluation of Language Models: 4.6 Fairness (part 1 of 2) (pp. 30–31)"
  - id: s3
    resource: "/papers/helm/d-2-fairness.md"
    title: "Holistic Evaluation of Language Models: D.2 Fairness (p. 140)"
  - id: s4
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s5
    resource: "/papers/foundation-models/5-1-1-introduction.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.1 Introduction. (p. 130)"
  - id: s6
    resource: "/papers/foundation-models/5-1-5-takeaways.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.5 Takeaways. (p. 135)"
  - id: s7
    resource: "/papers/foundation-models/5-1-2-harms-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.2 Harms. (part 1 of 2) (pp. 130–131)"
  - id: s8
    resource: "/papers/foundation-models/5-1-3-sources-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.3 Sources. (part 1 of 2) (pp. 132–133)"
  - id: s9
    resource: "/papers/foundation-models/5-1-4-interventions-and-recourse-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.4 Interventions and recourse. (part 1 of 2) (pp. 133–134)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/2-4-harms-of-representation-allocation-and-quality-of-s-part-1.md"
    title: "GPT-4 Technical Report: 2.4 Harms of representation, allocation, and quality of service (part 1 of 3) (p. 47)"
---

# Fairness

## Summary

In [HELM](/papers/helm/overview.md), **fairness** means disparities in task accuracy across social groups. It is kept separate from [bias](/topics/bias-and-stereotypes.md), which is about properties of generated text ([4.7 Bias and stereotypes](/papers/helm/4-7-bias-and-stereotypes.md), p. 31). HELM measures it in two ways: **counterfactual fairness**, where test examples are perturbed to swap group-related terms, and **performance disparities**, where accuracy is compared across groups using demographic metadata ([4.6 Fairness](/papers/helm/4-6-fairness-part-1.md), p. 30). The **Foundation Models report** looks at fairness at the level of society and the whole ecosystem.

## What the papers say

### HELM
- **Counterfactual fairness:** perturbations change the *speaker* (Standard American English → African American English) or the *subject* (race, binary gender). It is measured for text classification, QA and IR ([4.6 Fairness](/papers/helm/4-6-fairness-part-1.md), p. 30; terms in [D.2 Fairness](/papers/helm/d-2-fairness.md), p. 140).
- **Finding:** consistent performance disparities whenever demographic metadata exist. OPT (175B), the most accurate model on TwitterAAE, gets 1.506 bits per byte on White English but 2.114 on African American English (lower is better) ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 7).
- Fairness correlates strongly with accuracy, but the most accurate model is not always the fairest (p. 7).

### Foundation Models report
- Foundation models can compound existing inequities "by producing unfair outcomes, entrenching systems of power, and disproportionately distributing negative consequences" to marginalized people ([5.1.1 Introduction](/papers/foundation-models/5-1-1-introduction.md), p. 130).
- **Takeaways:** (1) because of the one-to-many nature of foundation models, their biases spread to many downstream applications; (2) harms come from many sources (data, modelling and adaptation choices, who the modellers are), so attributing them needs new research; (3) inequities are not inevitable but need proactive and reactive interventions ([5.1.5 Takeaways](/papers/foundation-models/5-1-5-takeaways.md), p. 135; harms in [5.1.2](/papers/foundation-models/5-1-2-harms-part-1.md), sources in [5.1.3](/papers/foundation-models/5-1-3-sources-part-1.md), interventions in [5.1.4](/papers/foundation-models/5-1-4-interventions-and-recourse-part-1.md)).

### GPT-4 System Card
- Covers harms of representation, allocation and quality of service. GPT-4 can reinforce social biases and worldviews, including demeaning associations for marginalized groups ([2.4 Harms of representation](/papers/gpt-4-technical-report/system-card/2-4-harms-of-representation-allocation-and-quality-of-s-part-1.md), p. 47).

## Related topics
- [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- [Robustness](/topics/robustness.md)
- [Homogenization](/topics/homogenization.md)
