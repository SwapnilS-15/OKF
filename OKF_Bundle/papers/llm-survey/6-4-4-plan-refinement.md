---
type: Paper Section
title: "6.4.4 Plan Refinement"
description: "LLM Survey, 6 UTILIZATION › 6.4 Planning › 6.4.4 Plan Refinement, p. 55."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.4 Planning", "6.4.4 Plan Refinement"]
pages: [55, 55]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=55"
    title: "A Survey of Large Language Models, p. 55"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.4.4 Plan Refinement

*A Survey of Large Language Models › 6 UTILIZATION › 6.4 Planning › 6.4.4 Plan Refinement · p. 55*

[p. 55]

With access to feedback from the environment, the task planner can accordingly refine its current plan and iteratively go through the “planning – execution – refinement” loop for better results. In this part, we summarizes three major refinement approaches in existing work.

**Reasoning.** The feedback data from the environment may not be directly suitable to be utilized by LLMs for plan refinement, e.g., containing irrelevant information or taking a non-language form. To solve this, some work adds the explicit reasoning process to extract critical information from feedback [441, 442]. For example, React [442] prompts LLMs with demonstrations to generate reasoning traces over feedback. It has been widely used in autonomous agent projects, such as AutoGPT [536], which can automatically reason over the observed feedback to revise the initial plan for solving various user requests. However, these approaches typically fix the order of reasoning and planning. To support flexible switching between the two processes for better performance, ChatCoT [441] further unifies the toolaugmented reasoning process into a multi-turn conversation between the LLM-based task planner and the tool-based environment.

**Backtracking.** Early methods mainly consider planning forward actions while maintaining the existing plan, thus likely leading to local optimal plans based on a short-term evaluation. To solve this, Tree of Thoughts [529] allows backtracking with search algorithms like breadth-first and depthfirst search to make global planning. It refines the plan step by step by backtracking to the last state in the initial plan and choosing the next unexplored action. Furthermore, some studies [439, 537] utilize feedback signals to revise the entire plan. For example, DEPS [537] selects a better plan according to feedback signals, while TIP [439] adds feedback signals to prompts for the LLM-based planner to revise each step in the initial plan.

**Memorization.** In order to handle long-horizon tasks, it has become a key approach to aid plan refinement with longterm memory in addition to utilizing the short-term memory of LLMs through ICL. For example, Reflexion [443] stores the feedback from self-reflection into the memory, so previous feedback can be retrieved for plan refinement. Generative Agents [535] designs the memory stream mechanism as the core component of agents for action planning and reflection. Further, the skill library mechanism [438, 530] is proposed to store successful plans in the library, which can be reused and synthesized as complex plans for novel tasks. To implement the long-term memory mechanism, tools like vector databases (e.g., milvus [538]) can be used to encode plans or feedbacks into high-dimensional vectors for efficient storage and retrieval at a large scale. MemoryBank [539] further proposes the memory updating mechanism to allow memory forgetting and strengthening following the Ebbinghaus Forgetting Curve theory.

## Links

- Parent section: [6.4 Planning](/papers/llm-survey/6-4-planning.md)
- Previous section: [6.4.3 Feedback Acquisition](/papers/llm-survey/6-4-3-feedback-acquisition.md)
- Next section: [7 CAPACITY AND EVALUATION](/papers/llm-survey/7-capacity-and-evaluation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
