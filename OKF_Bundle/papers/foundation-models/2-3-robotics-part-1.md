---
type: Paper Section
title: "2.3 Robotics (part 1 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.3 Robotics (part 1 of 2), pp. 34–35."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.3 Robotics"]
pages: [34, 35]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=34"
    title: "On the Opportunities and Risks of Foundation Models, pp. 34–35"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.3 Robotics (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.3 Robotics · pp. 34–35*

[p. 34]

Authors: Siddharth Karamcheti, Annie Chen, Suvir Mirchandani, Suraj Nair, Krishnan Srinivasan, Kyle Hsu, Jeannette Bohg, Dorsa Sadigh, Chelsea Finn

Fig. 8. Building new types of foundation models for robotics will require massive datasets spanning diverse environments and behaviors. Simulation, robotic interaction, videos of humans, and natural language descriptions could all be useful data sources for these models. Despite the challenges of acquiring data, developing new foundation models for robotics has tremendous potential for a variety of problem formulations in task specification and robot learning. Image credits: [Finn et al. 2016b; Szot et al. 2021].

A longstanding challenge of robotics research is to endow robots with the ability to handle the myriad conditions they will encounter in real-world settings. In this section, we discuss how the ideas underlying foundation models can potentially help bring about “generalist” robots that can, for example, cook a new meal in a new house, with a new kitchen. To make progress towards this goal, existing foundation models will not suffice. We need new types of models trained on a multitude of data sources, spanning grounded robotic interaction data to videos of humans performing tasks, amongst others. We focus on how such foundation models can apply to the problem of a robot controlling its own physical embodiment to successfully perform different tasks. This is a high-dimensional and closed-loop decision-making problem: the actions that a robot takes directly influence what it perceives next, which in turn influences the next robot action. This closed-loop aspect is not traditionally studied in language and computer vision, where large offline datasets are dominant and foundation models have already seen success. We focus on how the demonstrated benefits of foundation models — large-scale, self-supervised learning — can be leveraged in this new closed-loop data regime. The promise of a new type of robotic foundation model is in its ability to amplify the potential of robots to improve key facets of daily life ranging from manufacturing [Nof 1999; Sanneman et al. 2020], construction [Khoshnevis 2004; Bock 2007], autonomous driving [Thorpe et al. 1988; Badue et al. 2020], to household aid [Thrun and Mitchell 1995; Brooks 2002; Dillmann 2004; Goodrich and Schultz 2007; Gupta et al. 2018; Shridhar et al. 2020] and personal assistance [Dragan and Srinivasa 2013; Javdani et al. 2018], amongst others. Our discussion in this section primarily focuses on mobile manipulation robots for household tasks, but we expect its essence to be broadly applicable to the other use-cases of robotics listed above.

On the critical path towards building new types of foundation models for robotics is embracing opportunities in task specification and task learning, coupled with tackling challenges in data acquisition and safety and robustness. Consider the following robot learning paradigm: starting with

[p. 35]

a description of a task capturing what a user might like the robot to do (e.g., “make breakfast”) — learn a corresponding policy to generate the desired robot actions. While policies can be parameterized in different ways, a common choice is that of a function that maps the task representation and environment observation (e.g., a scene image from a fixed or egocentric camera, or inputs from alternative sensors like LIDAR) to robot actions [Andrychowicz et al. 2017; Nair et al. 2018]. As the robot acts in a task-conditioned manner, the subsequent states are fed back to the policy, generating more actions until the task has been satisfied.

Yet, implementing such a paradigm in practice is difficult. To begin, what is the right interface for describing one’s goals? For a given user in one context, “make breakfast” carries an implication of a full breakfast that consists of fried eggs, toast, and a glass of orange juice; for another user, “make breakfast” may imply idlis with sambar and a tumbler of filter coffee. In general, high-level context-dependent goals like these do not stand alone and can introduce a multitude of ambiguities. How does one specify a goal (and corresponding subgoals) with enough clarity to both resolve these ambiguities, and in so doing, allow a robot to make progress on the given task? Additionally, how might we craft general task representations that might aid generalization to similar objectives (e.g., fetching a glass of milk instead of orange juice). Going a step further, how do we build methods that aid robots in learning policies for new tasks and new environments (in this case, a brand new kitchen with new utensils, appliances, layouts, etc.)?

## Links

- Continues in: [2.3 Robotics (part 2)](/papers/foundation-models/2-3-robotics-part-2.md)
- Parent section: [2 CAPABILITIES](/papers/foundation-models/2-capabilities.md)
- Subsection: [2.3.1 Opportunities.](/papers/foundation-models/2-3-1-opportunities-part-1.md)
- Subsection: [2.3.2 Challenges and risks.](/papers/foundation-models/2-3-2-challenges-and-risks-part-1.md)
- Previous section: [2.2.2 Central research challenges.](/papers/foundation-models/2-2-2-central-research-challenges-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
