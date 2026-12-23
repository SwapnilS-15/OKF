---
type: Paper Section
title: "4.3.1 Methods for foundation model adaptation. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.3 Adaptation › 4.3.1 Methods for foundation model adaptation. (part 2 of 2), p. 87."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.3 Adaptation", "4.3.1 Methods for foundation model adaptation."]
pages: [87, 87]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=87"
    title: "On the Opportunities and Risks of Foundation Models, p. 87"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.1 Methods for foundation model adaptation. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.3 Adaptation › 4.3.1 Methods for foundation model adaptation. · p. 87*

[p. 87]

of a foundation model’s parameters for fine-tuning might result in ethical concerns. Moreover, most users do not have enough compute resources to exploit their full access. For example, the memory requirements of foundation models might preclude their direct fine-tuning for many organizations and institutions. Consequently, future foundation model providers would likely restrict access to the full parameters of the model and instead provide surrogate API access, as exemplified by an early foundation model, GPT-3. On one extreme, if a foundation model provider enables access only to the model output (e.g., the textual continuation of a prompt, the generated image, or a score evaluating the alignment between an image and a textual description), foundation models can be adapted using in-context learning [Brown et al. 2020]. In-context learning freezes the foundation model parameters, and steers the output of the foundation models by conditioning on a (typically natural language) prompt, which might be composed of task instructions or demonstrations. To improve the performance of in-context learning, the prompt needs to be carefully designed, either by manual search or an automated procedure [Jiang et al. 2020; Shin et al. 2020], and validated on the adaptation data. At the other extreme, if the foundation model provider grants access to gradients with respect to model parameters, full fine-tuning can be applied, where all model parameters are updated to improve performance on a downstream task. As a middle ground, we might obtain gradient access only to foundation model inputs, which are considerably lower dimensional than foundation model parameters. In this case, we could deploy lightweight adaptation techniques [Liu et al. 2021e; Li and Liang 2021; Lester et al. 2021], which freeze the model parameters and optimize a continuous prefix or prompt for each task.

## Links

- Previous part: [4.3.1 Methods for foundation model adaptation. (part 1)](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md)
- Next section: [4.3.2 Use cases for adaptation.](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
