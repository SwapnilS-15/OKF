---
type: Paper Section
title: "9.8.2 Construction of Long CoT Data"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.2 Construction of Long CoT Data, pp. 93–94."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.8 Complex Reasoning", "9.8.2 Construction of Long CoT Data"]
pages: [93, 94]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=93"
    title: "A Survey of Large Language Models, pp. 93–94"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.8.2 Construction of Long CoT Data

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.2 Construction of Long CoT Data · pp. 93–94*

[p. 93]

To guide LLMs in producing long-form reasoning followed by solutions, it is crucial to curate high-quality long CoT data for warming up or training the models. While human annotators can construct extended CoT data, this process is costly and requires professional expertise for challenging problems, making it difficult to scale. Consequently, existing studies often develop various methods for automatically constructing long CoT data, such as distillation from more advanced models, search based data synthesis, and multi-agent collaboration, which are detailed below.

**Long CoT Data Distillation.** Benefiting from the open-ness of o1-like LLMs endowed with powerful reasoning

[p. 94]

capabilities, the leading approach to curating high-quality long CoT data involves using open models or APIs for data synthesis. The basic idea is to first construct a set of prompts (i.e., problems) and then feed them into the teacher model to collect the corresponding long CoT response data. Specifically, STILL-2 [1067] utilizes two slow-thinking systems, i.e., DeepSeek-R1-Lite-Preview [1068] and QwQ-32Bpreview [1069] for distillation to construct a dataset of long-form thought processes. A key finding is that length distribution is a critical factor in determining the quality of long CoT data. They suggest that length directly reflects the difficulty of prompt problems, with mathematical problems being particularly important to collect, as they often involve extensive thought processes in their solutions. The research shows that even a small amount of carefully curated long CoT data can effectively activate the slow-thinking mode in LLMs. Furthermore, this effect is corroborated by the work on DeepSeek-R1 [1070], which demonstrates that training with distilled data from DeepSeek-R1 consistently enhances the performance of multiple Qwen and Llama models.

**Search based Data Synthesis.** Search algorithms like Monte Carlo Tree Search (MCTS) [382] have been widely applied to synthesizing long-form reasoning data. As a representative technique, MCTS integrates the principles of tree exploration and random simulation to estimate potential outcomes of actions, making it particularly effective for decision-making tasks with large action spaces. In complex problem-solving, MCTS decomposes the process into multi-step generation, with each node at a specific tree layer representing a step in the solution [1071]. At each step, a LLM, serving as the policy model, samples several candidate nodes, each generating a one-step CoT. MCTS extensively uses rollouts to automatically assign a Q-value to each intermediate step based on its contribution: steps potentially leading to more trajectories that correctly solve the problem receive higher Q-values. After iterating through multiple steps to successfully address the problem, the complete reasoning trajectories from the root node to the terminal node can be viewed as long-form CoT data, where intermediate nodes represent either correct reasoning steps or trial-and-error attempts.

**Multi-Agent Collaboration.** Beyond relying on a single model, an alternative approach to generating long CoT data is to construct a multi-agent framework [1072] in which several models collaborate or debate to produce long-form reasoning data.

The multi-agent framework for synthesizing long-form CoT data typically involves the coordination of multiple autonomous agents, each specializing in distinct roles or functions. These agents work together using iterative reflection and strategic debate to enhance the reasoning process. Within this framework, one agent might initiate a chain of thought by presenting an initial hypothesis or argument, while others critique and challenge these ideas through logical examination and counter-arguments. This process encourages deep reflection by prompting agents to reconsider assumptions, address potential biases, and refine conclusions through continuous discourse. In this context, reflection involves not only reconsidering past decisions but also

assessing whether each agent’s contribution is grounded in logical consistency. Additionally, the debate mechanism incorporates alternative perspectives and counterarguments into the reasoning process, resulting in more robust and nuanced outcomes for complex decision-making tasks. By combining these cognitive processes, the framework fosters an environment where complex problems can be tackled collaboratively, with diverse viewpoints contributing to more comprehensive solutions.

## Links

- Parent section: [9.8 Complex Reasoning](/papers/llm-survey/9-8-complex-reasoning.md)
- Previous section: [9.8.1 Overview and Analysis](/papers/llm-survey/9-8-1-overview-and-analysis-part-2.md)
- Next section: [9.8.3 Training Methods](/papers/llm-survey/9-8-3-training-methods-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
