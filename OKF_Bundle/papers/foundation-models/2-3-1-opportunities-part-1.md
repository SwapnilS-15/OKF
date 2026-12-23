---
type: Paper Section
title: "2.3.1 Opportunities. (part 1 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.3 Robotics › 2.3.1 Opportunities. (part 1 of 2), pp. 35–36."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.3 Robotics", "2.3.1 Opportunities."]
pages: [35, 36]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=35"
    title: "On the Opportunities and Risks of Foundation Models, pp. 35–36"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.3.1 Opportunities. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.3 Robotics › 2.3.1 Opportunities. · pp. 35–36*

[p. 35]

Robotic foundation models could take a variety of forms: problems in robotics do not easily conform to a one-size-fits-all model, since different problems have different input-output signatures — a contrast to domains like NLP where many problems can be cast into a general “text-in, text-out” signature. We focus on opportunities in generalizable task specification and learning across tasks, environments, and robot embodiments.

[p. 36]

**Foundation models for task specification.** Before robots can learn how to solve tasks in a general purpose way, they must understand what the desired task is: for example, to be useful in a new kitchen, a robot needs to know what we would like it to cook, as well as behaviors we would like it to avoid. Therefore, a necessary first step towards developing generalist robots is building a new type of foundation models for reliable task specification, i.e., the intuitive and effective communication of task objectives, preferences, and constraints. We formalize task specification as a process that transforms a human-provided task description into a quantitative metric that measures a robot’s task completion and progress — e.g., a reward function. This signal is crucial for optimizing robot behavior, diagnosing failures, and prompting human feedback. As the most natural way to describe a task can vary depending on the user, environment, or task, robotic foundation models for task specification should accept a variety of description modalities, such as goal states [Fu et al. 2018; Singh et al. 2019], natural language [MacGlashan et al. 2015; Karamcheti et al. 2017; Misra et al. 2017b; Co-Reyes et al. 2019; Shao et al. 2020], videos of humans [Shao et al. 2020; Chen et al. 2021c; Liu et al. 2018], pairwise or ranking comparisons [Biyik and Sadigh 2018], interactive corrections [Co-Reyes et al. 2019; Karamcheti et al. 2020] and physical feedback [Ross et al. 2011; Bajcsy et al. 2017].

An important requirement of general purpose models for task specification is the ability to transfer to new environments and tasks. Reliably transforming task descriptions into generalizable reward signals for robot learning remains an open problem [Taylor et al. 2016] — one that robotic foundation models will arguably be well suited for. When applied to task specification, such models should provide more robust (§4.8: robustness) reward signals by learning from large and broad datasets — even leveraging multiple of the description modalities listed above. One possible instantiation of a new foundation model for task specification might be to learn a mapping from arbitrary (language, current observation) pairs to reward signals by training on diverse language and vision datasets [Bahdanau et al. 2019; Fu et al. 2019; Chen et al. 2021c]. By learning informative priors from these broad, diverse datasets, such a model may be able to generalize to unseen language instructions and observations in unseen environments. In general, the potential for new foundation models to be able to deftly bridge modalities and generalize broadly make them appealing for general purpose task specification.

**Foundation models for task learning.** In addition to enabling more general task specification, robotic foundation models could make learning to solve new tasks more efficient and reliable. In this context, these new types of foundation models might take the form of a joint distribution over actions, sensor observations, rewards, and other properties of interest. Conditioning on different dimensions of this joint distribution recovers different inference problems, each corresponding to a different signature:

• Dynamics modeling: 𝑝(future observations | actions, past observations) [Finn and Levine 2017; Hafner et al. 2019; Wu et al. 2021d].

• Policy learning: 𝑝(actions | observations, goal) [Kaelbling 1993; Schaul et al. 2015; Ding et al. 2019].

• Inverse reinforcement learning: 𝑝(reward function | observations, actions) [Ng and Russell 2000; Ziebart et al. 2008; Finn et al. 2016a].

A plausible training objective for a robotic foundation model is to predict the different elements of the joint distribution described above in an autoregressive fashion [Janner et al. 2021; Chen et al. 2021b, §4.1: modeling]. However, these are not the only options. In particular, robot datasets contain large amounts of unlabeled data consisting of synchronized observations from many different sensor modalities (e.g., RGB and depth cameras, haptic sensors, microphones, etc.) and a sequence of actions that the robot has performed to generate these observations. Beyond the objectives above,

## Links

- Continues in: [2.3.1 Opportunities. (part 2)](/papers/foundation-models/2-3-1-opportunities-part-2.md)
- Parent section: [2.3 Robotics](/papers/foundation-models/2-3-robotics-part-1.md)
- Previous section: [2.3 Robotics](/papers/foundation-models/2-3-robotics-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
