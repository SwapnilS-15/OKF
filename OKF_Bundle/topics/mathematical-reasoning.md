---
type: Concept
title: Mathematical reasoning
description: LLMs solving math problems (GSM8K, MATH) and proofs; strong recent progress via scale, code training and chain-of-thought, but still basic arithmetic and planning errors.
tags: [capability, reasoning, math, evaluation]
aliases: [math, math reasoning, GSM8K, GSM-8K, MATH dataset, arithmetic, complex reasoning, theorem proving, Minerva]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/7-1-3-complex-reasoning-part-1.md"
    title: "A Survey of Large Language Models: 7.1.3 Complex Reasoning (part 1 of 3) (p. 60)"
  - id: s2
    resource: "/papers/sparks-of-agi/4-mathematical-abilities.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4 Mathematical abilities (pp. 30–31)"
  - id: s3
    resource: "/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.2 Performance on mathematical problem datasets (part 1 of 2) (pp. 35–36)"
  - id: s4
    resource: "/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.2 Performance on mathematical problem datasets (part 2 of 2) (pp. 36–37)"
  - id: s5
    resource: "/papers/sparks-of-agi/4-1-3-analysis-of-the-limitations-highlighted-by-conver-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.1.3 Analysis of the limitations highlighted by conversation (part 1 of 2) (pp. 34–35)"
  - id: s6
    resource: "/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8.2 Lack of planning in arithmetic/reasoning problems (part 1 of 2) (pp. 77–78)"
  - id: s7
    resource: "/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.3 Mathematical modeling in various domains (part 1 of 3) (pp. 37–38)"
  - id: s8
    resource: "/papers/sparks-of-agi/4-4-higher-level-mathematics-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.4 Higher-level mathematics (part 1 of 3) (pp. 39–41)"
  - id: s9
    resource: "/papers/sparks-of-agi/d-4-mitigating-calculation-errors-via-external-code-exe.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: D.4 Mitigating calculation errors via external code execution (pp. 139–141)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/e-gsm-8k-in-gpt-4-training.md"
    title: "GPT-4 Technical Report: E GSM-8K in GPT-4 training (p. 29)"
  - id: s11
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-1.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 1 of 3) (pp. 4–6)"
  - id: s12
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s13
    resource: "/papers/helm/e-3-5-gsm8k.md"
    title: "Holistic Evaluation of Language Models: E.3.5 GSM8K (p. 148)"
  - id: s14
    resource: "/papers/helm/e-3-6-math.md"
    title: "Holistic Evaluation of Language Models: E.3.6 MATH (pp. 148–149)"
  - id: s15
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s16
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 4 of 6) (pp. 9–10)"
  - id: s17
    resource: "/papers/llm-survey/9-8-1-overview-and-analysis-part-1.md"
    title: "A Survey of Large Language Models: 9.8.1 Overview and Analysis (part 1 of 2) (pp. 92–93)"
---

# Mathematical reasoning

## Summary

The [LLM survey](/papers/llm-survey/overview.md) splits mathematical reasoning into **math problem solving** (SVAMP, GSM8K, MATH) and **automated theorem proving**. These tasks need multi-step reasoning, so [chain-of-thought](/topics/chain-of-thought-prompting.md) prompting is widely used ([7.1.3 Complex Reasoning](/papers/llm-survey/7-1-3-complex-reasoning-part-1.md), p. 60). GPT-4 is a big jump on these benchmarks, but [Sparks of AGI](/papers/sparks-of-agi/overview.md) shows it still "can also make very basic mistakes" ([4 Mathematical abilities](/papers/sparks-of-agi/4-mathematical-abilities.md), p. 30).

## What the papers say

### Sparks of AGI
- **Benchmarks** (Table 3, [4.2](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md), p. 36):
  - GSM8K (8,000 grade-school problems): GPT-4 87.1%, Minerva 58.8%, text-davinci-003 61.3%.
  - MATH (12,500 high-school problems): GPT-4 42.5%, Minerva 33.6%, text-davinci-003 23.5%.
  - MMMLU-STEM: GPT-4 82.7%.
- **Memorization check:** changing the numbers in a problem still gave 75.2% accuracy for GPT-4 (same section, Figure 4.2).
- **Error analysis:** in 100 wrong MATH answers, GPT-4 used the correct approach in the significant majority. A typical failure is a correct approach with a calculation error in the final answer (calculation errors are discussed further in Appendix D) ([4.2, part 2](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-2.md), p. 37).
- **Limits:** GPT-4 is "still quite far from the level of experts, and does not have the capacity required to conduct mathematical research". It lacks critical reasoning about its own steps ([4](/papers/sparks-of-agi/4-mathematical-abilities.md), p. 30; [4.1.3](/papers/sparks-of-agi/4-1-3-analysis-of-the-limitations-highlighted-by-conver-part-1.md), p. 34). Arithmetic without a scratchpad is weak, e.g. 58% on single-digit a·b + c·d ([8.2](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md), p. 77). See [planning limitations](/topics/planning-limitations-of-autoregressive-models.md).
- Mathematical modelling and higher mathematics are in [4.3](/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-1.md) and [4.4](/papers/sparks-of-agi/4-4-higher-level-mathematics-part-1.md). Running code to avoid calculation errors is in [D.4](/papers/sparks-of-agi/d-4-mitigating-calculation-errors-via-external-code-exe.md).

### GPT-4 Technical Report
- GSM-8K 92.0% vs 57.1% for GPT-3.5, using chain-of-thought. Part of the GSM-8K and MATH training data was mixed into pre-training, so the result is "in-between true few-shot transfer and full benchmark-specific tuning" ([E GSM-8K in GPT-4 training](/papers/gpt-4-technical-report/e-gsm-8k-in-gpt-4-training.md), p. 29).
- Exams: SAT Math 700/800, AP Calculus BC 4, AMC 12 60/150, AMC 10 30/150 (Table 1, [4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md), p. 5).

### HELM
- GSM8K: code-davinci-002 52.1%, text-davinci-002 35.0%, and no other model above 16% ([1.2, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8; [E.3.5 GSM8K](/papers/helm/e-3-5-gsm8k.md), [E.3.6 MATH](/papers/helm/e-3-6-math.md), p. 148).

### A Survey of Large Language Models
- CoT helps PaLM most on GSM8K (more than on MAWPS or SWAMP) ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 6). Training on code is thought to improve math as well ([2.2, part 4](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md), p. 9).
- **Long CoT reasoning** (as in OpenAI's o1) is a slower, "slow thinking" search over solutions written in natural language. It is covered in [9.8 Complex Reasoning](/papers/llm-survey/9-8-1-overview-and-analysis-part-1.md) (p. 92).

## Related topics
- [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md)
- [Code generation](/topics/code-generation.md) · [Codex](/topics/codex.md)
- [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
