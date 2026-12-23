---
type: Benchmark
title: BIG-bench
description: A large collaborative benchmark of 204 diverse tasks (linguistics, math, commonsense, biology, social bias, code ...), with lighter variants BIG-bench-Lite and BIG-bench Hard (BBH).
tags: [benchmark, evaluation, llm]
aliases: [BIG-Bench, Beyond the Imitation Game, BBH, BIG-bench Hard, BIG-bench-Lite]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md"
    title: "A Survey of Large Language Models: 7.3.1 Comprehensive Evaluation Benchmarks (p. 63)"
  - id: s2
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s3
    resource: "/papers/llm-survey/9-5-2-other-model-compression-methods.md"
    title: "A Survey of Large Language Models: 9.5.2 Other Model Compression Methods (pp. 87–88)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-2.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 2 of 3) (pp. 6–7)"
  - id: s5
    resource: "/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2) (pp. 6–8)"
  - id: s6
    resource: "/papers/helm/1-1-helm-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.1 HELM (part 1 of 4) (pp. 3–4)"
  - id: s7
    resource: "/papers/helm/f-comparison-with-other-evaluations.md"
    title: "Holistic Evaluation of Language Models: F Comparison with other evaluations (p. 155)"
---

# BIG-bench

## Summary

**BIG-bench** (Srivastava et al., 2022) is "a collaborative benchmark intended to probe existing LLMs from various aspects". It has **204 tasks** spanning linguistics, childhood development, mathematics, commonsense reasoning, biology, physics, social bias, software development and more. **BIG-bench-Lite** has 24 smaller tasks. **BIG-bench Hard (BBH)** keeps the tasks where LLMs still trail humans ([7.3.1 Comprehensive Evaluation Benchmarks](/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md), p. 63).

## What the papers say

### A Survey of Large Language Models
- With scale, LLMs can beat average human performance under few-shot settings on 65% of BIG-bench tasks ([7.3.1](/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md), p. 63).
- BBH is one of the benchmarks used to test when instruction tuning helps PaLM ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 5) and when evaluating quantized models ([9.5.2](/papers/llm-survey/9-5-2-other-model-compression-methods.md), p. 87).

### GPT-4 Technical Report
- "Portions of BIG-bench were inadvertently mixed into the training set", so it was left out of the reported results ([4 Capabilities, part 2](/papers/gpt-4-technical-report/4-capabilities-part-2.md), p. 6). See [data contamination](/topics/data-contamination.md).

### Sparks of AGI
- GPT-4 "knows the canary GUID from BIG-bench". This is one reason the authors don't trust standard benchmarks for GPT-4 ([1.1 Our approach](/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md), p. 7).

### HELM
- HELM names BIG-bench as a prior benchmark defined by its own choices of scenarios and metrics, and says it builds on such prior work ([1.1 HELM](/papers/helm/1-1-helm-part-1.md), p. 3). Comparison with other evaluations is in [F](/papers/helm/f-comparison-with-other-evaluations.md) (p. 155).

## Related topics
- [Data contamination](/topics/data-contamination.md)
- [MMLU](/topics/mmlu.md)
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
