---
type: Paper Section
title: "6.4.3 Feedback Acquisition"
description: "LLM Survey, 6 UTILIZATION › 6.4 Planning › 6.4.3 Feedback Acquisition, p. 55."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.4 Planning", "6.4.3 Feedback Acquisition"]
pages: [55, 55]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=55"
    title: "A Survey of Large Language Models, p. 55"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.4.3 Feedback Acquisition

*A Survey of Large Language Models › 6 UTILIZATION › 6.4 Planning › 6.4.3 Feedback Acquisition · p. 55*

[p. 55]

After executing the generated plan, the environment would produce the feedback signal to the LLM-based task planner, which can be used to refine its initial plan for better results. In existing work, there are typically two sources of feedback from the environment, depending on their relationship with the LLM-based task planner: internal (i.e., the LLM itself) and external (e.g., tools or virtual worlds) feedback.

**Internal Feedback.** The LLM itself can be utilized as a feedback provider. One straightforward way is to directly evaluate the quality of the generated plans through prompting. For example, RAP [440] evaluate the likelihood that each candidate plan can lead to task success, while Tree of Thoughts [529] proposes to vote across plans by making comparisons between them. Further, LLMs can provide feedback based on the intermediate results from the plan executor. For example, Reflexion [443] utilizes LLMs to transform sparse result signals (e.g., success or failure) into concrete text-based feedback (e.g., “You should recommend comedies that the user mentions in the query instead of horror movies”) and stores this feedback in long-term memory for future planning.

**External Feedback.** In addition to LLMs, external objects can also provide feedback signals. For example, tools like code interpreters are widely used in programming tasks to provide real-time error messages [443], models like stable diffusion [534] can be used in multimodal tasks to provide visual perception [439], and virtual worlds like Minecraft can provide immersive experiences [530]. Besides, some work (e.g., Generative Agents [535]) explores multi-agent collaboration in simulated environments, where each agent receives feedback not only from interaction with the environment but also from communication with other agents.

## Links

- Parent section: [6.4 Planning](/papers/llm-survey/6-4-planning.md)
- Previous section: [6.4.2 Plan Generation](/papers/llm-survey/6-4-2-plan-generation.md)
- Next section: [6.4.4 Plan Refinement](/papers/llm-survey/6-4-4-plan-refinement.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
