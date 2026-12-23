---
type: Paper Section
title: "9.8.3 Training Methods (part 1 of 2)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.3 Training Methods (part 1 of 2), pp. 94–95."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.8 Complex Reasoning", "9.8.3 Training Methods"]
pages: [94, 95]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=94"
    title: "A Survey of Large Language Models, pp. 94–95"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.8.3 Training Methods (part 1 of 2)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.3 Training Methods · pp. 94–95*

[p. 94]

To elicit and enhance long CoT reasoning capabilities, the existing literature extensively explore two methods: long CoT instruction tuning and scaling reinforcement learning (RL) training. We will describe each approach in detail below.

**Long CoT Instruction Tuning.** As discussed in Section 9.8.1, long-form thought processes require models to engage in extended reasoning before responding. To develop this reasoning capability, we can instruction-tune LLMs using carefully curated long CoT data. The core concept is to train LLMs to “imitate” the demonstrated behaviors presented in the long CoT data.

In general, this fine-tuning method aims to achieve two key objectives: format adherence (i.e., following a long CoT format) and ability elicitation (i.e., activating the complex reasoning mode). Specifically, format adherence requires the model to produce outputs consisting of two sequential parts—thought and solution—while ability elicitation activates the model’s inherent capacities for executing appropriate long-form thought processes. It has been shown that both objectives can be effectively achieved through supervised fine-tuning: a small amount of high-quality long CoT data can suffice to elicit the long CoT reasoning capabilities of LLMs. For instance, by fine-tuning Qwen2.5 (32B) on just 3.9K distilled long CoT data, STILL-2 [1067] achieved performance comparable to industry counterparts such as o1- preview and QwQ in mathematical problem-solving. This effectiveness is largely because strong LLMs inherently possess various specific reasoning abilities (e.g., reflection and backtracking). Instruction tuning with long CoT data further enhances these innate abilities, comprehensively integrating and extending their utilization, which enables the model to manage more complex reasoning processes.

An interesting finding is that this reasoning capability appears to generalize well across different domains. For example, when trained exclusively on mathematical data, it can lead to significant improvements in other disciplines, such as physics and chemistry [1067]. This is primarily because long CoT reasoning is inherently a reasoning mode rather than a specific ability tied to any particular domain. This can be seen in the example shown in Example 19, where the query, “Which city in China has the largest population?”, is answered through a complex thought process, despite being solvable in a more straightforward manner. Moreover, this capability can be naturally extended to multimodal LLMs, as these models are typically built on the backbone of language models [1073].

Furthermore, this training approach can be naturally enhanced by other supervised training strategies [1067],

[p. 95]

such as rejection sampling and directional preference optimization. In general, one can begin by warming up a LLM through instruction tuning with long CoT instruction data and then use the model itself to generate rollout samples as training data. These enhancements can have a certain effect, particularly when the amount of warmup instruction data is limited. However, their impact tends to diminish when sufficient long CoT instruction data is available, especially if the quality of self-generated samples is not superior to that of the demonstration data [1067]. These findings suggest that this advanced capability of a model may quickly reach a performance ceiling when trained through supervised finetuning, due to the inherent limitations typical of imitation learning (for further discussion, see Section 9.8.4).

Another downside of this fine-tuning method is its tendency to default to long CoT reasoning mode even for simpler problems (See Example 19). To better manage reasoning behavior, it is essential to explore systematic approaches that integrate both long CoT reasoning mode and standard response mode.

**Scaling RL Training.** Although OpenAI has not disclosed technical details about the o-series models, training methods have been published through initiatives that implement long chain-of-thought (CoT) reasoning systems, such as DeepSeek-R1 [1070] and Kimi-K1.5 [1074], which have demonstrated performance comparable to o1. The technical methods employed converge on the approach of scaling RL training to enhance the complex reasoning capabilities of LLMs. In the following part, we introduce the detailed RL method through three components: the policy model, the reward model, and the RL training algorithm.

## Links

- Continues in: [9.8.3 Training Methods (part 2)](/papers/llm-survey/9-8-3-training-methods-part-2.md)
- Parent section: [9.8 Complex Reasoning](/papers/llm-survey/9-8-complex-reasoning.md)
- Previous section: [9.8.2 Construction of Long CoT Data](/papers/llm-survey/9-8-2-construction-of-long-cot-data.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
