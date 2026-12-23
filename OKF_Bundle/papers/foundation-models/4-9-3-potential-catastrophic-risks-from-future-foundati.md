---
type: Paper Section
title: "4.9.3 Potential catastrophic risks from future foundation models."
description: "Foundation Models report, 4 TECHNOLOGY › 4.9 AI safety and alignment › 4.9.3 Potential catastrophic risks from future foundation models., pp. 116–117."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.9 AI safety and alignment", "4.9.3 Potential catastrophic risks from future foundation models."]
pages: [116, 117]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=116"
    title: "On the Opportunities and Risks of Foundation Models, pp. 116–117"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.9.3 Potential catastrophic risks from future foundation models.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.9 AI safety and alignment › 4.9.3 Potential catastrophic risks from future foundation models. · pp. 116–117*

[p. 116]

The broad and quickly-growing capabilities of current models suggest the benefit of attempting to characterize possible catastrophic risks from more advanced systems. We see at least two ways in which advanced foundation models might contribute to such outcomes.

**Catastrophic robustness failures.** §4.8: robustness discusses how models may behave in unexpected or harmful ways when confronted with new kinds of data [Amodei et al. 2016; Yudkowsky et al. 2008]. These failures may be especially consequential if foundation models are integrated into important systems that leverage foundation models’ ability to quickly adapt to many different tasks and situations. Failures could be catastrophic if they occur in warfare systems (resulting in unwanted discharge of weapons, possibly igniting a conflict), critical infrastructure (accidental destruction of critical energy or agricultural capabilities), or if they become essential to a large fraction of economic activity (whose unexpected failure could result in a sudden collapse in living standards and political instability; see also §5.5: economics). Indeed, the threat of catastrophic robustness failures is particularly pertinent for foundation models in contrast to other kinds of

[p. 117]

AI. This is because a foundation model consists of a single model that may be adapted for many different use cases, such that robustness failures derived from the statistical associations learned by the model could in principle manifest in a correlated way across several different domains. If the same foundation model is integrated into multiple critical functions, then lack of robustness in the model could lead to correlated failures that span multiple critical functions or failsafes.

**Misspecified goals.** The use of foundation models might increase the risks of optimizing misaligned yet easy-to-specify goals, often referred to as Goodhart’s Law [Kenton et al. 2021; Goodhart 1984]. A current-day example of these risks is the negative effects of some recommender systems (e.g., polarization, media addiction) which may optimize simple engagement metrics rather than a harder-to-measure combination of societal and consumer well-being [Burr et al. 2018; Milano et al. 2020]. Future institutions may leverage uninterpretable foundation models to maximize simple measures such as profit or GDP, due to these models’ ability to adapt to the many different subproblems each of these metrics is dependent on. However, at larger scales optimizing for these proxy metrics instead of a more holistic goal designed for human welfare could inadvertently lead to environmental or geopolitical harms [Gabriel 2020; Creel and Hellman 2021].

## Links

- Topic: [Alignment](/topics/alignment.md)
- Parent section: [4.9 AI safety and alignment](/papers/foundation-models/4-9-ai-safety-and-alignment.md)
- Previous section: [4.9.2 Current foundation models and AI safety.](/papers/foundation-models/4-9-2-current-foundation-models-and-ai-safety-part-2.md)
- Next section: [4.9.4 Conclusion.](/papers/foundation-models/4-9-4-conclusion.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
