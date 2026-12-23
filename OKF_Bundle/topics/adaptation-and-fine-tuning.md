---
type: Method
title: Adaptation and fine-tuning
description: Turning a general foundation model into a model for a specific use, either by conditioning it (prompts, in-context examples) or by updating some or all of its weights (fine-tuning).
tags: [method, adaptation, fine-tuning, foundation-models]
aliases: [adaptation, fine-tuning, finetuning, transfer learning, adapted model, downstream adaptation, model editing]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/4-3-adaptation.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.3 Adaptation (p. 85)"
  - id: s2
    resource: "/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.3.1 Methods for foundation model adaptation. (part 1 of 2) (pp. 85–86)"
  - id: s3
    resource: "/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.3.2 Use cases for adaptation. (part 1 of 2) (pp. 87–88)"
  - id: s4
    resource: "/papers/foundation-models/4-3-3-a-long-term-goal-for-foundation-model-adaptation.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.3.3 A long-term goal for foundation model adaptation research. (pp. 89–90)"
  - id: s5
    resource: "/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.10.2 Why is the pretraining-adaptation interface interesting?. (part 1 of 2) (p. 121)"
  - id: s6
    resource: "/papers/llm-survey/5-post-training-of-llms.md"
    title: "A Survey of Large Language Models: 5 POST-TRAINING OF LLMS (p. 30)"
  - id: s7
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-2.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 2 of 3) (p. 12)"
  - id: s8
    resource: "/papers/helm/7-adaptation-via-prompting-part-1.md"
    title: "Holistic Evaluation of Language Models: 7 Adaptation via prompting (part 1 of 2) (pp. 45–46)"
  - id: s9
    resource: "/papers/helm/10-5-missing-adaptation.md"
    title: "Holistic Evaluation of Language Models: 10.5 Missing adaptation (p. 80)"
---

# Adaptation and fine-tuning

## Summary

In the [Foundation Models report](/papers/foundation-models/overview.md), adaptation "produces an adapted model by conditioning a foundation model on additional information". This happens in one of two ways. You can *prime* it with new data or a prompt in its input, e.g. appending "TL;DR" for summarization. Or you can *update* some or all of its parameters, e.g. fine-tuning on an organization's internal data ([4.3 Adaptation](/papers/foundation-models/4-3-adaptation.md), p. 85). Transfer learning, i.e. pre-training followed by adaptation, is what makes [foundation models](/topics/foundation-model.md) possible.

## What the papers say

### Foundation Models report
- **Three factors for choosing a method** ([4.3.1 Methods](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md), pp. 85–86):
  1. **Compute budget (storage and memory):** full fine-tuning of billion-parameter models can need prohibitive memory. *Low-storage adaptation* freezes most weights and learns a few: final layer only, bias vectors, low-rank residuals (LoRA), masks, soft prompts, or adapter MLPs between layers.
  2. **Amount of task-specific data.**
  3. **How much access you have to the model's gradients.**
- **Use cases:** specializing to a task (most common), but also task-agnostic ones like local *model edits* to fix specific predictions, or adding privacy constraints ([4.3.2 Use cases](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md), p. 87). Longer-term goals are in [4.3.3](/papers/foundation-models/4-3-3-a-long-term-goal-for-foundation-model-adaptation.md) (p. 89).
- **Theory:** why the pre-training/adaptation interface is interesting ([4.10.2](/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-1.md), p. 121).

### A Survey of Large Language Models
- For LLMs, adaptation means **post-training**: [instruction tuning](/topics/instruction-tuning.md) and alignment tuning ([RLHF](/topics/rlhf.md)), plus [parameter-efficient fine-tuning](/topics/parameter-efficient-fine-tuning.md) ([5 Post-training of LLMs](/papers/llm-survey/5-post-training-of-llms.md), p. 30). Prompting-based use without weight updates is "utilization" (§6).
- Instruction-tuning LLaMA has become "a major approach to developing customized or specialized models, due to the relatively low computational costs" ([3.1 Public checkpoints, part 2](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-2.md), p. 12).

### HELM
- HELM uses *prompting* as its only adaptation method, with 5 in-context examples. Other methods (e.g. fine-tuning) are listed as missing ([7 Adaptation via prompting](/papers/helm/7-adaptation-via-prompting-part-1.md), p. 45; [10.5 Missing adaptation](/papers/helm/10-5-missing-adaptation.md), p. 80).

## Related topics
- [Parameter-efficient fine-tuning](/topics/parameter-efficient-fine-tuning.md)
- [In-context learning](/topics/in-context-learning.md)
- [Instruction tuning](/topics/instruction-tuning.md) · [RLHF](/topics/rlhf.md)
- [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
