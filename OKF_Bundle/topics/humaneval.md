---
type: Benchmark
title: HumanEval
description: OpenAI's code benchmark of 164 hand-written Python programming problems (function signature and docstring in, function body out), scored by pass@k.
tags: [benchmark, code, evaluation]
aliases: [Human Eval, pass@k, pass@1, Chen et al. 2021, code benchmark]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/e-3-7-humaneval.md"
    title: "Holistic Evaluation of Language Models: E.3.7 HumanEval (p. 149)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md"
    title: "GPT-4 Technical Report: 3.2 Scaling of Capabilities on HumanEval (pp. 2–4)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md"
    title: "GPT-4 Technical Report: G Examples of GPT-4 Visual Input (part 3 of 5) (pp. 31–34)"
  - id: s4
    resource: "/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3.1.1 Coding challenges (part 1 of 2) (pp. 21–22)"
  - id: s5
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
---

# HumanEval

## Summary

**HumanEval** (Chen et al., 2021) has **164** hand-written programming problems. The input is a function signature and optionally a docstring, and the model must write the function body. Accuracy is measured with **pass@k**, whether one of the first k samples passes the tests ([HELM E.3.7 HumanEval](/papers/helm/e-3-7-humaneval.md), p. 149). It is the standard measure of [code generation](/topics/code-generation.md) and appears in three papers here.

## What the papers say

### GPT-4 Technical Report
- **Predicted before training:** pass rate on a HumanEval subset was predicted from models trained with up to 1,000× less compute. The forecast was accurate for most difficulty buckets ([3.2 Scaling of Capabilities on HumanEval](/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md), pp. 2–4). See [predictable scaling](/topics/predictable-scaling.md).
- **Score:** GPT-4 67.0% against GPT-3.5 48.1%. Estimated contamination was 25%, and the non-contaminated score was 65.58% (Table 11, [G Examples, part 3](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md), p. 32). See [data contamination](/topics/data-contamination.md).

### Sparks of AGI
- Early GPT-4 beat text-davinci-003 and code-specific models (code-davinci-002, CODEGEN-16B) on HumanEval zero-shot pass@1. Because GPT-4 might have memorized HumanEval, the authors also tested it on 100 LeetCode problems posted after its training cutoff ([3.1.1 Coding challenges](/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md), p. 21).

### HELM
- A targeted reasoning scenario ([E.3.7](/papers/helm/e-3-7-humaneval.md), p. 149). In HELM, code models (especially code-davinci-002) beat text models on reasoning scenarios ([1.2 Empirical findings, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8).

## Related topics
- [Code generation](/topics/code-generation.md)
- [Codex](/topics/codex.md)
- [Predictable scaling](/topics/predictable-scaling.md)
- [Data contamination](/topics/data-contamination.md)
