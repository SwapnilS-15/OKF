---
type: Paper Section
title: "6.4.1 The Overall Framework"
description: "LLM Survey, 6 UTILIZATION › 6.4 Planning › 6.4.1 The Overall Framework, p. 54."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.4 Planning", "6.4.1 The Overall Framework"]
pages: [54, 54]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=54"
    title: "A Survey of Large Language Models, p. 54"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.4.1 The Overall Framework

*A Survey of Large Language Models › 6 UTILIZATION › 6.4 Planning › 6.4.1 The Overall Framework · p. 54*

[p. 54]

In this part, we first formulate the general planning paradigm of LLMs for solving complex tasks, which is illustrated in Figure 16.

In this paradigm, there are typically three components: task planner, plan executor, and environment. Specifically, task planner, which is played by LLMs, aims to generate the whole plan to solve a target task. The plan can be presented in various forms, e.g., an action sequence in the form of natural language [432] or an executable program written in programming language [436]. The LLM-based task planner can be enhanced with the memory mechanism for plan storage and retrieval, which is helpful for long-horizon tasks. Then, plan executor is responsible for executing the actions in the plan. It can be implemented by models like LLMs for textual tasks [434] or by tools like code interpreters

36. Despite the similarity with RL, our formulation decouples the

planning and execution phases, whereas in RL, they are typically interleaved in the agent. This paradigm is defined in a general yet slightly loose way, and it mainly aims to help readers understand the key idea underlying the planning approaches of LLMs.

**Planning**

Task        Result
Framework
Plan
Task Planner        Plan Executor
(LLM)
(generate & refine)
Feedback        Action
Memory        Tool
Environment
Internal        External
…
LLM        World
Human
Others

Fig. 16: An illustration of the formulation for prompt based planning by LLMs for solving complex tasks.

for coding tasks [443]. Furthermore, environment refers to where the plan executor carries out the actions, which can be set differently according to specific tasks, e.g., the LLM itself [529] or an external virtual world like Minecraft [530]. It provides feedback about the execution result of the action to the task planner, either in the form of natural language [443] or from other multimodal signals [439].

For solving a complex task, the task planner first needs to clearly understand the task goal and generate a reasonable plan based on the reasoning of LLMs (See Section 6.4.2). Then, the plan executor acts according to the plan in the environment, and the environment will produce feedback for the task planner (See Section 6.4.3). The task planner can further incorporate the feedback obtained from the environment to refine its initial plan and iteratively perform the above process to get better results as the task solution (See Section 6.4.4).

## Links

- Topic: [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Parent section: [6.4 Planning](/papers/llm-survey/6-4-planning.md)
- Previous section: [6.4 Planning](/papers/llm-survey/6-4-planning.md)
- Next section: [6.4.2 Plan Generation](/papers/llm-survey/6-4-2-plan-generation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
