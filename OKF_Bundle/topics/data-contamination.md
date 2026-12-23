---
type: Concept
title: Data contamination
description: When benchmark or test examples appear in a model's training data, inflating scores and undermining the validity of the evaluation.
tags: [evaluation, benchmarks, training-data]
aliases: [train-test contamination, test set contamination, benchmark leakage, data leakage]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/g-contamination-part-1.md"
    title: "Holistic Evaluation of Language Models: G Contamination (part 1 of 2) (pp. 155–156)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/c-contamination-on-professional-and-academic-exams.md"
    title: "GPT-4 Technical Report: C Contamination on professional and academic exams (pp. 28–29)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/d-contamination-on-academic-benchmarks.md"
    title: "GPT-4 Technical Report: D Contamination on academic benchmarks (p. 29)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md"
    title: "GPT-4 Technical Report: G Examples of GPT-4 Visual Input (part 3 of 5) (pp. 31–34)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-2.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 2 of 3) (pp. 6–7)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/e-gsm-8k-in-gpt-4-training.md"
    title: "GPT-4 Technical Report: E GSM-8K in GPT-4 training (p. 29)"
  - id: s7
    resource: "/papers/helm/6-models-part-3.md"
    title: "Holistic Evaluation of Language Models: 6 Models (part 3 of 3) (p. 45)"
  - id: s8
    resource: "/papers/helm/11-1-limitations-of-results.md"
    title: "Holistic Evaluation of Language Models: 11.1 Limitations of results (p. 81)"
  - id: s9
    resource: "/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2) (pp. 6–8)"
---

# Data contamination

## Summary

A model is contaminated when the examples it is tested on were also in its training data. This matters most for large language models trained on huge, poorly documented web scrapes. **HELM** says contamination "can drastically compromise the validity and legitimacy of evaluations" ([G Contamination](/papers/helm/g-contamination-part-1.md), p. 155). The **GPT-4 Technical Report** measures contamination directly with substring matching. **Sparks of AGI** uses the risk of contamination as a reason to test GPT-4 on newly created tasks instead of standard benchmarks.

## What the papers say

### GPT-4 Technical Report
- **Method:** evaluation and training text are stripped of spaces and symbols. Three random 50-character substrings are sampled from each test example (or the whole example if it is shorter). If any of them appears in a training example, the test example counts as contaminated. Contaminated examples are dropped and the evaluation is re-run. Known weaknesses: false negatives on small textual differences, and false positives because only part of each example is used ([C Contamination on exams](/papers/gpt-4-technical-report/c-contamination-on-professional-and-academic-exams.md), pp. 28–29).
- **Result:** "contamination overall has very little effect on the reported results" for the exams (same section, p. 29). The RLHF post-training data was not explicitly checked.
- **Benchmarks (Table 11):** estimated contamination was ~0.6% for MMLU, ~1% for GSM-8K, ~3.4% for ARC (AI2), ~0.9% for WinoGrande, 25% for HumanEval and ~21% for DROP. On HumanEval the non-contaminated score was 65.58% against 67.0% overall ([D Contamination on academic benchmarks](/papers/gpt-4-technical-report/d-contamination-on-academic-benchmarks.md), p. 29; table in [G Examples, part 3](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md), p. 32).
- **BIG-bench:** portions of BIG-bench were accidentally mixed into GPT-4's training set, so BIG-bench results were left out of the report ([4 Capabilities, part 2](/papers/gpt-4-technical-report/4-capabilities-part-2.md), p. 6).
- **GSM-8K:** part of the GSM-8K and MATH training sets was deliberately included in pre-training. GSM-8K results should therefore be read as somewhere between few-shot transfer and benchmark-specific tuning ([E GSM-8K in GPT-4 training](/papers/gpt-4-technical-report/e-gsm-8k-in-gpt-4-training.md), p. 29).

### HELM
- Most models' training data is not disclosed, so HELM cannot verify contamination. Exceptions include BLOOM's ROOTS corpus and the Pile for GPT-J and GPT-NeoX ([6 Models, part 3](/papers/helm/6-models-part-3.md), p. 45).
- HELM collects all known evidence of contamination from prior work in [Appendix G](/papers/helm/g-contamination-part-1.md) (pp. 155–156) and lists contamination as a limitation of its results ([11.1 Limitations of results](/papers/helm/11-1-limitations-of-results.md), p. 81).

### Sparks of AGI
- Because GPT-4's training data is unknown, the authors "have to assume that it has potentially seen every existing benchmark". For example, GPT-4 appears to know BIG-bench's canary GUID. They therefore design novel tasks to rule out memorization ([1.1 Our approach](/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md), pp. 6–7).

## Related topics
- [Simulated exams](/topics/simulated-exams.md)
- [BIG-bench](/topics/big-bench.md)
- [HumanEval](/topics/humaneval.md)
- [HELM](/papers/helm/overview.md)
