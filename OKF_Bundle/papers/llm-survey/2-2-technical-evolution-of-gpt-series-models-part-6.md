---
type: Paper Section
title: "2.2 Technical Evolution of GPT-series Models (part 6 of 6)"
description: "LLM Survey, 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models (part 6 of 6), pp. 10–11."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["2 OVERVIEW", "2.2 Technical Evolution of GPT-series Models"]
pages: [10, 11]
part: [6, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=10"
    title: "A Survey of Large Language Models, pp. 10–11"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2 Technical Evolution of GPT-series Models (part 6 of 6)

*A Survey of Large Language Models › 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models · pp. 10–11*

[p. 10]

• GPT-4V, GPT-4 turbo, and beyond. Based on the work done for GPT-4 [46], OpenAI further released GPT-4V in September 2023, which focused on the safe deployment of the vision capabilities of GPT-4. In the GPT-4V’s system card [133], it has extensively discussed the assessment and mitigation of risks related to visually augmented inputs. Specially, GPT-4V exhibited strong vision capacities in various application scenarios, showing the great potential as a powerful multimodal learning system. More recently, in November 2023, OpenAI released an upgraded generation of GPT-4 model at DevDay, named GPT-4 Turbo, with a series of technical improvements. GPT-4 Turbo is featured by the improved model capacity (more capable than GPT-4), the extended knowledge source (up to April 2023), long context window (up to 128k tokens), optimized model performance (cheaper price), and other useful functionality updates (function call, reproducible outputs, etc.). At the same time, Assistants API was launched to ease the rapid development of agent-like assistants. With this API, developers can easily create goal-oriented assistants within their applications, by leveraging specific instruction, extra knowledge and tool use. Furthermore, multimodal capacities (see, hear, and speak) were also enhanced in this new

18. [https://openai.com/research/learning-from-human-preferences](https://openai.com/research/learning-from-human-preferences)

[p. 11]

release, supported by GPT-4 Turbo with vision, DALL·E 3, Text-to-speech (TTS), and Listen to voice samples. These improvements have greatly extended the capacity scope and enhanced the task performance of GPT models. More importantly, the application ecosystem will be greatly strengthened with the technology upgrade in improved models, APIs, and functionalities.

Despite the huge progress, there are still limitations with these superior LLMs, e.g., generating hallucinations with factual errors or potentially risky response within some specific context [46]. More limitations or issues of LLMs will be discussed in Section 7. It poses long-standing research challenges to develop more capable, safer LLMs. From the perspective of engineering, OpenAI has adopted an iterative deployment strategy [134] to develop the models and products by following a five-stage development and deployment life-cycle, which aims to effectively reduce the potential risks of using the models. In the following, we will dive into the technical details in order to have a specific understanding of how they have been developed.

## Links

- Previous part: [2.2 Technical Evolution of GPT-series Models (part 5)](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md)
- Next section: [3 RESOURCES OF LLMS](/papers/llm-survey/3-resources-of-llms.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
