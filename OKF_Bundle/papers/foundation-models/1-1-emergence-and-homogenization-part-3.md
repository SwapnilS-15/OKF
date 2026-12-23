---
type: Paper Section
title: "1.1 Emergence and homogenization (part 3 of 3)"
description: "Foundation Models report, 1 INTRODUCTION › 1.1 Emergence and homogenization (part 3 of 3), pp. 5–6."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.1 Emergence and homogenization"]
pages: [5, 6]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=5"
    title: "On the Opportunities and Risks of Foundation Models, pp. 5–6"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 Emergence and homogenization (part 3 of 3)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.1 Emergence and homogenization · pp. 5–6*

[p. 5]

Foundation models have also led to surprising emergence which results from scale. For example, GPT-3 [Brown et al. 2020], with 175 billion parameters compared to GPT-2’s 1.5 billion, permits in-context learning, in which the language model can be adapted to a downstream task simply by providing it with a prompt (a natural language description of the task), an emergent property that was neither specifically trained for nor anticipated to arise.

The prescient work of Collobert and Weston [2008] is related: they trained on a scalable task akin to masked language modeling jointly with downstream tasks, rather than producing a single foundation model that can be adapted after the fact to downstream tasks.

[p. 6]

Fig. 2. A foundation model can centralize the information from all the data from various modalities. This one model can then be adapted to a wide range of downstream tasks.

Homogenization and emergence interact in a potentially unsettling way. Homogenization could potentially provide enormous gains for many domains where task-specific data is quite limited — see the opportunities presented in several such domains (e.g., §3.1: healthcare, §3.2: law, §3.3: education); on the other hand, any flaws in the model are blindly inherited by all adapted models (§5.1: fairness, §5.6: ethics). Since the power of foundation models comes from their emergent qualities rather than their explicit construction, existing foundation models are hard to understand (§4.4: evaluation, §4.10: theory, §4.11: interpretability) and they have unexpected failure modes (§4.7: security, §4.8: robustness). Since emergence generates substantial uncertainty over the capabilities and flaws of foundation models, aggressive homogenization through these models is risky business. Derisking is the central challenge in the further development of foundation models from an ethical (§5.6: ethics) and AI safety (§4.9: ai-safety) perspective.

## Links

- Topic: [Emergent abilities](/topics/emergent-abilities.md)
- Topic: [GPT-3](/topics/gpt-3.md)
- Topic: [Homogenization](/topics/homogenization.md)
- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Previous part: [1.1 Emergence and homogenization (part 2)](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md)
- Next section: [1.1.1 Naming.](/papers/foundation-models/1-1-1-naming.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
