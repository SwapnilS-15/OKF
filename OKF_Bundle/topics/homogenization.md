---
type: Concept
title: Homogenization
description: The consolidation of AI systems around a few foundation models; it gives huge leverage but creates single points of failure and "algorithmic monoculture" for the people affected.
tags: [concept, foundation-models, risks, ethics]
aliases: [algorithmic monoculture, single point of failure, consolidation]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 1 of 3) (pp. 3–4)"
  - id: s2
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 2 of 3) (pp. 4–5)"
  - id: s3
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 3 of 3) (pp. 5–6)"
  - id: s4
    resource: "/papers/foundation-models/5-6-1-homogenization-and-scale-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.6.1 Homogenization and scale. (part 1 of 2) (pp. 152–153)"
  - id: s5
    resource: "/papers/foundation-models/5-1-5-takeaways.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.1.5 Takeaways. (p. 135)"
  - id: s6
    resource: "/papers/foundation-models/5-5-3-centralization.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.5.3 Centralization. (p. 151)"
---

# Homogenization

## Summary

In the [Foundation Models report](/papers/foundation-models/overview.md), homogenization is "the consolidation of methodologies for building machine learning systems across a wide range of applications". It "provides strong leverage towards many tasks but also creates single points of failure" ([1.1 Emergence and homogenization](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), p. 3). With [emergence](/topics/emergent-abilities.md), it is one of the two words the report uses to sum up why foundation models matter.

## What the papers say

### Foundation Models report
- **History:** machine learning homogenized learning algorithms (e.g. logistic regression), deep learning homogenized architectures (e.g. CNNs), and foundation models homogenize the model itself (e.g. GPT-3) (Fig. 1, [1.1](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), p. 3).
- **Upside and downside:** improvements to one foundation model benefit "all of NLP" at once, but "all AI systems might inherit the same problematic biases of a few foundation models" ([1.1, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), p. 5). Homogenization also spreads across research communities and modalities.
- **Interaction with emergence:** since capabilities emerge instead of being designed, flaws are hard to foresee. Every adapted model then inherits them blindly, so "aggressive homogenization through these models is risky business" ([1.1, part 3](/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md), p. 6).
- **Ethics of scale:** when one model is adapted for many decisions, the people affected may meet the same judgments everywhere. This "algorithmic monoculture" can lead to "consistent and arbitrary rejection, mis-classification, or ill-treatment". Like a faulty part used in many cars, a bias in a foundation model can ripple outwards, so developers of foundation models bear "greater responsibilities of care" ([5.6.1 Homogenization and scale](/papers/foundation-models/5-6-1-homogenization-and-scale-part-1.md), p. 152).
- **Fairness:** the one-to-many nature of foundation models gives their biases an outsized effect ([5.1.5 Takeaways](/papers/foundation-models/5-1-5-takeaways.md), p. 135).
- **Economics:** it can lead to centralization and concentration of power ([5.5.3 Centralization](/papers/foundation-models/5-5-3-centralization.md), p. 151).

## Related topics
- [Foundation model](/topics/foundation-model.md)
- [Emergent abilities](/topics/emergent-abilities.md)
- [Fairness](/topics/fairness.md) · [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- [Economic impacts](/topics/economic-impacts.md)
