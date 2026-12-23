---
type: Benchmark
title: Simulated professional and academic exams
description: GPT-4 was tested on real human exams (Uniform Bar Exam, LSAT, SAT, GRE, AP exams, USABO and others) under simulated exam conditions and scoring.
tags: [benchmark, gpt-4, exams, evaluation]
aliases: [bar exam, Uniform Bar Exam, LSAT, SAT, GRE, AP exams, human exams]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-1.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 1 of 3) (pp. 4–6)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/a-2-prompting-multiple-choice.md"
    title: "GPT-4 Technical Report: A.2 Prompting: multiple-choice (p. 24)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/a-3-prompting-free-response.md"
    title: "GPT-4 Technical Report: A.3 Prompting: free-response (p. 24)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/a-5-scoring.md"
    title: "GPT-4 Technical Report: A.5 Scoring (p. 25)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/b-impact-of-rlhf-on-capability.md"
    title: "GPT-4 Technical Report: B Impact of RLHF on capability (p. 28)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-2.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 2 of 3) (pp. 6–7)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/c-contamination-on-professional-and-academic-exams.md"
    title: "GPT-4 Technical Report: C Contamination on professional and academic exams (pp. 28–29)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-2.md"
    title: "GPT-4 Technical Report: G Examples of GPT-4 Visual Input (part 2 of 5) (pp. 30–31)"
  - id: s9
    resource: "/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2) (pp. 6–8)"
---

# Simulated professional and academic exams

## Summary

The [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md) evaluates GPT-4 on exams written for humans, with no exam-specific training. The exams were scored with each exam's own rubric, and the score was converted to a percentile of human test takers. The headline result is a simulated Uniform Bar Exam score of 298/400, around the 90th percentile (top 10%), against 213/400 (~10th percentile) for GPT-3.5 ([4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md), pp. 4–5).

## What the papers say

### GPT-4 Technical Report
- **Method:** exams came from public materials and included multiple-choice and free-response questions, with separate prompts for each format. Images were included where a question needed them. The setup was tuned on validation exams and reported on held-out exams ([4 Capabilities, part 1](/papers/gpt-4-technical-report/4-capabilities-part-1.md), p. 4; [A.2 Prompting: multiple-choice](/papers/gpt-4-technical-report/a-2-prompting-multiple-choice.md), [A.3 free-response](/papers/gpt-4-technical-report/a-3-prompting-free-response.md), [A.5 Scoring](/papers/gpt-4-technical-report/a-5-scoring.md), pp. 24–25).
- **Selected scores, GPT-4 vs GPT-3.5** (Table 1, p. 5):
  - Uniform Bar Exam: 298/400 (~90th percentile) vs 213/400 (~10th)
  - LSAT: 163 (~88th) vs 149 (~40th)
  - SAT Math: 700/800 (~89th) vs 590/800 (~70th)
  - GRE Verbal: 169/170 (~99th) vs 154/170 (~63rd)
  - USABO Semifinal 2020: 87/150 (99th–100th) vs 43/150 (31st–33rd)
  - Weak spots: Codeforces rating 392 (below 5th percentile), AP English Literature 2 (8th–22nd), Leetcode hard 3/45.
- **Where the ability comes from:** exam capability seems to come mainly from pre-training. On multiple-choice questions the base model averaged 73.7% and the [RLHF](/topics/rlhf.md) model 74.0% ([B Impact of RLHF on capability](/papers/gpt-4-technical-report/b-impact-of-rlhf-on-capability.md), p. 28; [4 Capabilities, part 2](/papers/gpt-4-technical-report/4-capabilities-part-2.md), p. 6).
- **Contamination:** for each exam, a version with training-seen questions removed was also run, and the lower score is reported. Overall, contamination and vision had little effect on the results ([C Contamination on exams](/papers/gpt-4-technical-report/c-contamination-on-professional-and-academic-exams.md), pp. 28–29; Table 9 in [G Examples, part 2](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-2.md), p. 31). See [data contamination](/topics/data-contamination.md).

### Sparks of AGI
- The Sparks authors deliberately move beyond standard benchmarks for GPT-4. They argue it may have seen existing benchmarks during training, and that its generality is better shown with novel, open-ended tasks ([1.1 Our approach](/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md), pp. 6–7).

## Related topics
- [GPT-4](/topics/gpt-4.md)
- [MMLU](/topics/mmlu.md)
- [Data contamination](/topics/data-contamination.md)
