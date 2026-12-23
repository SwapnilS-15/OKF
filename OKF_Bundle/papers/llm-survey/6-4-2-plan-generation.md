---
type: Paper Section
title: "6.4.2 Plan Generation"
description: "LLM Survey, 6 UTILIZATION › 6.4 Planning › 6.4.2 Plan Generation, pp. 54–55."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.4 Planning", "6.4.2 Plan Generation"]
pages: [54, 55]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=54"
    title: "A Survey of Large Language Models, pp. 54–55"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.4.2 Plan Generation

*A Survey of Large Language Models › 6 UTILIZATION › 6.4 Planning › 6.4.2 Plan Generation · pp. 54–55*

[p. 54]

Plan generation focuses on directly generating action sequences by prompting LLMs. Based on the format of the generated plans, existing work can be divided into two groups: text-based and code-based approaches.

**Text-based Approaches.** It is straightforward for LLMs to generate plans in the form of natural language. In this approach, LLMs are prompted to generate a sequence of actions for the plan executor to perform and solve the complex task. For example, Plan-and-Solve [434] adds explicit instructions like “devise a plan” to directly prompt the LLM for planning in a zero-shot manner, while Self-planning [531] and DECOMP [433] add demonstrations in the prompt to guide the LLM to devise a plan through ICL. Following this way, some work further considers incorporating extra tools or models when planning. For example, ToolFormer [80] first annotates a pre-training corpus with potential API calls using LLMs, and then fine-tunes LLMs on it, so that LLMs can learn when and how to call APIs and incorporate the results returned by APIs during gener-

[p. 55]

ation. HuggingGPT [437] introduces the models available in HuggingFace and regards LLMs as the controller to select suitable models based on their descriptions and aggregate their results as the final solution.

**Code-based Approaches.** Although text-based approaches sound intuitive, they cannot guarantee faithful execution of the plan, which may lead to failure even when the plan is sound. To address this issue, code-based approaches have been proposed to generate more verifiable plans in the form of executable code in programming languages, e.g., Python or PDDL. In this way, LLMs are first prompted to generate the program and then utilize a deterministic solver to execute it. For example, Faithful CoT [435] and PAL [436] decompose a reasoning task into two stages: at the first stage, the LLM generates a plan conditioned on the query; at the second stage, a deterministic solver executes the plan to derive the final answer. Furthermore, code-based approaches can be applied to embodied agents in a similar way. For example, PROGPROMPT [532] and LLM+P [533] first utilize LLMs to generate plans in the form of python functions or PDDL files, and then leverage a virtual agent or classical planner to solve the problem according to the code-based plans.

## Links

- Parent section: [6.4 Planning](/papers/llm-survey/6-4-planning.md)
- Previous section: [6.4.1 The Overall Framework](/papers/llm-survey/6-4-1-the-overall-framework.md)
- Next section: [6.4.3 Feedback Acquisition](/papers/llm-survey/6-4-3-feedback-acquisition.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
