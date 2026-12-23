---
type: Paper Section
title: "4.5.3 Execution and programming models."
description: "Foundation Models report, 4 TECHNOLOGY › 4.5 Systems › 4.5.3 Execution and programming models., pp. 99–100."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.5 Systems", "4.5.3 Execution and programming models."]
pages: [99, 100]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=99"
    title: "On the Opportunities and Risks of Foundation Models, pp. 99–100"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.5.3 Execution and programming models.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.5 Systems › 4.5.3 Execution and programming models. · pp. 99–100*

[p. 99]

The unique multi-task nature of foundation models provides an opportunity to amortize training and inference costs over many applications. In particular, paradigms such as adaptation mean more sharing across model instances [Raffel 2021]. For example, two models prefix-tuned [Li and Liang 2021] from the same pretrained model can share the same model “stem,” reducing the storage footprint (the shared stem only needs to be stored once), while also making it possible for execution to be shared and batched across the prefix-tuned models [Shen et al. 2019; Narayanan et al. 2018]. Consequently, the specific adaptation mechanism used informs system optimization (§4.3: adaptation).

It is an open question as to what programming interface should be used to specify that various adapted models are derived from the same pretrained model (e.g., models 𝑌 and 𝑍 are derived from the same pretrained model 𝑋), or that various components of two models share parameters (e.g., two models 𝐴 and 𝐵 share the same stem up to layer 𝑖). Ludwig [Molino et al. 2019] and PyTorch’s Module offer easy ways to compose functionality within a model, but no system today supports cross-model dependencies. Giving users the opportunity to provide annotations will allow training and inference systems to optimize and orchestrate computation more efficiently; without such annotations, systems will not have visibility into what computation and parameters can be shared across model instances. A model’s “adaptation history” (what models is this particular model adapted from) can also be used for debugging: an adapted model’s errors on particular types of inputs could originate from the pretrained model, pointing to issues in the pretraining process versus adaptation process. Frameworks like PyTorch, as well as software libraries for

[p. 100]

training foundation models such as HuggingFace Transformers [Wolf et al. 2020], do not allow for fine-grained lineage information across entire model instances to be specified.

Building and maintaining a cluster of thousands of accelerators also requires tremendous effort. New training paradigms like Learning@Home [Ryabinin and Gusev 2020; Diskin et al. 2021] explore leveraging volunteer compute over the internet to train foundation models collaboratively. Such fundamentally new execution models can decrease the cost of training for any one entity, but require collaboration across a number of different areas like security (to ensure that a malicious volunteer cannot significantly alter the training process), distributed systems (to deal with fault tolerance issues as volunteers drop), and crowdsourcing.

## Links

- Parent section: [4.5 Systems](/papers/foundation-models/4-5-systems.md)
- Previous section: [4.5.2 Automated optimization.](/papers/foundation-models/4-5-2-automated-optimization.md)
- Next section: [4.5.4 Productionization of foundation models.](/papers/foundation-models/4-5-4-productionization-of-foundation-models.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
