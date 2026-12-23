---
type: Paper Section
title: "E GSM-8K in GPT-4 training"
description: "GPT-4 Technical Report, E GSM-8K in GPT-4 training, p. 29."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["E GSM-8K in GPT-4 training"]
pages: [29, 29]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=29"
    title: "GPT-4 Technical Report, p. 29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E GSM-8K in GPT-4 training

*GPT-4 Technical Report › E GSM-8K in GPT-4 training · p. 29*

[p. 29]

To improve GPT-4’s ability to do mathematical reasoning, we mixed in data from the training set of MATH and GSM-8K, two commonly studied benchmarks for mathematical reasoning in language models. The total number of tokens drawn from these math benchmarks was a tiny fraction of the overall GPT-4 training budget. When mixing in data from these math benchmarks, a portion of the training data was held back, so each individual training example may or may not have been seen by GPT-4 during training.

We conducted contamination checking to verify the test set for GSM-8K is not included in the training set (see Appendix D). We recommend interpreting the performance results reported for GPT-4 GSM-8K in Table 2 as something in-between true few-shot transfer and full benchmark-specific tuning.

## Links

- Topic: [Data contamination](/topics/data-contamination.md)
- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Previous section: [D Contamination on academic benchmarks](/papers/gpt-4-technical-report/d-contamination-on-academic-benchmarks.md)
- Next section: [F Multilingual MMLU](/papers/gpt-4-technical-report/f-multilingual-mmlu.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
