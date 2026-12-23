---
type: Paper Section
title: "1.4.1 Overview of capabilities. (part 1 of 2)"
description: "Foundation Models report, 1 INTRODUCTION › 1.4 Overview of this report › 1.4.1 Overview of capabilities. (part 1 of 2), pp. 14–15."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.4 Overview of this report", "1.4.1 Overview of capabilities."]
pages: [14, 15]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=14"
    title: "On the Opportunities and Risks of Foundation Models, pp. 14–15"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.4.1 Overview of capabilities. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.4 Overview of this report › 1.4.1 Overview of capabilities. · pp. 14–15*

[p. 14]

Foundation models acquire various capabilities that can power applications. We have chosen to discuss five potential capabilities: the ability to process different modalities (e.g., language, vision), to affect the physical world (robotics), to perform reasoning, and to interact with humans (interaction). Finally, we conclude with a philosophical discussion of potential limits on their capabilities.

**§2.1: Language.** NLP as a field has blazed the trail for foundation models. While these models dominate standard benchmarks, there is a clear gap between the capabilities these models acquire currently and those that characterize language as a complex system for human communication and thought. In response to this, we emphasize the full range of linguistic variation (e.g., different styles, dialects, languages), which poses an opportunity and challenge given some variants are data-limited. Further, child language acquisition is more sample efficient than the training of foundation models; we examine how signals beyond text and grounding may help to bridge this gap. Both of these characteristics of language provide clear directions for future foundation models research.

**§2.2: Vision.** Computer vision led the adoption of deep learning in AI [Russakovsky et al. 2015], demonstrating that models pretrained on large annotated datasets can transfer to numerous downstream settings. Now, pretraining on web-scale raw data instead of curated datasets, foundation models are on the rise in computer vision [e.g., Radford et al. 2021]. These models have shown promising results for standard tasks in the field, like image classification and object detection, and training on multimodal and embodied data beyond images may enable progress on significant challenges (e.g., 3D geometric and physical understanding, commonsense reasoning). We also discuss some of the key challenges in modeling (e.g., the ability to scale effectively to videos) and evaluation (e.g., the measurement of higher-order capabilities) along with the applications (e.g., ambient intelligence for healthcare) and societal considerations (e.g., surveillance) that will determine the impact of foundation models for computer vision going forward.

**§2.3: Robotics.** A longstanding goal of robotics research is to develop “generalist” robots capable of performing myriad tasks across physically diverse environments. Unlike language and vision, which have led the way with foundation models both due to the abundance of raw data to train these models on and the availability of virtual applications to apply these models to, robotics faces fundamental challenges due to being anchored to the physical world. The principal challenge in developing new types of foundation models for robotics — different in nature than their language and vision counterparts — is acquiring sufficient data of the right form that is conducive to learning: we explore how plentiful data (e.g., generic videos of humans, amongst others) that is not specific to particular environments and across modalities (e.g., language, vision) may help to bridge this gap. These new robotic foundation models could allow for easier task specification and learning, ushering in new applications (e.g., better robotic assistance for household tasks) and heightening the importance of robustness and safety (e.g., formal safety evaluation).

[p. 15]

**§2.4: Reasoning and search.** Reasoning and search problems such as theorem proving and program synthesis have been long-standing challenges in AI. The combinatorial search space renders traditional search-based methods intractable. However, humans are known to operate intuitively even in the most mathematical of domains [Lakoff and Núñez 2000], and indeed existing work such as AlphaGo have already shown that deep neural networks can be effective in guiding the search space. But humans also transfer knowledge across tasks, facilitating much more efficient adaptation and the ability to reason more abstractly. Foundation models offer the possibility of closing this gap: their multi-purpose nature along with their strong generative and multimodal capabilities offer new leverage for controlling the combinatorial explosion inherent to search.

**§2.5: Interaction.** Foundation models show clear potential to transform the developer and user experience for AI systems: foundation models lower the difficulty threshold for prototyping and building AI applications due to their sample efficiency in adaptation, and raise the ceiling for novel user interaction due to their multimodal and generative capabilities. This provides a synergy we encourage going forward: developers can provide applications that better fit the user’s needs and values, while introducing far more dynamic forms of interaction and opportunities for feedback.

## Links

- Continues in: [1.4.1 Overview of capabilities. (part 2)](/papers/foundation-models/1-4-1-overview-of-capabilities-part-2.md)
- Parent section: [1.4 Overview of this report](/papers/foundation-models/1-4-overview-of-this-report.md)
- Previous section: [1.4 Overview of this report](/papers/foundation-models/1-4-overview-of-this-report.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
