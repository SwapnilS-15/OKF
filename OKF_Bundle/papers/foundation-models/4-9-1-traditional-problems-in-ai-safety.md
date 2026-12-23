---
type: Paper Section
title: "4.9.1 Traditional problems in AI safety."
description: "Foundation Models report, 4 TECHNOLOGY › 4.9 AI safety and alignment › 4.9.1 Traditional problems in AI safety., pp. 114–115."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.9 AI safety and alignment", "4.9.1 Traditional problems in AI safety."]
pages: [114, 115]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=114"
    title: "On the Opportunities and Risks of Foundation Models, pp. 114–115"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.9.1 Traditional problems in AI safety.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.9 AI safety and alignment › 4.9.1 Traditional problems in AI safety. · pp. 114–115*

[p. 114]

A major branch of AI safety research concerns the implications of advanced AI systems, including those that might match or exceed human performance across a broad class of cognitive tasks [Everitt et al. 2018]. A central goal of safety research in this context is to mitigate large-scale risks posed by the development of advanced AI. These risks may be significantly more speculative than those considered in §5.2: misuse, §4.8: robustness, and §4.7: security; however, they are of far greater magnitude, and could at least in principle result from future, highly-capable systems. Of particular concern are global catastrophic risks: roughly, risks that are global or trans-generational in scope—causing death or otherwise significantly reducing the welfare of those affected (e.g., a nuclear war or rapid ecological collapse) [Bostrom and Cirkovic 2011]. What AI safety research amounts to, then, is a family of projects which aim to characterize what (if any) catastrophic risks are posed by the development of advanced AI, and develop plausible technical solutions for mitigating the probability or the severity of these risks. The best-case scenario from the point of view of AI safety is a solution to the control problem: how to develop an advanced AI system that enables us to reap the computational benefits of that system while at the same time leaving us with sufficient control such that the deployment of the system does not result in a global catastrophe [Bostrom and Cirkovic 2011]. However technical solutions are not sufficient to ensure safety: ensuring that safe algorithms are actually those implemented into real-world systems and that unsafe systems are not deployed may require additional sociotechnical measures and institutions.

Reinforcement Learning (RL), which studies decision-making agents optimized towards rewards, has been a dominant focus in AI safety for the past decade. What is at issue here is the difficulty of specifying and instantiating a reward function for the AI that aligns with human values, in the minimal sense of not posing a global catastrophic threat. While this problem, known as value alignment [Gabriel 2020; Yudkowsky 2016], may seem trivial at first glance, human values are diverse, amorphous, and challenging to capture quantitatively. Due to this, a salient concern is reward hacking, where the AI finds an unforeseen policy that maximizes a proxy reward for human wellbeing, but whose misspecification results in a significant harm. Many efforts to combat the

80See Amodei et al. [2016] and Hendrycks et al. [2021d] for broader perspectives on open problems in AI Safety.

81This is referred to by some as AGI or artificial general intelligence, although terminology use varies [e.g., see Karnofsky 2016].

82Note that this does not require a belief that building certain kinds of advanced AI is a desirable goal, nor even certainty that it is an achievable one.

83See Hubinger et al. [2019] for a discussion of some challenges that arise at the threshold between reward specification and reward instantiation.

84See Gabriel [2020] for an extended discussion of human diversity, ethics, and the value alignment problem

85See [this spreadsheet](https://docs.google.com/spreadsheets/d/e/2PACX-1vRPiprOaC3HsCf5Tuum8bRfzYUiKLRqJmbOoC-32JorNdfyTiRRsR7Ea5eWtvsWzuxo8bjOxCG84dAg/pubhtml) for a list of real-world examples of reward hacking, including an aircraft landing algorithm which achieved a perfect score by outputting large forces that exploited a flaw in the simulator.

[p. 115]

value alignment problem have focused on maximizing corrigibility, which is when errors in the design of a system can be corrected once the system is running [Soares et al. 2015]. This can be far from straightforward—in the RL context, an agent with a specified goal would be incentivized to prohibit attempts to alter that goal, as any attempt to alter that goal would likely be suboptimal for the goal’s realization [Omohundro 2008].

However, pure RL is not the only theorized route to advanced AI. Foundation models can also be trained with simple (self-)supervised objectives like next-token prediction, yet can still be used in interactive and goal-directed ways, with or without additional RL training. Moreover, it appears that many of these methods may result in increased capabilities through straightforward scaling of compute, number of parameters, and dataset size [Hestness et al. 2017; Kaplan et al. 2020]. What concepts like value alignment and corrigibility amount to in the broader context of foundation models differ in several respects to the pure RL case, and must accordingly be carefully theorized.

## Links

- Topic: [Alignment](/topics/alignment.md)
- Parent section: [4.9 AI safety and alignment](/papers/foundation-models/4-9-ai-safety-and-alignment.md)
- Previous section: [4.9 AI safety and alignment](/papers/foundation-models/4-9-ai-safety-and-alignment.md)
- Next section: [4.9.2 Current foundation models and AI safety.](/papers/foundation-models/4-9-2-current-foundation-models-and-ai-safety-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
