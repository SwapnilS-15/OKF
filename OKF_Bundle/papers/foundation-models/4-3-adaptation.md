---
type: Paper Section
title: "4.3 Adaptation"
description: "Foundation Models report, 4 TECHNOLOGY › 4.3 Adaptation, p. 85."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.3 Adaptation"]
pages: [85, 85]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=85"
    title: "On the Opportunities and Risks of Foundation Models, p. 85"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3 Adaptation

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.3 Adaptation · p. 85*

[p. 85]

Authors: Xiang Lisa Li\*, Eric Mitchell\*, Sang Michael Xie, Xuechen Li, Tatsunori Hashimoto

Fig. 18. During adaptation, a foundation model is converted into an adapted model (bottom row) in order to

reflect updated information, desired behaviors, or deployment constraints.

While foundation models provide a powerful general-purpose engine for processing multi-modal information, adapting a foundation model before use is necessary for some applications. Broadly, an adaptation procedure produces an adapted model by conditioning a foundation model on additional information, either by priming the foundation model through the inclusion of new data or a prompt in its input or by updating some or all of the foundation model’s parameters to reflect the new information. For example, in text summarization, appending a prompt such as TL;DR to the input article can improve foundation model performance [Radford et al. 2019] by acting as a task specification for the foundation model. Alternatively, fine-tuning the parameters of a foundation model with an organization’s internal, domain-specific data could improve the model’s accuracy by adding information relevant to the organization’s use case. In this section, we describe existing approaches to adaptation and several factors that determine whether a particular adaptation procedure is appropriate for a particular setting. We additionally describe various use cases for foundation model adaptation, including relatively well-studied settings such as specialization of a foundation model to a particular task or domain as well as more speculative settings like test-time data removal [Bourtoule et al. 2019] and editing model behavior on particular inputs [Sinitsin et al. 2020]. We conclude by presenting a long-horizon goal for future research in foundation model adaptation.

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.3.1 Methods for foundation model adaptation.](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md)
- Subsection: [4.3.2 Use cases for adaptation.](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md)
- Subsection: [4.3.3 A long-term goal for foundation model adaptation research.](/papers/foundation-models/4-3-3-a-long-term-goal-for-foundation-model-adaptation.md)
- Previous section: [4.2.3 Paths forward.](/papers/foundation-models/4-2-3-paths-forward.md)
- Next section: [4.3.1 Methods for foundation model adaptation.](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
