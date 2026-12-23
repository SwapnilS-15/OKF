---
type: Paper Section
title: "5.1 Instruction Tuning"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning, p. 30."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning"]
pages: [30, 30]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=30"
    title: "A Survey of Large Language Models, p. 30"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1 Instruction Tuning

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning · p. 30*

[p. 30]

In essence, instruction tuning is the approach to fine-tuning pre-trained LLMs on a collection of formatted instances in the form of natural language [67], which is highly related

to supervised fine-tuning [66] and multi-task prompted training [28]. In order to perform instruction tuning, we first need to collect or construct instruction-formatted instances. Then, we employ these formatted instances to fine-tune LLMs in a supervised learning way (e.g., training with the sequence-to-sequence loss). After instruction tuning, LLMs can demonstrate superior abilities to generalize to unseen tasks [28, 67, 69], even in a multilingual setting [94].

A recent survey [331] presents a systematic overview of the research on instruction tuning. In comparison to that, we mainly focus on the effect of instruction tuning on LLMs and provide detailed guidelines or strategies for instance collection and tuning. In addition, we also discuss the use of instruction tuning for satisfying the real needs of users, which has been widely applied in existing LLMs, e.g., InstructGPT [66] and GPT-4 [46].

## Links

- Topic: [Instruction tuning](/topics/instruction-tuning.md)
- Parent section: [5 POST-TRAINING OF LLMS](/papers/llm-survey/5-post-training-of-llms.md)
- Subsection: [5.1.1 Formatted Instance Construction](/papers/llm-survey/5-1-1-formatted-instance-construction-part-1.md)
- Subsection: [5.1.2 Instruction Tuning Strategies](/papers/llm-survey/5-1-2-instruction-tuning-strategies-part-1.md)
- Subsection: [5.1.3 The Effect of Instruction Tuning](/papers/llm-survey/5-1-3-the-effect-of-instruction-tuning.md)
- Subsection: [5.1.4 Empirical Analysis for Instruction Tuning](/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-1.md)
- Previous section: [5 POST-TRAINING OF LLMS](/papers/llm-survey/5-post-training-of-llms.md)
- Next section: [5.1.1 Formatted Instance Construction](/papers/llm-survey/5-1-1-formatted-instance-construction-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
