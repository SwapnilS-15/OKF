---
type: Paper Section
title: "5.1.4 Empirical Analysis for Instruction Tuning (part 4 of 4)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.4 Empirical Analysis for Instruction Tuning (part 4 of 4), p. 36."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning", "5.1.4 Empirical Analysis for Instruction Tuning"]
pages: [36, 36]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=36"
    title: "A Survey of Large Language Models, p. 36"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.4 Empirical Analysis for Instruction Tuning (part 4 of 4)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.4 Empirical Analysis for Instruction Tuning · p. 36*

[p. 36]

• A larger model scale leads to a better instruction following performance. By comparing the performance of LLaMA (7B) and LLaMA (13B) models fine-tuned with the same set of instruction data, we can see that LLaMA (13B) mostly achieves a better performance. It indicates that scaling the model size is helpful for improving the instruction following capability. Besides, we can see that the QA performance has been improved a lot, e.g., from 38.11 to 47.49 in MMLU. It is

likely because that the larger models generally have better knowledge utilization and reasoning capability [33, 55], which can accurately answer more complex questions.

Instruction Tuning Suggestions

To conduct instruction tuning on LLMs, one can prepare the computational resources according to the basic statistics about the required number of GPUs and tuning time in Table 9. After setting up the development environment, we recommend beginners to follow the code of Alpaca repository [187] for instruction tuning. Subsequently, one should select the base model and construct the instruction datasets as we discuss in this section.

When computational resources for training are constrained, users can utilize LoRA for parameterefficient tuning (see Section 5.3). As for inference, users can further use quantization methods to deploy LLMs on fewer or smaller GPUs (see Section 5.3).

## Links

- Previous part: [5.1.4 Empirical Analysis for Instruction Tuning (part 3)](/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-3.md)
- Next section: [5.2 Alignment Tuning](/papers/llm-survey/5-2-alignment-tuning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
