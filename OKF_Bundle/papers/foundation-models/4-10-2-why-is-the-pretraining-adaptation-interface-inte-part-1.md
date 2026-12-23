---
type: Paper Section
title: "4.10.2 Why is the pretraining-adaptation interface interesting?. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.10 Theory › 4.10.2 Why is the pretraining-adaptation interface interesting?. (part 1 of 2), p. 121."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.10 Theory", "4.10.2 Why is the pretraining-adaptation interface interesting?."]
pages: [121, 121]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=121"
    title: "On the Opportunities and Risks of Foundation Models, p. 121"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.10.2 Why is the pretraining-adaptation interface interesting?. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.10 Theory › 4.10.2 Why is the pretraining-adaptation interface interesting?. · p. 121*

[p. 121]

As shown in Figure 22, the main missing link beyond standard supervised theory is:

Under what conditions does a small population pretraining loss 𝐿pre (ˆ𝜃FM) imply a small minimal adaptation loss 𝐿★ adapt( ˆ𝜃FM) and why?

The conditions that lead to a successful interface could depend on several quantities such as the pretraining and adaptation distributions, objectives and training methods, as well as the model architecture. This question is beyond the scope of standard generalization theory, but it does narrow us down to a few important factors specific to foundation models, and captures the essence of various important open questions on foundation models as we argue below.

First, we note that this interface deals with population quantities that concern two different distributions. Hence, the conditions for a successful interface are likely to involve special properties of the distributions, for example, the diversity of the pretraining distribution and structural shifts between the pretraining and adaptation data. This makes the analysis of the interface challenging (as discussed below in §4.10.4: theory-tools) as we need to make careful modeling assumptions about how the two distributions relate to one another. However, this presents the possibility that tools and techniques developed to analyze such interfaces could be useful to understand the effect of distribution shifts and to predict when foundation models can improve robustness.

Second, the population losses and possibly the conditions of a successful interface depend on the model architecture. This raises the challenge of opening up the black-box of the neural nets. What does a small pretraining loss on a particular distribution tell us about the properties of the intermediate layers? Such analyses would also guide us in designing new adaptation methods that more carefully exploit different intermediate representations.

Third, few-shot learning or the sample efficiency of adaptation can be captured through the constraint on the complexity measure 𝐶(𝛾, ˆ𝜃FM) < 𝑐0 in the minimal adaptation loss. We need to formally characterize these complexity measures (e.g., by understanding the implicit regularization effect of the adaptation process) and further understand why a small population pretraining loss would imply a low-complexity adaptation parameters 𝛾task. A satisfactory answer to this question would likely allow us to improve the sample-efficiency of downstream adaptation.

Finally, and importantly, critical components of the interface are the choice of the pretraining and adaptation losses. We want to understand how to best combine the pretraining and adaptation objectives for successful adaptation. It is possible that the pretraining objective that best guarantees successful adaptation differs from what is explicitly minimized during the pretraining process — the interface above allows one to use any surrogate population objective on the pretraining distribution. In addition, new surrogate objectives that provably lead to good adaptation across a broad set of tasks could shed light on the fundamental aspects that make foundation models successful.

To summarize, the interface precludes the issue of generalization and allows us to formally reason about the interaction between several important quantities of the pretraining and adaptation phases that can guide practice in important ways.

4.10.3 Challenge: analysis of in-context learning and other emergent behavior.

GPT-3 [Brown et al. 2020] demonstrates the power of in-context learning, an adaptation method that does not need any parameter optimization. In the adaptation phase, the pretrained language foundation model takes in a prompt — a sequence of tokens that concatenates input-output examples

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Continues in: [4.10.2 Why is the pretraining-adaptation interface interesting?. (part 2)](/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-2.md)
- Parent section: [4.10 Theory](/papers/foundation-models/4-10-theory.md)
- Previous section: [4.10.1 Theoretical formulations and modularizations.](/papers/foundation-models/4-10-1-theoretical-formulations-and-modularizations-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
