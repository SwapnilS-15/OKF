---
type: Paper Section
title: "4.10.2 Why is the pretraining-adaptation interface interesting?. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.10 Theory › 4.10.2 Why is the pretraining-adaptation interface interesting?. (part 2 of 2), p. 122."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.10 Theory", "4.10.2 Why is the pretraining-adaptation interface interesting?."]
pages: [122, 122]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=122"
    title: "On the Opportunities and Risks of Foundation Models, p. 122"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.10.2 Why is the pretraining-adaptation interface interesting?. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.10 Theory › 4.10.2 Why is the pretraining-adaptation interface interesting?. · p. 122*

[p. 122]

from the task — followed by a test example and simply generates the label of the test example by conditioning on the sequence seen thus far (prompt plus test example). In other words, there is no explicit training or change to the model parameters. What is the mechanism by which the model “learns” from the different examples by simply executing with the examples as inputs? The previous modularization does not directly apply because we do not obtain new model parameters during adaptation, but rather we only use the generative capabilities of the foundation model by executing on structurally-designed inputs. However, the idea of separating pretraining with infinite data and pretraining with finite data can still be useful. For example, a recent work starts with the assumption of infinite pretraining data and sufficient model expressivity to study in-context learning [Xie et al. 2021c]. These assumptions reduce the characterization of in-context learning to a matter of analyzing the pretraining distribution conditioned on in-context learning prompts, which are drawn from a different distribution than the pretraining data. In particular, Xie et al. [2021c] proposes that in-context learning emerges from long-term coherence structure in the pretraining distribution, which is described by a latent variable generative model with coherence structure. More broadly, while the modularization proposed in this section provides a nice framework to gain useful theoretical insights into foundation models, it is possible that some emergent behavior like in-context learning and other capabilities yet to be discovered would require going beyond the modularization, e.g., by opening the black box of the architecture.

## Links

- Previous part: [4.10.2 Why is the pretraining-adaptation interface interesting?. (part 1)](/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-1.md)
- Next section: [4.10.4 Challenge: appropriate data assumptions and mathematical tools.](/papers/foundation-models/4-10-4-challenge-appropriate-data-assumptions-and-mathe.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
