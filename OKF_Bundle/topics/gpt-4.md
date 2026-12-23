---
type: Model
title: GPT-4
description: OpenAI's large multimodal Transformer model (March 2023), studied in three of the five papers; human-level on many exams, still hallucinates, aligned with RLHF and safety reward models.
tags: [model, openai, gpt, llm, multimodal]
aliases: [GPT 4, gpt4, GPT-4-early, GPT-4-launch, gpt-4-base]
organization: OpenAI
released: March 2023
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/abstract.md"
    title: "GPT-4 Technical Report: Abstract (p. 1)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md"
    title: "GPT-4 Technical Report: 2 Scope and Limitations of this Technical Report (p. 2)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-1.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 1 of 3) (pp. 4–6)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md"
    title: "GPT-4 Technical Report: G Examples of GPT-4 Visual Input (part 3 of 5) (pp. 31–34)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/1-introduction.md"
    title: "GPT-4 Technical Report: 1 Introduction (pp. 1–2)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/3-predictable-scaling.md"
    title: "GPT-4 Technical Report: 3 Predictable Scaling (p. 2)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/4-1-visual-inputs.md"
    title: "GPT-4 Technical Report: 4.1 Visual Inputs (pp. 8–9)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-2.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 2 of 2) (pp. 13–14)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 1.1 Overview of findings and mitigations (part 1 of 2) (pp. 42–43)"
  - id: s11
    resource: "/papers/sparks-of-agi/abstract.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: Abstract (p. 1)"
  - id: s12
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 5 of 6) (p. 10)"
  - id: s13
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 3 of 3) (p. 13)"
  - id: s14
    resource: "/papers/llm-survey/7-3-2-evaluation-approaches-part-3.md"
    title: "A Survey of Large Language Models: 7.3.2 Evaluation Approaches (part 3 of 5) (pp. 64–65)"
  - id: s15
    resource: "/papers/helm/i-models-part-2.md"
    title: "Holistic Evaluation of Language Models: I Models (part 2 of 2) (pp. 159–160)"
---

# GPT-4

## Summary

GPT-4 is OpenAI's "large-scale, multimodal model which can accept image and text inputs and produce text outputs". It is a Transformer pre-trained to predict the next token, then fine-tuned with [RLHF](/topics/rlhf.md) ([GPT-4 Technical Report, Abstract](/papers/gpt-4-technical-report/abstract.md), p. 1). OpenAI did not disclose its size, architecture details, compute or data ([2 Scope and Limitations](/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md), p. 2). It is the main subject of the [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md) and [Sparks of AGI](/papers/sparks-of-agi/overview.md). The [LLM survey](/papers/llm-survey/overview.md) treats it as a milestone.

## What the papers say

### GPT-4 Technical Report (OpenAI)
- **Exams:** about the top 10% on a simulated bar exam (298/400), against the bottom 10% for GPT-3.5. See [simulated exams](/topics/simulated-exams.md) ([4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md), pp. 4–5).
- **Benchmarks:** [MMLU](/topics/mmlu.md) 86.4%, GSM-8K 92.0%, HellaSwag 95.3%, [HumanEval](/topics/humaneval.md) 67.0% (Table 11, [G, part 3](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md), p. 32).
- **Multilingual:** beats the English state of the art in 24 of 26 languages on translated MMLU ([1 Introduction](/papers/gpt-4-technical-report/1-introduction.md), p. 1).
- **[Predictable scaling](/topics/predictable-scaling.md):** final loss and HumanEval pass rate were forecast from much smaller runs ([3](/papers/gpt-4-technical-report/3-predictable-scaling.md), p. 2).
- **Vision:** accepts interleaved images and text ([4.1 Visual Inputs](/papers/gpt-4-technical-report/4-1-visual-inputs.md), p. 8). See [multimodality](/topics/multimodality.md).
- **Limitations:** [hallucination](/topics/hallucination.md), a limited context window, no learning from experience, knowledge mostly before September 2021, and worse [calibration](/topics/calibration.md) after post-training ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), pp. 10–11).
- **Safety:** 50+ expert [red teamers](/topics/red-teaming.md) and [rule-based reward models](/topics/rule-based-reward-models.md). Disallowed-content responses fell 82% vs GPT-3.5, and RealToxicityPrompts toxicity is 0.73% vs 6.48% ([6](/papers/gpt-4-technical-report/6-risks-mitigations-part-2.md), p. 13).
- **System Card versions:** "GPT-4-early" (instruction-following) vs "GPT-4-launch" (with mitigations) ([1.1](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md), p. 42). Risks covered: [overreliance](/topics/overreliance.md), [disinformation](/topics/misuse-and-disinformation.md), [privacy](/topics/privacy.md), cybersecurity, [risky emergent behaviours](/topics/emergent-abilities.md) and [economic impacts](/topics/economic-impacts.md).

### Sparks of AGI (Microsoft Research, early text-only GPT-4)
- Argued to be "an early (yet still incomplete) version of an artificial general intelligence (AGI) system" ([Abstract](/papers/sparks-of-agi/abstract.md), p. 1). See [AGI](/topics/artificial-general-intelligence.md).
- Coding: 38.0% pass@1 on fresh LeetCode problems (humans 38.2%). Math: GSM8K 87.1%, MATH 42.5%. See [code generation](/topics/code-generation.md) and [mathematical reasoning](/topics/mathematical-reasoning.md).
- Advanced [theory of mind](/topics/theory-of-mind.md) and [tool use](/topics/tool-use.md), but no inner scratchpad. See [planning limitations](/topics/planning-limitations-of-autoregressive-models.md).

### A Survey of Large Language Models
- Released March 2023 with multimodal input. Stronger than GPT-3.5 on complex tasks, and safer thanks to "a six-month iterative alignment (with an additional safety reward signal in the RLHF training)" ([2.2 GPT-series evolution, part 5](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md), p. 10).
- API variants include gpt-4, gpt-4-32k and gpt-4-1106-preview ([3.1, part 3](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md), p. 13).
- Widely used as a judge or annotator in evaluation, e.g. AlpacaEval and MT-bench ([7.3.2 Evaluation Approaches](/papers/llm-survey/7-3-2-evaluation-approaches-part-3.md), p. 65).

### HELM and Foundation Models report
- Both came out before GPT-4. HELM evaluated its predecessors such as text-davinci-002 ([I Models](/papers/helm/i-models-part-2.md)).

## Related topics
- [ChatGPT](/topics/chatgpt.md) · [GPT-3](/topics/gpt-3.md) · [InstructGPT](/topics/instructgpt.md)
- [RLHF](/topics/rlhf.md) · [Hallucination](/topics/hallucination.md) · [Simulated exams](/topics/simulated-exams.md)
