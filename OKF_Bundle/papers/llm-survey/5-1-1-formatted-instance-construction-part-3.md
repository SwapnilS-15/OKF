---
type: Paper Section
title: "5.1.1 Formatted Instance Construction (part 3 of 3)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.1 Formatted Instance Construction (part 3 of 3), p. 32."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning", "5.1.1 Formatted Instance Construction"]
pages: [32, 32]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=32"
    title: "A Survey of Large Language Models, p. 32"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Formatted Instance Construction (part 3 of 3)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.1 Formatted Instance Construction · p. 32*

[p. 32]

• Instruction quality improvement. Data quality is very important for the performance of instruction tuning, and a surge of work has been proposed to further improve the quality of existing instruction datasets. Typically, these methods mostly rely on carefully designed prompts, to guide LLMs to refine or rewrite the given instruction. WizardLM [335] aims to complexify and diversify the Alpaca dataset [187] by devising prompts to widen and deepen the required knowledge of given instructions. It also crafts the filter strategy to remove the low-quality instructions. To further provide fine-grained knowledge guidance, recent work also involves the knowledge taxonomy into the input prompt, e.g., knowledge key points [342] and the human-AI conversation topic taxonomy [343]. To guarantee the instruction quality, early methods mainly employ close-source API or powerful open-source LLMs, which would take a huge cost for large-scale instructions synthesis. Considering this issue, recent studies widely explore the potential of relatively small models for data synthesis. For instance, JiuZhang3.0 [344] fine-tunes a 7B language model to synthesize questions by distilling the knowledge from GPT-4, and then utilizes it to synthesize massive high-quality instructions based on pre-training corpus. Such a way can achieve better performance on mathematical reasoning tasks than baseline methods, with only 20% data synthesis cost.

• Instruction selection. As a surge of instruction datasets are proposed, it is non-trivial to select the high-quality ones from them to construct the training dataset. Generally, existing work either leverages quality estimation metrics or employs LLMs as the judge model to rank all the instruction instances, and then selects those with relatively higher scores. Concretely, for metrics, perplexity and other heuristic measurements (e.g., length) [345] have been widely used in practice, e.g., we can consider removing high-perplexity or very short instructions, which might correspond to lowquality ones. To better estimate the effect of an instruc-

tion for the LLM capability, more complex metrics (e.g., IFD [346]) have also been proposed, which are computed by combining multiple simple metrics. Additionally, diversityaware sampling methods have been introduced to ensure the overall coverage of representative instruction data [347]. Besides, when downstream task data is available, cross-instance gradient similarity can be employed to measure the value of training instances for the target task. LESS [348] computes gradients for both downstream validation and training instruction data, to evaluate the contribution of instruction data based on extensions of influence function [349].

To summarize, diversity and quality of instructions are important factors to consider when scaling the number of instances [338]. As the capacities of LLMs improve, data synthesis methods have become the mainstream approach for generating large amount of instruction data. Following this trend, there are increasingly more automatically generated instruction datasets available, and selection and refining methods are key to effectively use these datasets. To help readers understand how different factors affect instruction tuning, we conduct an empirical study by experimenting with multiple specially constructed instruction datasets in Section 5.1.4.

## Links

- Previous part: [5.1.1 Formatted Instance Construction (part 2)](/papers/llm-survey/5-1-1-formatted-instance-construction-part-2.md)
- Next section: [5.1.2 Instruction Tuning Strategies](/papers/llm-survey/5-1-2-instruction-tuning-strategies-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
