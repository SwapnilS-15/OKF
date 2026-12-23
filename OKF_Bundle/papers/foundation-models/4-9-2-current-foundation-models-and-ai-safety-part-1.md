---
type: Paper Section
title: "4.9.2 Current foundation models and AI safety. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.9 AI safety and alignment › 4.9.2 Current foundation models and AI safety. (part 1 of 2), pp. 115–116."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.9 AI safety and alignment", "4.9.2 Current foundation models and AI safety."]
pages: [115, 116]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=115"
    title: "On the Opportunities and Risks of Foundation Models, pp. 115–116"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.9.2 Current foundation models and AI safety. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.9 AI safety and alignment › 4.9.2 Current foundation models and AI safety. · pp. 115–116*

[p. 115]

Many of these risks in the RL setting result from models optimized to carry out goals. However, a key challenge for AI safety research on recent foundation models is that goal-directed behavior may emerge despite not being explicitly optimized for (see also §4.2: training). As an example, large language models may be trained on corpora where agents use language in goal-directed ways, such as in persuasive text. To predict the next token well, a model may acquire a general capability to reason and produce arguments, which could emerge with suitable contexts. Foundation models trained on other kinds of human data may capture other kinds of goal-directed behavior present in the data; e.g., robotic agents trained to mimic humans in videos may attempt to punch or knock-out their human operators if their training data includes videos of boxing matches. Recent work has also attempted to directly train agents to produce goal-directed behavior; for example, the Decision Transformer trains a sequence model on trajectories prepended with their returns [Srivastava et al. 2019; Schmidhuber 2019; Chen et al. 2021b]. One can then generate high-return trajectories by “prompting” this model with a high return, which raises similar questions of reward hacking from the RL context.

However, a major aim of safety research on goal-directed models is to gain more principled control and explainability over the actions being pursued by the agent, as opposed to relying on inscrutable decisions from a blackbox neural network. This makes current foundation models an exciting avenue of study for AI safety research, as aligning them may be a useful precursor for aligning more advanced models [Christiano 2016; Cotra 2021; Kenton et al. 2021]. One challenge is the misalignment between the foundation model’s training objective and the desired behavior; for example, a language model may be trained to predict the next word of all documents in the training corpus regardless of veracity, but users may want the model to only output true or helpful text [Tamkin et al. 2021a]. One potential way to steer goal-directed agents towards desired behavior may be to train them with natural language descriptions of actions — this may enable steering them with language as well as enabling them to output interpretable language describing the task they "believe" they are performing, similar to methods for controllable generation and source attribution [e.g., Keskar et al. 2019, see also §2.3: robotics, §2.5: interaction, and §4.11: interpretability]. However, further advances would be necessary to ensure the reliability and self-consistency of such models in the wild (§4.8: robustness), as well as gaining a more mechanistic understanding of how these models operate [Cammarata et al. 2020, also see §4.11: interpretability]. And even if natural language-based control of future foundation models enables better task specification

86For more on the relationship between understanding and semantics see §2.6: philosophy

[p. 116]

and monitoring, models may acquire deceptive or otherwise undesirable behavior from human data — identifying and neutralizing this behavior is another important direction for future study.

While the self-supervised objectives described in the previous paragraph train models to capture human behavior in the data, new training paradigms may produce goal-directed foundation models capable of carrying out a wide range of tasks in complex environments, and which exhibit capabilities superior to humans in different domains (see §4.2: training). For example, goal-directed foundation models may be trained in an open-ended self-play setting, similar to AlphaGo, or in vast multitask single-agent RL setups. This might lead to emergent capabilities that complicate efforts to get agents to carry out goals, especially if many agents are trained together in a rich world-simulator that encourages the development of skills like deception, misdirection, dissimulation, persuasion, and strategic planning. Aside from countering deceptive behavior, it also remains unclear how to effectively evaluate and control the behavior of very capable models, known as scalable oversight or alignment [Amodei et al. 2016; Leike et al. 2018]; e.g., scoring novel reactions proposed by a chemical foundation model (see §4.4: evaluation). New human-in-the-loop approaches for training, steering, monitoring, and understanding these models are thus exciting future directions.

## Links

- Topic: [Alignment](/topics/alignment.md)
- Continues in: [4.9.2 Current foundation models and AI safety. (part 2)](/papers/foundation-models/4-9-2-current-foundation-models-and-ai-safety-part-2.md)
- Parent section: [4.9 AI safety and alignment](/papers/foundation-models/4-9-ai-safety-and-alignment.md)
- Previous section: [4.9.1 Traditional problems in AI safety.](/papers/foundation-models/4-9-1-traditional-problems-in-ai-safety.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
