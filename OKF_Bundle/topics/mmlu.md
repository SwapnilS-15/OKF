---
type: Benchmark
title: MMLU
description: Massive Multitask Language Understanding, a multiple-choice benchmark of 57 subjects (STEM, humanities, social sciences) used to measure an LLM's world knowledge and problem solving.
tags: [benchmark, knowledge, evaluation, multiple-choice]
aliases: [Massive Multitask Language Understanding, MMLU benchmark, Hendrycks et al. 2021, multilingual MMLU, MMMLU]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/b-1-9-mmlu.md"
    title: "Holistic Evaluation of Language Models: B.1.9 MMLU (p. 125)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md"
    title: "GPT-4 Technical Report: G Examples of GPT-4 Visual Input (part 3 of 5) (pp. 31–34)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/1-introduction.md"
    title: "GPT-4 Technical Report: 1 Introduction (pp. 1–2)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/f-multilingual-mmlu.md"
    title: "GPT-4 Technical Report: F Multilingual MMLU (p. 29)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
  - id: s6
    resource: "/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md"
    title: "A Survey of Large Language Models: 7.3.1 Comprehensive Evaluation Benchmarks (p. 63)"
  - id: s7
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s8
    resource: "/papers/llm-survey/9-5-2-other-model-compression-methods.md"
    title: "A Survey of Large Language Models: 9.5.2 Other Model Compression Methods (pp. 87–88)"
  - id: s9
    resource: "/papers/helm/3-3-question-answering-part-1.md"
    title: "Holistic Evaluation of Language Models: 3.3 Question answering (part 1 of 2) (pp. 19–20)"
  - id: s10
    resource: "/papers/helm/7-adaptation-via-prompting-part-1.md"
    title: "Holistic Evaluation of Language Models: 7 Adaptation via prompting (part 1 of 2) (pp. 45–46)"
  - id: s11
    resource: "/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.2 Performance on mathematical problem datasets (part 1 of 2) (pp. 35–36)"
---

# MMLU

## Summary

**MMLU** (Hendrycks et al., 2021) is a question-answering benchmark covering **57 subjects** "ranging from humanities to social sciences to STEM". Each item is a question with four answer choices. The data are 15,908 questions scraped from online sources such as practice GRE, USMLE and AP exams: 5 per subject for few-shot development, 1,540 validation and 14,079 test ([HELM B.1.9 MMLU](/papers/helm/b-1-9-mmlu.md), p. 125). Four of the five papers in this bundle use it.

## What the papers say

### GPT-4 Technical Report
- GPT-4 scores **86.4%** against **70.0%** for GPT-3.5, with an estimated ~0.6% contamination (Table 11, [G Examples, part 3](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md), p. 32).
- GPT-4 "outperforms existing models by a considerable margin in English". On MMLU machine-translated with Azure Translate, it beats the *English* state of the art in **24 of 26 languages** ([1 Introduction](/papers/gpt-4-technical-report/1-introduction.md), p. 1; [F Multilingual MMLU](/papers/gpt-4-technical-report/f-multilingual-mmlu.md), p. 29). These runs were 3-shot, because some languages turn into much longer token sequences.
- A subset of MMLU was used to measure GPT-4's calibration before and after post-training (Figure 8, [6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 12). See [calibration](/topics/calibration.md).

### A Survey of Large Language Models
- MMLU is "a versatile benchmark for large-scale evaluation of multi-task knowledge understanding". LLMs beat small models by a large margin, reflecting the scaling law. GPT-4's 86.4% (5-shot) was a record at the time ([7.3.1 Comprehensive Evaluation Benchmarks](/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md), p. 63).
- PaLM needs about 62B parameters for instruction tuning to help across MMLU, BBH, TyDiQA and MGSM, though smaller sizes may suffice for MMLU alone ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 5).
- Quantized LLaMA models were also evaluated on MMLU ([9.5.2](/papers/llm-survey/9-5-2-other-model-compression-methods.md), p. 87).

### HELM
- MMLU is one of HELM's 9 core question-answering scenarios, measured with all 7 metrics ([B.1.9](/papers/helm/b-1-9-mmlu.md), p. 125; [3.3 Question answering](/papers/helm/3-3-question-answering-part-1.md), p. 19). HELM's prompt-format example (Figure 23) is an MMLU anatomy question ([7 Adaptation via prompting](/papers/helm/7-adaptation-via-prompting-part-1.md), p. 46).

### Sparks of AGI
- A STEM subset ("MMMLU-STEM") was used with GSM8K and MATH: GPT-4 82.7%, Minerva 63.9%, text-davinci-003 54.2% ([4.2](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md), p. 36).

## Related topics
- [Simulated exams](/topics/simulated-exams.md)
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- [Data contamination](/topics/data-contamination.md)
- [BIG-bench](/topics/big-bench.md)
