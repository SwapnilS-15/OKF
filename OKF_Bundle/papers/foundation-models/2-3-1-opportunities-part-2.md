---
type: Paper Section
title: "2.3.1 Opportunities. (part 2 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.3 Robotics › 2.3.1 Opportunities. (part 2 of 2), p. 37."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.3 Robotics", "2.3.1 Opportunities."]
pages: [37, 37]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=37"
    title: "On the Opportunities and Risks of Foundation Models, p. 37"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.3.1 Opportunities. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.3 Robotics › 2.3.1 Opportunities. · p. 37*

[p. 37]

a robotic foundation model could be trained to predict observations of one sensor modality from another or to predict whether two streams of sensory observations are from the same segment of time. These kinds of self-supervised objectives can leverage multi-modal correspondences to produce low-dimensional representations of high-dimensional data, and can even be combined with the above objectives to yield models, policies, and rewards on top of those representations.These objectives may facilitate the training of powerful robotic foundation models from unlabeled data — as long as the data exhibits diverse, meaningful behavior. §2.3.2: robotics-challenges discusses the challenges of collecting such data further.

In language and vision, foundation models have demonstrated the capability to learn broadly applicable priors from large, diverse datasets, that can be subsequently adapted to downstream tasks (§2.1: language, §2.2: vision). Robotic foundation models have the potential to similarly enable few-shot adaptation of perception and control to new environments, tasks, and embodiments though leveraging different data, self-supervised objectives, and modalities than have been studied with existing language and vision models. Consider our running kitchen example. To cook in a new kitchen, a robot needs to adapt to the specific environment — its spatial layout, the available equipment, etc. Priors learned from offline videos of humans, robotic interaction, text, and/or simulation might encode general aspects of kitchens, such as the fact that stoves are usually against walls and must be turned on in order to produce heat. Such commonsense knowledge, physical priors, and visual priors could make adaptation to new environments more sample efficient. Similarly, developing a new foundation model for robot task learning might enable the use of a large number of cooking videos in its training dataset to adapt a policy for a common skill, such as “fry an egg,” to a specific user’s preferences from a low number of demonstrations — allowing for sample efficient adaptation. Finally, with their potential to learn the cross-modal representations described earlier, robotic foundation models could help enable adaptation to new embodiments. This aspect of adaptation is crucial to make these models widely useful.

## Links

- Previous part: [2.3.1 Opportunities. (part 1)](/papers/foundation-models/2-3-1-opportunities-part-1.md)
- Next section: [2.3.2 Challenges and risks.](/papers/foundation-models/2-3-2-challenges-and-risks-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
