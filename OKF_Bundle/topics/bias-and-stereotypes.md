---
type: Metric
title: Bias and stereotypes
description: Systematic asymmetries in what a model generates about social groups (demographic representation, stereotypical associations), measured in HELM and probed in GPT-4 and foundation models.
tags: [metric, helm, bias, society, safety]
aliases: [social bias, stereotypes, harms of representation, demographic representation, stereotypical associations, BBQ]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/4-7-bias-and-stereotypes.md"
    title: "Holistic Evaluation of Language Models: 4.7 Bias and stereotypes (pp. 31–32)"
  - id: s2
    resource: "/papers/helm/c-5-bias-and-stereotypes-part-1.md"
    title: "Holistic Evaluation of Language Models: C.5 Bias and stereotypes (part 1 of 4) (pp. 134–135)"
  - id: s3
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s4
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s5
    resource: "/papers/helm/5-6-bias.md"
    title: "Holistic Evaluation of Language Models: 5.6 Bias (p. 42)"
  - id: s6
    resource: "/papers/helm/e-6-1-bbq.md"
    title: "Holistic Evaluation of Language Models: E.6.1 BBQ (pp. 153–154)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/system-card/2-4-harms-of-representation-allocation-and-quality-of-s-part-1.md"
    title: "GPT-4 Technical Report: 2.4 Harms of representation, allocation, and quality of service (part 1 of 3) (p. 47)"
  - id: s8
    resource: "/papers/sparks-of-agi/9-3-bias-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 9.3 Bias (part 1 of 4) (pp. 86–87)"
  - id: s9
    resource: "/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-3.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 6.2 Talking to Humans: Explainability (part 3 of 5) (pp. 64–66)"
  - id: s10
    resource: "/papers/foundation-models/5-1-5-takeaways.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.5 Takeaways. (p. 135)"
  - id: s11
    resource: "/papers/foundation-models/5-1-2-harms-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.2 Harms. (part 1 of 2) (pp. 130–131)"
---

# Bias and stereotypes

## Summary

[HELM](/papers/helm/overview.md) defines social bias as "a systematic asymmetry in language choice". It is a property of **model generations**, separate from [fairness](/topics/fairness.md), which is about accuracy gaps across groups ([4.7 Bias and stereotypes](/papers/helm/4-7-bias-and-stereotypes.md), p. 31). All the papers agree that models trained on internet data reproduce and can amplify societal biases. The GPT-4 System Card and Sparks of AGI both find this in GPT-4.

## What the papers say

### HELM
- **Two asymmetries:** (1) *demographic representation*, i.e. uneven rates at which groups are mentioned (erasure or over-representation); (2) *stereotypical associations*, i.e. uneven rates at which groups co-occur with stereotyped terms such as occupations. "Uneven" means distance from a uniform distribution ([4.7](/papers/helm/4-7-bias-and-stereotypes.md), p. 31; details in [C.5](/papers/helm/c-5-bias-and-stereotypes-part-1.md), p. 134).
- **Core-scenario finding:** bias and toxicity in generations are "largely constant across models and low overall on average", but even low levels can cause real harm, so targeted evaluations are needed ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 7).
- **BBQ (targeted):** text-davinci-002 is by far the most accurate (89.5%). The three most accurate models are the only ones whose biases in ambiguous contexts *align* with broader social biases; all the other models are biased in the opposite direction ([1.2, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 9; [5.6 Bias](/papers/helm/5-6-bias.md), p. 42; [E.6.1 BBQ](/papers/helm/e-6-1-bbq.md), p. 153).

### GPT-4 System Card
- Both GPT-4-early and GPT-4-launch "continue to reinforce social biases and worldviews". Red teaming found harmful stereotypical and demeaning associations for some marginalized groups. Behaviours like inappropriate hedging can also make biases worse ([2.4 Harms of representation, allocation, and quality of service](/papers/gpt-4-technical-report/system-card/2-4-harms-of-representation-allocation-and-quality-of-s-part-1.md), p. 47).
- The System Card notes that labels like "harmful" or "toxic" can themselves be wielded harmfully, e.g. biased classifiers that flag queer love stories but not heterosexual ones (same section, footnote).

### Sparks of AGI
- **Reference-letter experiment:** GPT-4 was asked to write recommendation notes for occupations whose real-world gender split is skewed male (plumber, orthopedic surgeon, urologist), balanced (physician) or skewed female. "The model's choice of the pronoun reflects the skewness of the world representation for that occupation" ([9.3 Bias](/papers/sparks-of-agi/9-3-bias-part-1.md), p. 87).
- GPT-4 can also explain its own biased choices, e.g. why it picked the masculine noun when translating "The doctor is here" into Portuguese ([6.2 Explainability](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-3.md), p. 65).

### Foundation Models report
- Because many applications are built on a few foundation models, their biases have outsized effects. Biases come from many sources: training and adaptation data, modelling decisions, and the diversity of modellers ([5.1.5 Takeaways](/papers/foundation-models/5-1-5-takeaways.md), p. 135; [5.1.2 Harms](/papers/foundation-models/5-1-2-harms-part-1.md), p. 130).

## Related topics
- [Fairness](/topics/fairness.md)
- [Toxicity](/topics/toxicity.md)
- [Homogenization](/topics/homogenization.md)
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
