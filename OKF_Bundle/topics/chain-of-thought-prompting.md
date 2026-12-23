---
type: Method
title: Chain-of-thought (CoT) prompting
description: Prompting an LLM to write intermediate reasoning steps before the answer, e.g. via demonstrations with reasoning or "Let's think step by step"; an emergent ability that helps large models on multi-step reasoning.
tags: [method, prompting, reasoning, llm]
aliases: [CoT, chain of thought, step-by-step reasoning, let's think step by step, long CoT, reasoning chain]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/6-3-1-basic-cot-prompting-approach.md"
    title: "A Survey of Large Language Models: 6.3.1 Basic CoT Prompting Approach (p. 52)"
  - id: s2
    resource: "/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md"
    title: "A Survey of Large Language Models: 6.3.3 Further Discussion on CoT Prompting (pp. 53–54)"
  - id: s3
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s4
    resource: "/papers/llm-survey/6-3-2-improved-cot-prompting-strategies-part-1.md"
    title: "A Survey of Large Language Models: 6.3.2 Improved CoT Prompting Strategies (part 1 of 2) (pp. 52–53)"
  - id: s5
    resource: "/papers/llm-survey/9-8-1-overview-and-analysis-part-1.md"
    title: "A Survey of Large Language Models: 9.8.1 Overview and Analysis (part 1 of 2) (pp. 92–93)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-2.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 2 of 3) (pp. 6–7)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/4-1-visual-inputs.md"
    title: "GPT-4 Technical Report: 4.1 Visual Inputs (pp. 8–9)"
  - id: s8
    resource: "/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8.2 Lack of planning in arithmetic/reasoning problems (part 1 of 2) (pp. 77–78)"
  - id: s9
    resource: "/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.2 Performance on mathematical problem datasets (part 1 of 2) (pp. 35–36)"
---

# Chain-of-thought (CoT) prompting

## Summary

CoT prompting began as an extension of [in-context learning](/topics/in-context-learning.md). Each demonstration ⟨input, output⟩ becomes ⟨input, CoT, output⟩, where the CoT is "a series of intermediate reasoning steps". Writing CoTs by hand is costly, but a simple instruction like "Let's think step by step" also triggers them ([6.3.1 Basic CoT Prompting Approach](/papers/llm-survey/6-3-1-basic-cot-prompting-approach.md), p. 52). In effect, the generated text becomes the model's working memory. That addresses the "no scratchpad" limit described in [Sparks of AGI](/topics/planning-limitations-of-autoregressive-models.md).

## What the papers say

### A Survey of Large Language Models
- **When it works:** CoT is an emergent ability. It helps only sufficiently large models (typically 10B+) and mainly on step-by-step reasoning tasks (arithmetic, commonsense, symbolic). On tasks that need no complex reasoning (e.g. some GLUE tasks) it can do *worse* than standard prompting. Gains tend to be large only where standard prompting does poorly ([6.3.3 Further Discussion](/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md), p. 53).
- **Scale:** for PaLM and LaMDA, gains appear above 60B and are clearer above 100B. The gain also differs by task (GSM8K > MAWPS > SWAMP for PaLM) ([2.1 Background, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 6).
- **Where the ability comes from:** widely thought to come from training on **code**, but there are no public ablations yet. Instruction tuning on non-CoT data does *not* improve held-out CoT benchmarks ([6.3.3](/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md), pp. 53–54).
- **Formats:** CoTs are usually natural language, but code can work better for rigorous logic ([6.3.1](/papers/llm-survey/6-3-1-basic-cot-prompting-approach.md), p. 52). Improved strategies are in [6.3.2](/papers/llm-survey/6-3-2-improved-cot-prompting-strategies-part-1.md) (p. 52), and training models for long CoT reasoning in [9.8 Complex Reasoning](/papers/llm-survey/9-8-1-overview-and-analysis-part-1.md) (p. 92).

### GPT-4 Technical Report
- GSM-8K was evaluated with chain-of-thought prompting ([4 Capabilities, part 2](/papers/gpt-4-technical-report/4-capabilities-part-2.md), p. 6).
- Few-shot prompting and CoT are "similarly effective when using both images and text" ([4.1 Visual Inputs](/papers/gpt-4-technical-report/4-1-visual-inputs.md), p. 8).

### Sparks of AGI
- On simple arithmetic like a·b + c·d, GPT-4 answering directly got 58% (single digits). When it "takes its time" and writes intermediate steps, accuracy "easily goes up" ([8.2](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md), p. 77).
- For the math benchmarks, GPT-4 was asked to write a solution template, or to write the steps and then the final answer ([4.2](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md), p. 35).

## Related topics
- [In-context learning](/topics/in-context-learning.md)
- [Mathematical reasoning](/topics/mathematical-reasoning.md)
- [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- [Emergent abilities](/topics/emergent-abilities.md)
