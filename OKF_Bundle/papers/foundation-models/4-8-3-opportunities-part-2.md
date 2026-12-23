---
type: Paper Section
title: "4.8.3 Opportunities. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.3 Opportunities. (part 2 of 2), pp. 112–113."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.8 Robustness to distribution shifts", "4.8.3 Opportunities."]
pages: [112, 113]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=112"
    title: "On the Opportunities and Risks of Foundation Models, pp. 112–113"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.8.3 Opportunities. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.3 Opportunities. · pp. 112–113*

[p. 112]

**Adaptation methods.** Although foundation models provide a strong starting point, how the adaptation method uses the pretrained information can affect robustness. For instance, lightweight tuning methods for language models (e.g., adapter/prefix/prompt tuning [Houlsby et al. 2019; Li and Liang 2021; Lester et al. 2021]), which adapt the model for a new task by optimizing a small set of parameters (such as a continuous prompt) while keeping the other foundation model parameters frozen, seem to give OOD performance benefits (§4.3: adaptation). Xie et al. [2021b] explain this in a special case, where composing a learned model with a frozen foundation model

[p. 113]

can reduce the complexity of the learned model, improving generalization both ID and OOD. On vision datasets, Wortsman et al. [2021]; Kumar et al. [2022] find that freezing a foundation model and training only the head can lead to better OOD performance than fine-tuning the entire model. Kumar et al. [2022] explain this theoretically by showing that full fine-tuning can distort pretrained features even in a simple setting (two layer linear networks). However, it is still poorly understood in general why freezing parameters seems to improve OOD performance. Finally, while current adaptation methods may suffice for good ID generalization, the methods do not explicitly account for distribution shift in their design. As a first step, we can investigate how methods for distribution shifts such as domain adaptation, domain generalization, and semi-supervised learning methods interact with foundation models when used for adaptation. Progress in these directions can lead to adaptation methods that can better leverage foundation models for robustness.

## Links

- Previous part: [4.8.3 Opportunities. (part 1)](/papers/foundation-models/4-8-3-opportunities-part-1.md)
- Next section: [4.9 AI safety and alignment](/papers/foundation-models/4-9-ai-safety-and-alignment.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
