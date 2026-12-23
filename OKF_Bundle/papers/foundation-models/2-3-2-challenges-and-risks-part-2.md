---
type: Paper Section
title: "2.3.2 Challenges and risks. (part 2 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.3 Robotics › 2.3.2 Challenges and risks. (part 2 of 2), pp. 38–39."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.3 Robotics", "2.3.2 Challenges and risks."]
pages: [38, 39]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=38"
    title: "On the Opportunities and Risks of Foundation Models, pp. 38–39"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.3.2 Challenges and risks. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.3 Robotics › 2.3.2 Challenges and risks. · pp. 38–39*

[p. 38]

**Safety & robustness.** Further complicating the development of new foundation models for robotics is ensuring their safety and robustness when training or deploying them in the real world. We can expect the safety risks from these models for robotics to be different from their language counterparts given that embodied agents are empowered to manipulate and interact with their surroundings directly in the physical world. One core safety challenge for learning-based systems is the chicken-and-egg problem of needing to specify system constraints for safety prior to collecting data, after which unforeseen unsafe behaviors requiring additional constraints may emerge. For instance, an agent adapting to a new kitchen outside of the training distribution requires sufficient safety guarantees to ensure safe data collection, which may either adversely affect task performance or cause the agent to fail in novel ways. One way to resolve this is restricting the complexity of the environment or increasing the complexity of the robot such that irrecoverable states or unsafe actions are avoided by construction. The robot can also be tasked with autonomously resetting the environment to facilitate uninterrupted learning (or adaptation) from large-scale data collection [Eysenbach et al. 2017; Gupta et al. 2021b]. This would either mean ensuring that nothing in the kitchen is breakable, or ensuring and replacing the items the agent may break while it attempts to collect data.

To address risks posed by robotic foundation models that fail to generalize or produce unexpected behaviors to new stimuli, potential future directions include developing a causal analysis of agents [Déletang et al. 2021], new formal safety evaluation tools, and realistic simulation environments [Corso et al. 2020; Dreossi et al. 2017; Julian and Kochenderfer 2019]. Finally, deriving formal safety guarantees for robotic foundation models, e.g., Hamilton-Jacobi reachability of safe-sets [Chow et al. 2018; Fisac et al. 2019; Herbert et al. 2021] or developing safety boundaries for learning that are interpretable (§4.11: interpretability) to human operators, could help reduce risks posed

[p. 39]

by such models [Berkenkamp et al. 2017]. As the development and study of these new types of foundation models progresses, solutions to these challenges will be crucial.

**Conclusion.** While the promise of robotic foundation models are many — spanning multiple levels of the robotics pipeline from task specification to task learning — the challenges are significant. Collecting data in the physical world that covers diverse environments and embodiments at scale is a sizable hurdle, and ensuring the safety and robustness of such systems is equally exigent. Despite this, our optimism prevails; tackling these challenges now, before developing models offers us the chance to identify ways to collect the right data, from the right sources, at the right scale to build safe and reliable robotic foundation models with the capabilities we desire.

Underpinning this section has been a theme of multimodality. Robotic foundation models — in all possible instantiations — have and will continue to benefit from work in other subfields of AI such as language and vision (§2.1: language, §2.2: vision). Yet as we consider incorporating these extensions from other fields, there are interdisciplinary challenges on the horizon that touch other aspects of foundation models: systems innovation for training and deploying such models for real-time robotics (§4.5: systems), innovation in interfaces for robust human-robot interaction (§2.5: interaction), and lessons to incorporate as we better grasp the safety and robustness of such models (§4.9: ai-safety, §4.8: robustness). Building a reliable ecosystem and thoughtful research practices around foundation models in general, and robotic foundation models in particular, is key to realizing these goals.

## Links

- Previous part: [2.3.2 Challenges and risks. (part 1)](/papers/foundation-models/2-3-2-challenges-and-risks-part-1.md)
- Next section: [2.4 Reasoning and search](/papers/foundation-models/2-4-reasoning-and-search.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
