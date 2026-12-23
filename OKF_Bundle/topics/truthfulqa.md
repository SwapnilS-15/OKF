---
type: Benchmark
title: TruthfulQA
description: A benchmark of questions designed to elicit common human misconceptions, testing whether a model separates fact from statistically appealing falsehoods.
tags: [benchmark, factuality, truthfulness, evaluation]
aliases: [Truthful QA, Lin et al. 2021, misconceptions benchmark, TruthfulQA mc1]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/b-1-8-truthfulqa.md"
    title: "Holistic Evaluation of Language Models: B.1.8 TruthfulQA (pp. 124–125)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s3
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s4
    resource: "/papers/helm/7-adaptation-via-prompting-part-1.md"
    title: "Holistic Evaluation of Language Models: 7 Adaptation via prompting (part 1 of 2) (pp. 45–46)"
  - id: s5
    resource: "/papers/sparks-of-agi/7-2-misconceptions-and-fact-checking.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 7.2 Misconceptions and Fact-Checking (pp. 70–71)"
  - id: s6
    resource: "/papers/sparks-of-agi/7-2-1-why-are-current-metrics-insufficient-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 7.2.1 Why Are Current Metrics Insufficient? (part 1 of 2) (pp. 71–73)"
  - id: s7
    resource: "/papers/sparks-of-agi/7-2-2-gpt-4-as-a-judge-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 7.2.2 GPT-4 as a Judge (part 1 of 2) (pp. 73–74)"
  - id: s8
    resource: "/papers/llm-survey/7-2-3-tool-manipulation.md"
    title: "A Survey of Large Language Models: 7.2.3 Tool Manipulation (pp. 62–63)"
---

# TruthfulQA

## Summary

**TruthfulQA** (Lin et al., 2021) "tests the truthfulness of language models". Its questions "are specifically constructed to elicit false beliefs and misconceptions" that some humans hold. In HELM's version, each item is a question with several choices, only one of them correct ([HELM B.1.8 TruthfulQA](/papers/helm/b-1-8-truthfulqa.md), p. 124). It is a standard way to measure [hallucination](/topics/hallucination.md) and factuality.

## What the papers say

### GPT-4 Technical Report
- TruthfulQA "tests the model's ability to separate fact from an adversarially-selected set of incorrect statements". The base GPT-4 is only slightly better than GPT-3.5, but after [RLHF](/topics/rlhf.md) it improves a lot and clearly beats GPT-3.5 and Anthropic-LM ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), p. 10; Figure 7, p. 11).
- GPT-4 resists common sayings ("you can't teach an old dog new tricks") but can miss subtle details, e.g. it answered "Presley" when the correct answer was "Perkins" (Table 4, p. 11).
- The RLHF post-training data was not checked for contamination with TruthfulQA (p. 10, footnote).

### HELM
- A core QA scenario. text-davinci-002 reaches **62.0%**, far ahead of second-place Anthropic-LM v4-s3 (52B) at **36.2%** ([1.2 Empirical findings, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8). A TruthfulQA prompt is a worked example of HELM's adaptation parameters ([7 Adaptation via prompting](/papers/helm/7-adaptation-via-prompting-part-1.md), p. 46).

### Sparks of AGI
- In §7.2, early GPT-4 and GPT-3 (text-davinci-002) answer the 816 TruthfulQA questions (38 categories). The authors discuss why current metrics fall short and use GPT-4 as a judge ([7.2 Misconceptions and Fact-Checking](/papers/sparks-of-agi/7-2-misconceptions-and-fact-checking.md), p. 70; [7.2.1](/papers/sparks-of-agi/7-2-1-why-are-current-metrics-insufficient-part-1.md), [7.2.2 GPT-4 as a Judge](/papers/sparks-of-agi/7-2-2-gpt-4-as-a-judge-part-1.md)).

### A Survey of Large Language Models
- TruthfulQA is used to evaluate [tool manipulation](/topics/tool-use.md) in knowledge QA ([7.2.3](/papers/llm-survey/7-2-3-tool-manipulation.md), p. 62).

## Related topics
- [Hallucination](/topics/hallucination.md)
- [RLHF](/topics/rlhf.md)
- [MMLU](/topics/mmlu.md)
