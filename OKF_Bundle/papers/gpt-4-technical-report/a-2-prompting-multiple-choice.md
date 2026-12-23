---
type: Paper Section
title: "A.2 Prompting: multiple-choice"
description: "GPT-4 Technical Report, A Exam Benchmark Methodology › A.2 Prompting: multiple-choice, p. 24."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["A Exam Benchmark Methodology", "A.2 Prompting: multiple-choice"]
pages: [24, 24]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=24"
    title: "GPT-4 Technical Report, p. 24"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# A.2 Prompting: multiple-choice

*GPT-4 Technical Report › A Exam Benchmark Methodology › A.2 Prompting: multiple-choice · p. 24*

[p. 24]

For each multiple-choice section, we used a few-shot prompt with gold standard explanations and answers for a similar exam format. For each question, we sampled an explanation (at temperature 0.3) to extract a multiple-choice answer letter(s).

We sourced each multiple-choice section as a pair of exams: one holdout and one nonholdout. We iterated on our methodology using the nonholdout exam, and then ran each holdout exam once for a final score. We did not source a nonholdout exam for the USABO and for the MKSAP questions and instead ran these once using our best-guess methodology as determined by iterating on the AP Biology exam.

For the AMC 10 and AMC 12 held-out test exams, we discovered a bug that limited response length. We fixed the bug and reran these exams to ensure accurate results. For most exam runs, we extract the model’s letter choice directly from the explanation. For the GPT-4 USABO and SAT reading/writing runs (with and without vision), the GPT-3.5 runs, and the GPT-4 runs of SAT Math, GRE, USNCO, AP Biology, AP Chemistry, and AP Environmental Science without vision, we instead sample a letter choice at temperature 0 using the already-sampled explanation. These methodological differences resulted from code mismatches detected post-evaluation, and we believe their impact on the results to be minimal.

## Links

- Topic: [Simulated professional and academic exams](/topics/simulated-exams.md)
- Previous section: [A.1 Sourcing.](/papers/gpt-4-technical-report/a-1-sourcing.md)
- Next section: [A.3 Prompting: free-response](/papers/gpt-4-technical-report/a-3-prompting-free-response.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
