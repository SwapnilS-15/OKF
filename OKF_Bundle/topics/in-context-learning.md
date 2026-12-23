---
type: Method
title: In-context learning (ICL)
description: Getting an LLM to do a new task just by putting a task description and a few examples (demonstrations) in the prompt, with no gradient updates; introduced with GPT-3.
tags: [method, prompting, llm, emergent-ability]
aliases: [ICL, few-shot prompting, few-shot learning, prompting, demonstrations, zero-shot, k-shot]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/6-2-1-icl-formulation.md"
    title: "A Survey of Large Language Models: 6.2.1 ICL Formulation (pp. 49–50)"
  - id: s2
    resource: "/papers/llm-survey/2-1-background-for-llms-part-2.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 2 of 5) (p. 5)"
  - id: s3
    resource: "/papers/llm-survey/6-2-2-demonstration-design-part-1.md"
    title: "A Survey of Large Language Models: 6.2.2 Demonstration Design (part 1 of 2) (p. 50)"
  - id: s4
    resource: "/papers/llm-survey/6-2-3-underlying-mechanism-part-1.md"
    title: "A Survey of Large Language Models: 6.2.3 Underlying Mechanism (part 1 of 2) (pp. 51–52)"
  - id: s5
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s6
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 3 of 3) (pp. 5–6)"
  - id: s7
    resource: "/papers/helm/7-adaptation-via-prompting-part-1.md"
    title: "Holistic Evaluation of Language Models: 7 Adaptation via prompting (part 1 of 2) (pp. 45–46)"
  - id: s8
    resource: "/papers/helm/1-2-empirical-findings-part-4.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 4 of 4) (pp. 9–10)"
  - id: s9
    resource: "/papers/helm/8-2-prompting-analysis-part-1.md"
    title: "Holistic Evaluation of Language Models: 8.2 Prompting analysis (part 1 of 3) (pp. 56–57)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-2.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 2 of 3) (pp. 6–7)"
  - id: s11
    resource: "/papers/gpt-4-technical-report/f-multilingual-mmlu.md"
    title: "GPT-4 Technical Report: F Multilingual MMLU (p. 29)"
---

# In-context learning (ICL)

## Summary

ICL uses "a formatted natural language prompt, consisting of the task description and/or a few task examples as demonstrations". The test input is appended and the LLM completes it, performing a new task "without explicit gradient update" ([6.2.1 ICL Formulation](/papers/llm-survey/6-2-1-icl-formulation.md), p. 49). It was introduced with [GPT-3](/topics/gpt-3.md). Both the [Foundation Models report](/papers/foundation-models/overview.md) and the [LLM survey](/papers/llm-survey/overview.md) treat it as the standard example of an [emergent ability](/topics/emergent-abilities.md).

## What the papers say

### A Survey of Large Language Models
- **Emergence:** strong in 175B GPT-3 but not in GPT-1/GPT-2, and task-dependent ([2.1 Background, part 2](/papers/llm-survey/2-1-background-for-llms-part-2.md), p. 5).
- **Demonstration design matters:** which examples you pick, how each is formatted, and their order ([6.2.1](/papers/llm-survey/6-2-1-icl-formulation.md), p. 50; [6.2.2 Demonstration Design](/papers/llm-survey/6-2-2-demonstration-design-part-1.md), p. 50).
- **ICL vs. instruction tuning:** both state tasks in natural language, but [instruction tuning](/topics/instruction-tuning.md) updates the weights and ICL does not (p. 50).
- **How pre-training creates it:** ICL grows with model size. Small models can gain it from specially designed training tasks. Theory links it to pre-training on documents with long-range coherence, and to the compositional structure of language ([6.2.3 Underlying Mechanism](/papers/llm-survey/6-2-3-underlying-mechanism-part-1.md), p. 51).
- **How models use demonstrations:** **task recognition** (identify the task, then apply prior knowledge) vs. **task learning** (learn the task from the examples) (same section, p. 51). The survey also cites work showing ICL implicitly performs meta-optimization through attention ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 5, footnote).

### Foundation Models report
- In GPT-3, ICL is "an emergent property that was neither specifically trained for nor anticipated to arise". The model is adapted "simply by providing it with a prompt" ([1.1, part 3](/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md), p. 5). Prompting is also one of the report's [adaptation](/topics/adaptation-and-fine-tuning.md) methods.

### HELM
- HELM's standard adaptation is prompting with **5 in-context examples** ([7 Adaptation via prompting](/papers/helm/7-adaptation-via-prompting-part-1.md), p. 45).
- **Sensitivity:** "all models show significant sensitivity to the formatting of prompt, the particular choice of in-context examples, and the number of in-context examples". On HellaSwag, OPT (175B) scores 79.1% with separate 0-shot prompts per answer, but 30.2% with all choices in one 5-shot prompt ([1.2 Empirical findings, part 4](/papers/helm/1-2-empirical-findings-part-4.md), p. 9; [8.2 Prompting analysis](/papers/helm/8-2-prompting-analysis-part-1.md), p. 56).

### GPT-4 Technical Report
- Academic benchmarks were run with few-shot prompting ([4 Capabilities, part 2](/papers/gpt-4-technical-report/4-capabilities-part-2.md), p. 6). Multilingual MMLU used 3-shot prompts because some languages produce much longer token sequences ([F Multilingual MMLU](/papers/gpt-4-technical-report/f-multilingual-mmlu.md), p. 29).

## Related topics
- [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md)
- [Instruction tuning](/topics/instruction-tuning.md)
- [Emergent abilities](/topics/emergent-abilities.md)
- [GPT-3](/topics/gpt-3.md)
