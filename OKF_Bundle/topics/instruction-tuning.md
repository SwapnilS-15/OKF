---
type: Method
title: Instruction tuning
description: Fine-tuning a pre-trained LLM on many tasks written as natural-language instructions with desired outputs (supervised fine-tuning, SFT), so it follows instructions and generalizes to unseen tasks.
tags: [method, post-training, llm, fine-tuning]
aliases: [SFT, supervised fine-tuning, instruction-tuned, instruction following, multi-task prompted training]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/5-1-instruction-tuning.md"
    title: "A Survey of Large Language Models: 5.1 Instruction Tuning (p. 30)"
  - id: s2
    resource: "/papers/llm-survey/5-1-3-the-effect-of-instruction-tuning.md"
    title: "A Survey of Large Language Models: 5.1.3 The Effect of Instruction Tuning (pp. 33–34)"
  - id: s3
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s4
    resource: "/papers/llm-survey/5-1-1-formatted-instance-construction-part-1.md"
    title: "A Survey of Large Language Models: 5.1.1 Formatted Instance Construction (part 1 of 3) (pp. 30–31)"
  - id: s5
    resource: "/papers/llm-survey/5-1-2-instruction-tuning-strategies-part-1.md"
    title: "A Survey of Large Language Models: 5.1.2 Instruction Tuning Strategies (part 1 of 2) (pp. 32–33)"
  - id: s6
    resource: "/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-1.md"
    title: "A Survey of Large Language Models: 5.1.4 Empirical Analysis for Instruction Tuning (part 1 of 4) (pp. 34–35)"
  - id: s7
    resource: "/papers/llm-survey/3-3-1-instruction-tuning-datasets.md"
    title: "A Survey of Large Language Models: 3.3.1 Instruction Tuning Datasets (pp. 14–15)"
  - id: s8
    resource: "/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-1.md"
    title: "A Survey of Large Language Models: 5.2.5 Remarks on SFT and RLHF (part 1 of 2) (pp. 41–42)"
  - id: s9
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 1.1 Overview of findings and mitigations (part 1 of 2) (pp. 42–43)"
---

# Instruction tuning

## Summary

The [LLM survey](/papers/llm-survey/overview.md) defines instruction tuning as "fine-tuning pre-trained LLMs on a collection of formatted instances in the form of natural language". It is closely related to **supervised fine-tuning (SFT)** and multi-task prompted training. First you collect or build instruction-formatted instances, then you fine-tune on them with a supervised (sequence-to-sequence) loss. Afterwards the model generalizes better to unseen tasks, even across languages ([5.1 Instruction Tuning](/papers/llm-survey/5-1-instruction-tuning.md), p. 30). It is usually the first post-training step, before [RLHF](/topics/rlhf.md).

## What the papers say

### A Survey of Large Language Models
- **Effects** ([5.1.3 The Effect of Instruction Tuning](/papers/llm-survey/5-1-3-the-effect-of-instruction-tuning.md), pp. 33–34):
  - *Performance:* models from 77M to 540B parameters all benefit. Smaller instruction-tuned models can beat larger untuned ones, and it costs far less than pre-training.
  - *Task generalization:* it gives the (often emergent) ability to follow instructions on unseen tasks without demonstrations, and reduces failure modes like repetitive generation.
  - *Cross-lingual transfer:* BLOOMZ-P3, tuned on English-only P3, improved multilingual sentence completion by more than 50% over BLOOM.
- **Scale threshold:** instruction-tuned LaMDA-PT beat its untuned version on unseen tasks only at 68B. PaLM needs about 62B for broad benchmark gains ([2.1 Background, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 5). See [emergent abilities](/topics/emergent-abilities.md).
- **Building data and strategies:** [5.1.1 Formatted Instance Construction](/papers/llm-survey/5-1-1-formatted-instance-construction-part-1.md) (p. 30), [5.1.2 Instruction Tuning Strategies](/papers/llm-survey/5-1-2-instruction-tuning-strategies-part-1.md) (p. 32), an [empirical analysis on LLaMA](/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-1.md) (p. 34), and datasets in [3.3.1](/papers/llm-survey/3-3-1-instruction-tuning-datasets.md) (p. 14).
- **SFT vs RLHF:** SFT uses teacher forcing to maximize the likelihood of demonstration outputs, which is essentially *behaviour cloning*. RLHF first learns a reward model, then optimizes the whole response with RL ([5.2.5 Remarks on SFT and RLHF](/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-1.md), p. 42).

### HELM
- **"The benefits of instruction-tuning":** text-davinci-002 was best on accuracy, robustness and fairness across core scenarios. Anthropic-LM v4-s3 (52B), more than 10× smaller than TNLG v2 (530B), was top 3 on all three. These were the only instruction-tuned models evaluated (apart from small OpenAI variants), "this suggests instruction-tuning provides a broad set of advantages" ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 6).

### GPT-4 System Card
- The System Card compares "GPT-4-early" (fine-tuned for instruction following) with "GPT-4-launch" (further tuned for helpfulness and harmlessness) ([1.1 Overview](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md), p. 42).

## Related topics
- [RLHF](/topics/rlhf.md) · [Alignment](/topics/alignment.md)
- [InstructGPT](/topics/instructgpt.md) · [ChatGPT](/topics/chatgpt.md)
- [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md) · [Parameter-efficient fine-tuning](/topics/parameter-efficient-fine-tuning.md)
